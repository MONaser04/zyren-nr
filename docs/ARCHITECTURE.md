# ŽYREN NR (`ZNR`) — High-Level System Architecture Overview

This document outlines the high-level engineering architecture of **ŽYREN NR (`ZNR`)**, from synchronized geometric input extraction through fused `TensorRT™ 11.5` execution to the live zero-copy `DirectX® 11 ↔ CUDA® ↔ 6-Pass HLSL` composite pipeline.

> **Proprietary Core Notice:** This public showcase documents high-level subsystem interfaces, architectural tradeoffs, and verified hardware telemetry. The full model implementations (`zyren_nr_v1..v4`), training loss stack, CUDA kernels, and HLSL composite shaders are maintained in a private repository (`All Rights Reserved`).

---

## 1. End-to-End Pipeline & Model Lineage

```mermaid
flowchart TB
    classDef ok fill:#143d2b,stroke:#2ea043,color:#e6edf3,stroke-width:2px
    classDef improve fill:#3d2f0d,stroke:#d29922,color:#fff3cd,stroke-width:2px
    classDef legacy fill:#3b1f2b,stroke:#9e4244,color:#ffdcd7,stroke-width:2px

    subgraph DATA["1. Synchronized Geometry & Paired Training Pipeline (Private)"]
        direction TB
        CAP["Async DX11 Capture: Synchronized 8-bit RGB + 16-bit Engine Depth"]:::ok
        CUR["Multi-Scale Geometry Curation: 5-Scale Buckets + 5-Tap Normals + CurvAO"]:::ok
        CAP --> CUR
    end

    subgraph MODELS["2. ŽYREN NR Model Family (Private Core)"]
        direction TB
        V1["zyren_nr_v1 (0.68M): Legacy Dual-Branch Linear Grid + Rep-UNet"]:::legacy
        V2["zyren_nr_v2 (3.83M): Legacy 3-ch Multi-Scale RepVGG + 17^3 LUT + mu=15 Grid"]:::legacy
        V3["zyren_nr_v3 (V3.1 · 3.83M): Fast Companion — Zero-Init 4-ch Depth Graft (5.66 ms High)"]:::ok
        V4["zyren_nr_v4 (V4.3+ · 6.75M): Flagship — 8-ch BN-Free EDM2 + EffViT + Compass-MHSA (7.85 ms High)"]:::ok

        CUR --> V1 --> V2 --> V3 --> V4
    end

    subgraph EXPORT["3. Structural Re-Parameterization & TensorRT 11.5 Compilation"]
        direction TB
        FUSE["Branch Fusion -> Static ONNX FP16 / MixINT8 / FP8 Q-DQ"]:::ok
        TRT["TensorRT 11.5 STRONGLY_TYPED FP16 Engines (Zero NaNs)"]:::ok
        V3 & V4 --> FUSE --> TRT
    end

    subgraph LIVE["4. Live DX11 Zero-Copy In-Game Runtime (GTX 1650 Mobile sm_75)"]
        direction TB
        DX11["Pre-HUD REST -> Dual MRT (RGB+D_log + 5-Tap FP32 Normals & CurvAO) -> Zero-Copy CUDA"]:::ok
        CUDA["Quarter-Res 5x5 Census Flow (0.09 ms) + SVGF Warped M/A EMA (-88.1% Flicker) -> CUDA Graph"]:::ok
        FX["6-Pass 1080p HLSL Composite: 3x3 JBU + Coupled Koschmieder (0.12) + Oklab + Depth-Guarded RCAS"]:::ok
        TRT --> CUDA
        DX11 --> CUDA --> FX
    end
```

---

## 2. `zyren_nr_v4` (`V4.3+`) High-Level Architecture

```mermaid
flowchart LR
    classDef ok fill:#143d2b,stroke:#2ea043,color:#e6edf3,stroke-width:2px
    classDef opt fill:#3d2f0d,stroke:#d29922,color:#fff3cd,stroke-width:2px

    IN["8-ch Dual-MRT Input\n(RGB, D_log, Normals, CurvAO)\n+ Warped Recurrent State F_{t-1}"]:::ok
    ENC["BN-Free EDM2 RepConv\nDense Encoder Pyramid"]:::ok
    EVIT["H/16 Global Context\nFP32-Safe EfficientViT\n(0 NaNs on sm_75)"]:::ok
    BN["H/32 Bottleneck\nCompass-RoPE MHSA\n+ Constant-Shape Live FiLM"]:::ok
    DEC["Dense Decoder Pyramid\n+ Recurrent State F_t"]:::ok
    HEADS["Physical Radiance Demodulation\nM_relight, A_specular, D_synth\n-> SVGF EMA -> 1080p JBU"]:::ok
    HOOKS["Offline Plasticity & Quantization\nFIRE · SingularClip · DA-QAT"]:::opt

    IN --> ENC --> EVIT --> BN --> DEC --> HEADS
    DEC -.-> HOOKS
```

---

## 3. Core Runtime Subsystems

| Subsystem | Role & Verified Performance on `GTX 1650 Mobile (TU117M)` |
| :--- | :--- |
| **Pre-HUD DX11 Interop Bridge** | Zero-copy `cudaGraphicsD3D11RegisterResource` surface sharing with `D3D11StateGuard`, ReShade `6.x` `Generic Depth` / `REST`, and `FP32` 5-tap view-space normal + curvature reconstruction |
| **Swappable Motion Vector Interface** | Defined publicly in [`public_sdk/motion_vector_provider.h`](../public_sdk/motion_vector_provider.h); default private `TU117` backend runs a 3-level quarter-res `5×5 Census` CUDA pyramid in `0.086 ms` with zero hardware `NVOFA` |
| **Temporal Stabilization (`SVGF` EMA)** | Motion-reprojected history for `M_relight` / `A_specular` with `3×3` neighborhood variance clamping and depth-disocclusion / SAD scene-cut resets (`-88.09%` luminance flicker RMS reduction) |
| **Fixed-Shape `TensorRT™ 11.5` Runner** | Dynamic `TensorRT™ 11.5` FP16 execution with Fixed-Shape `CUDA Graph` replay (`7.03 ms` TRT / `7.85 ms` DX11 Total on `zyren_nr_v4` High `768p`, `27.58 MB` device VRAM, `0` NaNs) |
| **6-Pass `1080p` HLSL Composite** | `3×3` Joint Bilateral Upsampling + `2×2` depth-stopped residual, Coupled-Ratio Koschmieder dehazing (`0%→50%` strictly monotonic, `0.000` sky/night diff), `Oklab` hue-preserving gamut clipping, and depth-guarded `sRGB` RCAS (`fxc /T ps_5_0 /O3 /WX`, `<= 14` temp registers) |
