"""Standalone Hardware Gate: Verify CUDA Toolkit, PyTorch, and TensorRT FP16 compatibility on Turing sm_75+.

Copyright (c) 2026 ŽYREN FRAME / Mohamed Abouzaid. All Rights Reserved.
Provided for personal hardware compatibility verification and diagnostic benchmarking.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict

import numpy as np
import torch
import torch.nn as nn


def _register_windows_cuda_dll_dirs() -> None:
    if sys.platform != "win32" or not hasattr(os, "add_dll_directory"):
        return
    cuda_root = Path(r"C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA")
    if cuda_root.is_dir():
        for ver_dir in sorted(cuda_root.glob("v*"), reverse=True):
            for sub in (ver_dir / "bin" / "x64", ver_dir / "bin"):
                if sub.is_dir():
                    try:
                        os.add_dll_directory(str(sub))
                    except OSError:
                        pass


def _import_tensorrt() -> Any:
    _register_windows_cuda_dll_dirs()
    import tensorrt as trt  # type: ignore

    return trt


def _query_nvidia_smi() -> Dict[str, Any]:
    try:
        out = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=clocks.sm,temperature.gpu,power.draw,memory.used",
                "--format=csv,noheader,nounits",
            ],
            text=True,
            timeout=5,
        ).strip()
        first = out.splitlines()[0].split(",")
        return {
            "sm_clock_mhz": float(first[0].strip()),
            "temp_c": float(first[1].strip()),
            "power_w": float(first[2].strip()),
            "memory_used_mib": float(first[3].strip()),
        }
    except Exception:
        return {}


def main() -> int:
    print("=== ŽYREN NR Public Diagnostic: CUDA / TensorRT sm_75+ Compatibility Check ===", flush=True)
    nvcc_ver = subprocess.check_output(["nvcc", "--version"], text=True).strip()
    arches = subprocess.check_output(["nvcc", "--list-gpu-arch"], text=True).splitlines()
    has_compute_75 = "compute_75" in [a.strip() for a in arches]
    print(f"nvcc: {nvcc_ver.splitlines()[-1]}", flush=True)
    print(f"nvcc compute_75 supported: {has_compute_75}", flush=True)
    if not has_compute_75:
        raise RuntimeError("compute_75 missing from nvcc --list-gpu-arch")

    if not torch.cuda.is_available():
        raise RuntimeError("torch.cuda.is_available() is False")
    props = torch.cuda.get_device_properties(0)
    print(
        f"PyTorch: {torch.__version__} | torch CUDA: {torch.version.cuda} | "
        f"GPU: {props.name} sm_{props.major}{props.minor} ({props.total_memory // (1024**2)} MiB)",
        flush=True,
    )

    trt = _import_tensorrt()
    print(f"TensorRT: {trt.__version__}", flush=True)

    # Build and run a minimal 1x3x64x64 strongly-typed FP16 Conv2d TensorRT smoke engine
    conv = nn.Conv2d(3, 4, kernel_size=3, padding=1, bias=True).cuda().half().eval()
    w_np = np.ascontiguousarray(conv.weight.detach().cpu().numpy().astype(np.float16))
    b_np = np.ascontiguousarray(conv.bias.detach().cpu().numpy().astype(np.float16))
    x = torch.randn((1, 3, 64, 64), device="cuda", dtype=torch.float16)
    with torch.no_grad():
        ref = conv(x)

    logger = trt.Logger(trt.Logger.WARNING)
    builder = trt.Builder(logger)
    net_flags = 0
    if hasattr(trt.NetworkDefinitionCreationFlag, "STRONGLY_TYPED"):
        net_flags = 1 << int(trt.NetworkDefinitionCreationFlag.STRONGLY_TYPED)
    elif hasattr(trt.NetworkDefinitionCreationFlag, "EXPLICIT_BATCH"):
        net_flags = 1 << int(trt.NetworkDefinitionCreationFlag.EXPLICIT_BATCH)
    network = builder.create_network(net_flags)

    config = builder.create_builder_config()
    if hasattr(trt.BuilderFlag, "FP16"):
        config.set_flag(trt.BuilderFlag.FP16)
    config.set_memory_pool_limit(trt.MemoryPoolType.WORKSPACE, 64 << 20)

    inp = network.add_input("x", trt.DataType.HALF, (1, 3, 64, 64))
    layer = network.add_convolution_nd(inp, 4, (3, 3), trt.Weights(w_np), trt.Weights(b_np))
    layer.padding_nd = (1, 1)
    out = layer.get_output(0)
    out.name = "y"
    network.mark_output(out)

    serialized = builder.build_serialized_network(network, config)
    if serialized is None:
        raise RuntimeError("Failed to build TensorRT FP16 smoke engine")

    runtime = trt.Runtime(logger)
    engine = runtime.deserialize_cuda_engine(serialized)
    context = engine.create_execution_context()

    y_trt = torch.empty((1, 4, 64, 64), device="cuda", dtype=torch.float16)
    context.set_tensor_address("x", int(x.data_ptr()))
    context.set_tensor_address("y", int(y_trt.data_ptr()))
    stream = torch.cuda.current_stream()
    ok = context.execute_async_v3(int(stream.cuda_stream))
    torch.cuda.synchronize()
    if not ok:
        raise RuntimeError("TensorRT execute_async_v3 returned False")

    max_diff = float((y_trt.float() - ref.float()).abs().max().item())
    mae = float((y_trt.float() - ref.float()).abs().mean().item())
    print(f"TRT FP16 smoke parity -> MAE: {mae:.6f}, max_abs_diff: {max_diff:.6f}", flush=True)
    if max_diff >= 1e-2:
        raise RuntimeError(f"Unexpected numerical mismatch: {max_diff}")

    report = {
        "python_version": sys.version.split()[0],
        "nvcc_line": nvcc_ver.splitlines()[-1],
        "nvcc_compute_75": has_compute_75,
        "torch_version": torch.__version__,
        "torch_cuda": torch.version.cuda,
        "gpu_name": props.name,
        "compute_capability": f"sm_{props.major}{props.minor}",
        "tensorrt_version": trt.__version__,
        "smoke_mae": mae,
        "smoke_max_abs_diff": max_diff,
        "nvidia_smi": _query_nvidia_smi(),
        "passed": True,
    }
    print(json.dumps(report, indent=2), flush=True)
    print("PASSED: CUDA / TensorRT sm_75+ compatibility verified.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
