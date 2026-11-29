# ŽYREN NR (`ZNR`)

**Real-Time Depth- & Geometry-Guided Neural Rendering Pipeline for DirectX® 11**

[![Live Interactive Showcase](https://img.shields.io/badge/Interactive%20Showcase-zyrenframe.com%2Fsystems%2Fzyren--nr-6366F1?style=flat-square&logo=cloudflare&logoColor=white)](https://zyrenframe.com/systems/zyren-nr/)
[![License](https://img.shields.io/badge/License-All%20Rights%20Reserved-374151?style=flat-square)](./LICENSE)
[![Repository Type](https://img.shields.io/badge/Core-Private%20%7C%20Public%20Showcase-6B4FBB?style=flat-square)](#repository-scope-and-proprietary-core)
[![Graphics API](https://img.shields.io/badge/API-DirectX%2011%20Zero--Copy-2E8B57?style=flat-square)](#technical-architecture-overview)
[![Flagship](https://img.shields.io/badge/Flagship-zyren__nr__v4%20(V4.3%2B%20CUDA%20Graph)-10B981?style=flat-square)](#model-family-and-evolution)
[![Runtime](https://img.shields.io/badge/Inference-TensorRT%E2%84%A2%2011.5%20FP16-4B5563?style=flat-square)](#verified-hardware-and-quality-benchmarks)
[![Target GPU](https://img.shields.io/badge/Target%20GPU-sm__75%2B%20(0%20Tensor%20Cores)-0078D6?style=flat-square)](#verified-hardware-and-quality-benchmarks)

> [!IMPORTANT]
> **Independent Research Showcase & Proprietary Core Notice**
> - **ŽYREN NR (`ZNR`)** is an independent real-time neural rendering research and engineering project by **ŽYREN FRAME / Mohamed Abouzaid**. It is **not affiliated with, endorsed by, sponsored by, or connected with NVIDIA Corporation** or any game publisher.
> - **This public repository is an Engineering Showcase, Verified Hardware Telemetry Archive, and Public Diagnostic SDK.** To protect core intellectual property, the neural architectures (`zyren_nr_v1..v4`), training loss stack, CUDA® kernels, DirectX® 11 runtime, and HLSL composite shaders are maintained exclusively in a **private repository** (*All Rights Reserved*).
> - **Zero proprietary binaries, zero SDK runtime DLLs, zero pre-trained weights, and zero game installation files** are distributed here. Gameplay comparison screenshots in `docs/assets/*.jpg` remain the property of **Warhorse Studios s.r.o. / PLAION GmbH** and are presented strictly for non-commercial technical evaluation. See [Legal Notice, Trademarks, and Licensing](#legal-notice-trademarks-and-licensing).

<p align="center">
  <a href="https://zyrenframe.com/systems/zyren-nr/">
    <img src="./docs/assets/hero_znr_v43_showcase.jpg" alt="ŽYREN NR (zyren_nr_v4) Flagship Diagonal Split-Screen Comparison (1080p)" width="100%"/>
  </a>
</p>
<p align="center">
  <sub><b>Live 1080p DirectX® 11 Neural Rendering on GTX 1650 Mobile (<code>TU117M</code>, 0 Tensor Cores):</b> Native game frame (left) vs. <b>ŽYREN NR <code>zyren_nr_v4</code> Flagship</b> (right — <code>8-ch</code> RGB + Depth + 5-Tap FP32 Normals + CurvAO, <code>7.85 ms</code> DX11 Total, Fixed-Shape <code>CUDA Graph</code>, <code>-88.1%</code> SVGF Temporal Flicker Cut, Coupled Koschmieder Dehazing, Exact <code>Oklab</code> Gamut Clip &amp; Depth-Guarded <code>sRGB</code> RCAS).</sub>
</p>
</p>

### Live 30-Second Real-Time Capture (1080p · GTX 1650 Mobile)

https://github.com/user-attachments/assets/5911bd33-b661-465d-98c9-12df0cb3a237



> [!TIP]
> **Explore the Live Interactive Showcase on ŽYREN FRAME:** **[zyrenframe.com/systems/zyren-nr/](https://zyrenframe.com/systems/zyren-nr/)**  
> Drag the full-resolution **`1080p` Before/After Comparison Slider** across `5` live scenes (`Day`, `1:1 Detail`, `Dehaze`, `Night GI`, `Indoor`), toggle between **`Native Original`** and **`zyren_nr_v3`** against **`zyren_nr_v4`**, and inspect the interactive **GTX 1650 Mobile (`TU117M`) Latency & VRAM Deck**.

---

<details>
<summary><b>Table of Contents</b> (click to expand)</summary>

- [Model Family and Evolution](#model-family-and-evolution)
- [Visual Showcase (13-Scene Live Audit)](#visual-showcase-13-scene-live-audit)
- [Verified Hardware and Quality Benchmarks](#verified-hardware-and-quality-benchmarks)
- [Live Runtime Features and Controls](#live-runtime-features-and-controls)
- [Technical Architecture Overview](#technical-architecture-overview)
- [Evaluated and Rejected Approaches](#evaluated-and-rejected-approaches)
- [Public Diagnostic SDK & Repository Scope](#repository-scope-and-proprietary-core)
- [References and Research Provenance](#references-and-research-provenance)
- [Legal Notice, Trademarks, and Licensing](#legal-notice-trademarks-and-licensing)

</details>

---

## Model Family and Evolution

**ŽYREN NR (`ZNR`)** is a native **C++17 / CUDA® / HLSL** DirectX® 11 neural rendering pipeline engineered to deliver real-time geometric relighting, bounce illumination, atmospheric dehazing, and micro-detail synthesis on mainstream GPUs — including **Turing GTX hardware (`sm_75`, `4 GB` VRAM) with zero Tensor Cores**.

Instead of slow CPU-staged copies or multi-hundred-million-parameter models requiring `FP8`/`FP4` Tensor Cores, **ŽYREN NR** operates directly on the GPU via a **zero-copy `D3D11 ↔ CUDA®` surface bridge** and deploys fused **`TensorRT™ 11.5 FP16`** engines with **`CUDA Graph`** replay.

| Model ID | Role | Core Architecture | Inputs | Fused Params | Output Heads | GTX 1650 Mobile (`TRT` / `DX11`) | Live Audit Verdict |
| :--- | :---: | :--- | :---: | :---: | :--- | :---: | :--- |
| **`zyren_nr_v4`** (`V4.3+`) | **Active Flagship** | **`BN-Free EDM2 RepConv` + `FP32-Safe EfficientViT` + `Compass-RoPE MHSA`** + **`SVGF` Warped EMA** (`-88.1%` flicker cut) + **Coupled Koschmieder Dehaze** + `Oklab` + Depth-Guarded `sRGB` RCAS | **`8-ch`** RGB + `D_log` + 5-Tap `FP32` Normals + `(1-d)²` CurvAO + `F_{t-1}` | `6.75M` (`13.6 MB` ONNX) | `M_relight`, `A_specular`, `D_synth`, `F_t` | **`4.83–20.22 ms`** / **`5.64–21.32 ms`** *(High Flagship: **`7.85 ms`**)* | **Top visual quality across 13 live scenes** — wins `11/13` sharpness (`+77.9%`), `10/13` contrast (`+31.4%`), `11/13` gamut (`8.1×` cleaner day), `8/9` day dehazing |
| **`zyren_nr_v3`** (`V3.1`) | **Fast Companion** | Shared `RepVGG + FiLM` + Zero-Init Depth Graft + `2×2` depth-stopped residual + `Oklab` Gamut Clip + Depth-Guarded `sRGB` RCAS | **`4-ch`** RGB + Linearized 16-bit Engine Depth | `3.83M` (`3,834,974`) | `17³` Adaptive 3D LUT + `12`-Slice `μ=15` Grid + Hi-Res Residual | **`3.52–13.29 ms`** / **`4.09–14.32 ms`** *(High Fast: **`5.66 ms`**)* | **Best FPS-per-millisecond companion** — `~2.2 ms` faster on High (`768p`), instant live switch |
| **`zyren_nr_v2`** | Legacy | Single-encoder `RepVGG + FiLM`, `4` live resolution tiers (`640p–1280p`) | `3-ch` RGB | `3.83M` (`3,833,822`) | `17³` LUT + `12`-Slice `μ=15` Grid + Residual | `3.48–13.50 ms` / `4.07–14.39 ms` | Superseded by `zyren_nr_v3` depth graft |
| **`zyren_nr_v1`** | Legacy | Dual-branch Linear Bilateral Grid (`8` slices) + Mid-Res Rep-UNet | `3-ch` RGB (`272×480` + `192×320`) | `0.68M` (`679,372`) | `8`-slice Linear Grid + Mid-Res Residual | `3.98 ms` / `4.55 ms` | Initial zero-copy DX11–CUDA baseline |

<p align="center">
  <img src="./docs/assets/architecture_znr_v43_pipeline.svg" alt="ŽYREN NR (zyren_nr_v4) Complete Zero-Copy DX11 to CUDA to TensorRT 11.5 to 6-Pass HLSL Pipeline" width="100%"/>
</p>

> For the subsystem architecture overview, see **[docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md)**.

---

## Visual Showcase (13-Scene Live Audit)

All captures below were recorded in real time at **`1920×1080`** inside *Kingdom Come: Deliverance* on an **`NVIDIA® GeForce® GTX 1650 Mobile`** (`4 GB`, `0` Tensor Cores) across **Day, Night, and Interior** environments (`Dehaze = 0.12`, `Oklab Gamut Clip = ON`, `Depth-Guarded sRGB RCAS = ON`, `Census 5x5 3-Level Flow`).

### 1. Daylight Architecture & 1:1 Material Synthesis (`Original` vs. `zyren_nr_v3` vs. `zyren_nr_v4`)

<p align="center">
  <img src="./docs/assets/compare_znr_v43_day_triad.jpg" alt="Daylight 3-Way Comparison: Rattay Street and Wicker Cart Micro-Detail (Original vs zyren_nr_v3 vs zyren_nr_v4)" width="100%"/>
</p>

*Top row: medieval village street showing sculpted timber shadows, mid-to-far clarity (`FarDCP 93.6 → 89.5`), and virtually zero color clipping (`Ch0 0.01%`). Bottom row: close-up weathered wicker cart and wooden wheel where **`zyren_nr_v4`** reaches **`HF 55.70` (`+98%` vs. Original, `+39%` vs. `zyren_nr_v3`)** and **`RMS 27.09` (`+47%`)** while cutting channel clipping **`9×`** relative to `zyren_nr_v3` (`0.26%` vs. `2.34%`).*

### 2. Open-World Distant Dehazing & Foliage Micro-Contrast (`Native` vs. `zyren_nr_v4`)

<p align="center">
  <img src="./docs/assets/compare_znr_v43_landscape_dehaze.jpg" alt="Open-World Distant Dehazing and Foliage Showcase: Thatched Cottage and Castle Wall" width="100%"/>
</p>

*Split comparisons of open-world foliage, thatched timber architecture, and a hilltop castle wall. **Coupled-Ratio Depth-Gated Koschmieder Dehazing** (`0.12` default, strictly monotonic `0% → 50%`) clears distant atmospheric veil (`FarDCP 72.0 → 65.1` and `86.9 → 80.8`) while preserving **`0.000`** diff on sky, foreground grass, and night shadows.*

### 3. Night Torch Bounce Illumination & Sunlit Interior GI (`Original` vs. `zyren_nr_v3` vs. `zyren_nr_v4`)

<p align="center">
  <img src="./docs/assets/compare_znr_v43_night_indoor.jpg" alt="Night Torch Bounce Illumination and Castle Interior Comparison (Original vs zyren_nr_v3 vs zyren_nr_v4)" width="100%"/>
</p>

*Top row: Starry torchlit street where **`zyren_nr_v4`** renders warm indirect torch bounce across timber eaves and wet wheel ruts (**`RMS 5.78` [`+45%` vs. Orig, `+32%` vs. `zyren_nr_v3`], `HF 8.47` [`+76%` vs. Orig, `+56%` vs. `zyren_nr_v3`]**) while holding the starry night sky jet-black with **`0.0%` sky noise amplification**. Bottom row: Sunlit castle chamber interior showing plaster bounce light, floorboard grain (**`RMS 8.70`, `HF 10.36`**), and **`0.00%`** channel clipping.*

---

## Verified Hardware and Quality Benchmarks

All hardware telemetry JSON logs in [`reports/`](./reports/) were captured directly on an **`NVIDIA® GeForce® GTX 1650 Mobile`** (`TU117M`, `sm_75`, `4 GB` GDDR6, **zero Tensor Cores**) using **`TensorRT™ 11.5.0.63` FP16** and **`CUDA® 13.3`**.

<p align="center">
  <img src="./docs/assets/tu117m_benchmarks.svg" alt="ŽYREN NR GTX 1650 Mobile Hardware Latency and 13-Scene Live Scorecard" width="100%"/>
</p>

### 1. Real-Time DX11–CUDA Interop Latency & Footprint (`GTX 1650 Mobile`)

| Engine Tier | Input Tensor (`H×W×C`) | TRT Engine (`ONNX`) | TRT Device VRAM | Mean TRT Kernel (`ms`) | CUDA Flow (`ms`) | DX11 Batched Total (`ms`) | DX11 Sync Mean (`ms`) | Execution / NaNs |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`zyren_nr_v4` Balanced** (`640p`) | `352×640×8` | `60.01 MB` (`13.60 MB`) | **`18.06 MB`** | `4.830` | `0.071` | **`5.640`** | `5.946` | `CUDA Graph` / `0` |
| **`zyren_nr_v4` High ★** (`768p Flagship`) | `448×768×8` | `82.29 MB` (`13.63 MB`) | **`27.58 MB`** | **`7.029`** | **`0.086`** | **`7.850`** | **`8.222`** | **`CUDA Graph` / `0`** |
| **`zyren_nr_v4` Ultra** (`960p`) | `544×960×8` | `114.68 MB` (`13.67 MB`) | `41.56 MB` | `11.020` | `0.107` | **`11.930`** | `12.299` | `CUDA Graph` / `0` |
| **`zyren_nr_v4` Extreme** (`1280p`) | `736×1280×8` | `189.19 MB` (`13.77 MB`) | `97.99 MB` | `20.224` | `0.168` | `21.324` | `21.647` | `CUDA Graph` / `0` |
| **`zyren_nr_v3` Balanced** (`640p`) | `352×640×4` | `44.93 MB` (`7.72 MB`) | `19.82 MB` | `3.515` | `—` | **`4.090`** | `4.733` | `enqueueV3` / `0` |
| **`zyren_nr_v3` High** (`768p Fast`) | `448×768×4` | `63.48 MB` (`7.72 MB`) | `30.27 MB` | `4.931` | `—` | **`5.660`** | `5.984` | `enqueueV3` / `0` |
| **`zyren_nr_v3` Ultra** (`960p`) | `544×960×4` | `90.95 MB` (`7.72 MB`) | `45.95 MB` | `7.644` | `—` | `8.414` | `8.810` | `enqueueV3` / `0` |
| **`zyren_nr_v3` Extreme** (`1280p`) | `736×1280×4` | `154.99 MB` (`7.72 MB`) | `84.45 MB` | `13.286` | `—` | `14.318` | `14.714` | `enqueueV3` / `0` |
| **`zyren_nr_v1`** (Legacy) | `272×480×3` + `192×320×3` | `11.98 MB` (`1.37 MB`) | `15.25 MB` | `3.984` | `—` | `4.550` | `4.917` | `enqueueV3` / `0` |

### 2. Live 13-Scene Gameplay Quality Audit (`39` Full-Res `1080p` Captures)

| Scene Category | Model | Local Contrast (`RMS`) ↑ | Micro-Detail (`HF`) ↑ | Distant Haze (`FarDCP`) ↓ | Gamut Clip (`Ch0%`) ↓ | `zyren_nr_v4` Wins vs. `zyren_nr_v3` |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Day (`9` scenes)** | `Original` | `15.27` | `19.51` | `71.3` | `0.18%` | — |
| **Day (`9` scenes)** | `zyren_nr_v3` | `19.22` | `31.75` | `67.6` | `0.97%` | — |
| **Day (`9` scenes)** | **`zyren_nr_v4`** | **`20.38`** *(+33.5%)* | **`34.98`** *(+79.3%)* | **`66.3`** | **`0.12%`** *(`8.1×` cleaner)* | **`8/9` Sharpness · `8/9` Dehaze · `8/9` Gamut · `6/9` Contrast** |
| **Night (`3` scenes)** | `Original` | `4.52` | `4.38` | `11.2` | `1.88%` | — |
| **Night (`3` scenes)** | `zyren_nr_v3` | `4.37` | `4.70` | `4.6` | `18.65%` | — |
| **Night (`3` scenes)** | **`zyren_nr_v4`** | **`5.27`** *(+16.6%)* | **`6.79`** *(+55.0%)* | `5.6` | **`9.09%`** *(`2.1×` cleaner)* | **`3/3` Contrast · `2/3` Sharpness · `2/3` Gamut** |
| **Indoor (`1` scene)** | `Original` | `7.20` | `5.47` | `45.1` | `0.02%` | — |
| **Indoor (`1` scene)** | `zyren_nr_v3` | `8.12` | `9.90` | `42.0` | `0.17%` | — |
| **Indoor (`1` scene)** | **`zyren_nr_v4`** | **`8.70`** *(+20.8%)* | **`10.36`** *(+89.4%)* | `43.2` | **`0.00%`** *(Zero clip)* | **`1/1` Contrast · `1/1` Sharpness · `1/1` Gamut** |
| **All `13` Scenes** | **`zyren_nr_v4` ★** | **`15.99` (+31.4%)** | **`26.58` (+77.9%)** | **`50.5`** | **`2.18%` (`2.3×` cleaner)** | **`11/13` Sharpness · `10/13` Contrast · `11/13` Gamut · `9/13` Haze** |

- **Temporal Stabilization (`SVGF` Motion-Reprojected EMA):** Reduces frame-to-frame luminance flicker RMS by **`88.09%`** with `3×3` neighborhood variance clamping and depth-disocclusion / SAD scene-cut gating.
- **Shader Occupancy (`fxc.exe /T ps_5_0 /O3 /WX`):** `0` errors, `0` warnings across all 6 HLSL passes (`dcl_temps <= 14` — full Turing `sm_75` occupancy).
- **Private Core Automated Test Suite:** `48/48` unit, RepVGG fusion equivalence, ONNX export, and live `TensorRT™ 11.5 FP16` parity tests passing on `GTX 1650 Mobile`.

---

## Live Runtime Features and Controls

| Parameter | Default | Range | Description |
| :--- | :---: | :---: | :--- |
| **`MODEL_VERSION`** | **`zyren_nr_v4`** | `v1 / v2 / v3 / v4` | Live model switching with zero game restart between Flagship `zyren_nr_v4` (`8-ch`) and Fast `zyren_nr_v3` (`4-ch`) |
| **`QUALITY_TIER`** | **`High (768p)`** | `640p / 768p / 960p / 1280p` | Live internal resolution tier with automatic recurrent state reset on tier switch |
| **`V4 Motion Flow Mode`** | `Census 5x5 3-Level` | `3-Level / 2-Level / Off` | Quarter-res `CUDA®` `5×5 Census` optical flow driving temporal state warp & `SVGF` EMA |
| **`V4 Distant Dehaze (Koschmieder)`** | **`0.12`** | `0.00 – 0.50` | Coupled-ratio depth-gated inverse atmospheric scattering (`0%→50%` strictly monotonic, `0.000` sky/night diff) |
| **`V4 Perspective tan(FOV/2)`** | `0.65` | `0.45 – 1.15` | Camera half-FOV tangent for distortion-free 5-tap `FP32` view-space normals (`0.65 ≈ 66°` VFOV) |
| **`V4 Live Style (FiLM)`** | `Default` | `4` presets | Constant-shape `(1, 5)` runtime style conditioning inside Fixed-Shape `CUDA Graph` engines (`< 0.02 ms`) |
| **`Oklab Hue-Preserving Gamut Clip`** | `true` | Boolean | Exact Björn Ottosson `Oklab` gamut clipping, cutting out-of-gamut hue drift by `99.9%` |
| **`Pre-SR RCAS Sharpen` & Depth Guard** | `false` / `true` | `0.00 – 1.00` | Perceptual `sRGB` RCAS with `2× tex2DgatherR` Reversed-Z sky & silhouette protection (`0.0%` sky noise amp) |
| **`TEMPORAL_SMOOTHING`** | `0.85` | `0.00 – 0.95` | `SVGF` motion-reprojected EMA on `zyren_nr_v4` and LUT/Grid EMA on `v1–v3` |
| **`ADAPTIVE_HALF_RATE`** | `false` | Boolean | Skips alternating neural passes during slow camera movement, cutting average GPU time `~45%` |

---

## Technical Architecture Overview

1. **Dual-MRT Geometry Extraction:** Captures Pre-HUD `DX11` color + raw `FP32` Reversed-Z depth and reconstructs distortion-free 5-tap view-space normals and sky-attenuated curvature directly into two zero-copy `RGBA16F` CUDA surfaces.
2. **Quarter-Res `5×5 Census` Optical Flow & Recurrent State:** Computes a 3-level `5×5 Census` Hamming pyramid using single-cycle `__popc()` in **`0.086 ms`** on `TU117` (zero hardware `NVOFA` required), warping `16`-channel recurrent state with `3×3` variance clipping via the swappable [`IMotionVectorProvider`](./public_sdk/motion_vector_provider.h) interface.
3. **`zyren_nr_v4` Backbone:** Replaces bandwidth-bound depthwise convolutions and drifting batch statistics with fused dense **`BN-Free EDM2 RepConv`**, **`FP32-Safe EfficientViT`** at `H/16`, **`Compass-RoPE + Log-N` MHSA** at `H/32`, and constant-shape **Live FiLM**, executed via **`TensorRT™ 11.5 CUDA Graph`**.
4. **`SVGF` Motion-Reprojected EMA:** Reprojects previous-frame radiance modulation and additive specular maps along the `5×5 Census` flow field with `3×3` spatial variance clamping and scene-cut/disocclusion resets (**`-88.09%`** flicker RMS reduction).
5. **`1080p` Physical Composite & Coupled-Ratio Koschmieder:** Reconstructs full-resolution illumination via `3×3` Joint Bilateral Upsampling + `2×2` depth-stopped residual, applies linear radiance demodulation and strictly monotonic **Coupled-Ratio Koschmieder** dehazing, and finishes with `C¹` Reinhard roll-off, **`Oklab`** gamut clipping, and depth-guarded **`sRGB` RCAS**.

---

## Evaluated and Rejected Approaches

| Rejected / Superseded Approach | Where Tested / Evaluated | Exact Evidence & Reason for Rejection | Adopted Replacement |
| :--- | :---: | :--- | :--- |
| **Decoupled Koschmieder Veil Clamp** | Live 4-scene `12%` vs. `50%` sweep | Past `~16%`, the clamped veil froze while inverse transmission kept rising, reversing dehaze back toward `0%` at `50%` (`dDCP -6.03 → -2.89`). | **Coupled-Ratio Koschmieder** (strictly monotonic `0% → 50%`) |
| **Unstabilized `M/A` Heads & Disabled SAD Scene Cut** | Live DX11 motion audit | Missing `prev_luma_h4` disabled scene-cut detection (`scene_delta = 0`) and left raw shading outputs flickering frame-to-frame. | **Active `prev_luma_h4` SAD** + **`SVGF` Warped EMA (`-88.09%` flicker cut)** |
| **`NAFNet` (`LayerNorm2d + DW 3×3 + SimpleGate`)** | Live `GTX 1650` + `TRT 11.5` (`112×192`) | Measured `11.309 ms` / `28.5 MB` vs. dense `RepVGG 3×3` `3.521 ms` / `7.9 MB` (`3.21×` slower on `128-bit` bus). | Fused dense **`BN-Free EDM2 RepConv`** (`zyren_nr_v4`) & **`RepVGG`** (`zyren_nr_v3`) |
| **`Mamba / VMamba / Wave-Mamba` (`SS2D`)** | `ONNX → TensorRT™ 11.5` export audit | Lacks native ONNX/TRT operators, collapsing into slow sequential loops without custom `IPluginV3` kernels. | Native **`FP32-Safe EfficientViT`** (`0.360 ms`, `0` NaNs) + **`Compass-RoPE MHSA`** |
| **Hardware `NVOFA` & Neural Flow (`FastFlowNet`/`NeuFlow`)** | `TU117` silicon spec & latency audit | `TU117` omits hardware OFA; neural optical flow consumes `4.5–25 ms` alone. | Quarter-res **`CUDA® 5×5 Census (__popc)`** (`0.086 ms`) via `IMotionVectorProvider` |
| **One-Step Latent Diffusion (`pix2pix-turbo` / `SDXS` / `OSEDiff`)** | `GTX` vs. `RTX` architecture audit | Exceeds `> 65 ms` (`< 15 FPS`) without Tensor Cores and induces latent temporal boiling shimmer. | Pixel-space **`zyren_nr_v4` Radiance Demodulation + `JBU` + `SVGF` EMA** |
| **Classic `RepVGG BN`, `SiLU`, Pure-`FP16` `EffViT` & Interleaved `2D RoPE`** | Live `GTX 1650` & autograd proofs | `BN` drifts under `INT8`; `SiLU` adds `+40%` latency; pure `FP16 EffViT` hit `100%` NaN; interleaved RoPE stalled TRT (`11.65 ms` p95). | **`BN-Free True-EDM2`** + **`LeakyReLU(0.1)`** + **`FP32-Inner EffViT`** + **Contiguous `Compass-RoPE`** |
| **Legacy Linear `8`-Slice Grid & Unguarded `-0.22` RCAS** | Night frame audit | Lifted night black floor (`luma_p1 = 6.293`) and amplified night-sky noise by `+181.3%`. | **`Weber-Fechner μ=15`** + **`2× tex2DgatherR` Reversed-Z Guard (`0.0%` sky noise amp)** |

---

## Repository Scope and Proprietary Core

To safeguard months of specialized graphics & neural rendering R&D against automated scraping and unauthorized commercial cloning, **ŽYREN NR** follows a strict **Public Showcase + Private Core** separation:

```text
zyren-nr/
├── README.md                                     # Engineering showcase, visual comparisons & verified TU117M benchmarks
├── LICENSE                                       # All Rights Reserved — Research Showcase & Proprietary Core Notice
├── THIRD_PARTY_NOTICES.md                        # Warhorse Studios / PLAION screenshot carve-out & trademark notices
├── docs/
│   ├── ARCHITECTURE.md                           # High-level C4 pipeline architecture & subsystem overview
│   └── assets/                                   # 4 live 1080p visual comparison boards & 2 vector SVG diagrams
├── public_sdk/
│   ├── motion_vector_provider.h                  # Public abstract C++17 IMotionVectorProvider interface
│   └── check_sm75_compat.py                      # Standalone CUDA / PyTorch / TensorRT FP16 sm_75+ hardware verifier
└── reports/                                      # 43 verified GTX 1650 Mobile JSON latency, VRAM & quality telemetry logs
```

### Run the Standalone `sm_75+` Hardware Diagnostic (`public_sdk`)

```powershell
# Verify local CUDA Toolkit, PyTorch, and TensorRT FP16 execution parity on Turing sm_75+ GPUs
python public_sdk/check_sm75_compat.py
```

### Technical Evaluation & NDA Inquiries

The complete **ŽYREN NR** private core (`zyren_nr_v1..v4` PyTorch architectures, multi-domain loss stack, `C++17 / CUDA 13` ReShade add-on, `5×5 Census` + `SVGF` kernels, `6-pass` HLSL composite shader, and `48/48` verification suite) is maintained privately by **ŽYREN FRAME / Mohamed Abouzaid** and sealed with an independent cryptographic SHA-256 manifest. Technical recruiters, engineering teams, or partners interested in reviewing the private core under NDA or discussing licensing may visit **[zyrenframe.com/systems/zyren-nr/](https://zyrenframe.com/systems/zyren-nr/)**, write to **`contact@zyrenframe.com`**, or submit an inquiry via **[GitHub Issues](https://github.com/MONaser04/zyren-nr/issues/new/choose)**.

---

## References and Research Provenance

| Method / Work | Citation | Role in ŽYREN NR |
| :--- | :--- | :--- |
| **SVGF** *(Spatiotemporal Variance-Guided Filtering)* | Schied et al., *ACM/EG HPG*, 2017 | Motion-reprojected EMA on shading outputs + `3×3` variance clamp + disocclusion reset (`-88.1%` flicker) |
| **Koschmieder Law & Dark Channel Prior** | Koschmieder, 1924; He, Sun & Tang, *CVPR 2009 / IEEE TPAMI 2011* | Coupled-ratio depth-gated inverse atmospheric scattering (`0%→50%` monotonic, `0.000` sky/night impact) |
| **Oklab Perceptual Color Space & Gamut Clipping** | Björn Ottosson, 2020–2021 (`gamut_clip_adaptive_L0_0_5`) | Exact `IEC 61966-2-1` + `Halley` hue-preserving gamut clipping (`-99.9%` OOG hue drift) |
| **AMD FidelityFX™ FSR 1.0 RCAS** | AMD GPUOpen (`FsrRcasF`) | Perceptual `sRGB` `0.1875` sharpening + `2× tex2DgatherR` 2nd-derivative Reversed-Z guard |
| **EDM2** *(Magnitude-Preserving Convs & Post-Hoc EMA)* | Karras et al., *IEEE/CVF CVPR*, 2024 | Spherical unit-norm `BNFreeEDM2RepConv` + external `g`-gate + `Post-Hoc EMA` |
| **EfficientViT** *(ReLU Linear Attention)* | Cai et al., *IEEE/CVF ICCV*, 2023 | `FP32-Inner Safe` `O(N)` global context at `H/16` (`0.360 ms`, `0` NaNs) |
| **Compass-RoPE & `Log-N` Scaling** | *Compass-RoPE*, 2026; Chiang et al., 2022 | Contiguous isotropic polar `2D RoPE` (`N_ref=336`) in bottleneck `MHSA` |
| **Joint Bilateral Upsampling (JBU)** | Kopf et al., *ACM Trans. Graph. (SIGGRAPH)*, 2007 | `1080p` `3×3` Depth+Normal+Luma JBU & `2×2` depth-stopped residual upsampling |
| **Radiance Demodulation NSR** | Li et al., *IEEE/CVF CVPR*, 2024 | `Gamma-2.0` linear demodulation (`M·I² + A + D_synth`) + `C¹` Reinhard shoulder |
| **HDRNet & Image-Adaptive 3D LUTs** | Gharbi et al., *SIGGRAPH 2017*; Zeng et al., *TPAMI 2022* | `17³` adaptive basis LUT + `Weber-Fechner μ=15` `12`-slice bilateral grid (`zyren_nr_v3`) |
| **RepVGG & `NTIRE 2026` Efficient SR** | Ding et al., *CVPR 2021*; *11th NTIRE @ CVPR 2026* | Structural re-parameterization into flat dense `3×3`/`5×5` convolutions |
| **FiLM & ControlNet Zero-Init** | Perez et al., *AAAI 2018*; Zhang et al., *ICCV 2023* | Zero-init depth graft (`zyren_nr_v3`) & constant-shape `(1, 5)` live style FiLM (`zyren_nr_v4`) |
| **FIRE, SingularClip & `DA-QAT`** | Han *ICLR 2026 Oral*; Kastner *CoLLAs 2026*; *CVPRW 2026* (`arXiv:2604.20291`) | Offline plasticity protection (`0.00 ms` runtime) & post-fusion quantization |

---

## Legal Notice, Trademarks, and Licensing

- **Proprietary Showcase License:** Original documentation, vector diagrams (`*.svg`), hardware telemetry logs (`reports/`), and public SDK files (`public_sdk/`) in this repository are copyrighted by **ŽYREN FRAME / Mohamed Abouzaid** under **[LICENSE](./LICENSE)** (*All Rights Reserved*). See **[THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md)** for full attributions and carve-outs.
- **Game Media & Trademarks:** **NVIDIA®**, **GeForce®**, **TensorRT™**, and **CUDA®** are trademarks/registered trademarks of NVIDIA Corporation. **DirectX®** is a registered trademark of Microsoft Corporation. **AMD FidelityFX™** is a trademark of Advanced Micro Devices, Inc. **ReShade** is developed by Patrick Mours (crosire) and contributors. ***Kingdom Come: Deliverance®*** is a trademark of **Warhorse Studios s.r.o. / PLAION GmbH**; gameplay comparison screenshots in `docs/assets/*.jpg` remain the exclusive property of their respective copyright holders and are included strictly for non-commercial technical evaluation and commentary under Warhorse Studios / PLAION fan content guidelines.
- **Offline / Single-Player Use Only (Anti-Cheat Notice):** Consistent with official ReShade `6.x` depth-buffer policies, **ŽYREN NR** is designed exclusively for **offline, single-player** games. Depth-accessing ReShade add-ons must never be used in online multiplayer titles protected by anti-cheat software (`EAC`, `BattlEye`, `Vanguard`, etc.).
- **Zero Proprietary Redistribution:** This repository distributes **no** vendor runtime binaries (`*.dll`, `*.exe`), **no** compiled add-ons (`*.addon64`), **no** model weights (`*.safetensors`, `*.engine`, `*.pt`), and **no** game data files.
