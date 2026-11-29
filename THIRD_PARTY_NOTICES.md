# Third-Party Notices, Trademarks, and Media Attributions

**ŽYREN NR (`ZNR`)** public documentation, original vector diagrams (`*.svg`), hardware telemetry reports (`reports/*.json`), and public diagnostic utilities (`public_sdk/`) are governed by **[LICENSE](./LICENSE)** (*All Rights Reserved*).

---

## 1. Third-Party Gameplay Comparison Screenshots (`docs/assets/*.jpg`)

The four composite visual evaluation images in `docs/assets/` (`hero_znr_v43_showcase.jpg`, `compare_znr_v43_day_triad.jpg`, `compare_znr_v43_landscape_dehaze.jpg`, and `compare_znr_v43_night_indoor.jpg`) contain real-time rendered comparison frames captured from ***Kingdom Come: Deliverance®***:

- **Copyright Holder:** **Warhorse Studios s.r.o. / PLAION GmbH**.
- **Non-Commercial Evaluation Only:** These `.jpg` comparison images remain the exclusive intellectual property of Warhorse Studios s.r.o. / PLAION GmbH. No license or sublicensing right is granted for commercial use or redistribution; they are presented solely for personal, non-commercial technical evaluation, commentary, and benchmarking in accordance with Warhorse Studios / PLAION fan content guidelines.
- Original vector diagrams (`docs/assets/architecture_znr_v43_pipeline.svg` and `docs/assets/tu117m_benchmarks.svg`) are original works of **ŽYREN FRAME / Mohamed Abouzaid**.

---

## 2. Trademarks (Nominative Fair Use)

This repository is an independent engineering project and is **not affiliated with, endorsed by, sponsored by, or connected with NVIDIA Corporation, Microsoft Corporation, Advanced Micro Devices, Inc., Warhorse Studios s.r.o., or PLAION GmbH**:

- **NVIDIA®**, **GeForce®**, **TensorRT™**, and **CUDA®** are trademarks or registered trademarks of NVIDIA Corporation.
- **DirectX®** is a registered trademark of Microsoft Corporation.
- **AMD FidelityFX™** is a trademark of Advanced Micro Devices, Inc.
- **ReShade** is developed by Patrick Mours (crosire) and contributors (`BSD-3-Clause`).
- ***Kingdom Come: Deliverance®*** is a trademark of Warhorse Studios s.r.o. / PLAION GmbH.

---

## 3. Referenced Upstream Technologies & Academic Methods

This public showcase repository distributes **no** vendor binaries (`*.dll`, `*.exe`), **no** third-party source code, **no** model weights, and **no** game data files. External technologies referenced in architecture documentation and benchmarks belong to their respective owners and licenses:

| Referenced Technology / Method | Upstream / Author | License / Provenance |
| :--- | :--- | :--- |
| **ReShade `6.x` Add-on API** | `github.com/crosire/reshade` | `BSD-3-Clause` (offline / single-player depth access policy) |
| **AMD FidelityFX™ FSR 1.0 (`FsrRcasF`)** | Advanced Micro Devices, Inc. (`GPUOpen`) | `MIT License` (`Copyright (c) 2021 Advanced Micro Devices, Inc.`) |
| **Oklab Perceptual Color Space & Gamut Clipping** | Björn Ottosson (2020–2021) | `Public Domain / MIT License` |
| **NVIDIA® CUDA® Toolkit & TensorRT™** | NVIDIA Corporation | NVIDIA® CUDA® EULA / TensorRT™ SLA (`Apache-2.0` OSS headers) |
| **SVGF, Koschmieder, EDM2, EfficientViT, Compass-RoPE, JBU, HDRNet, RepVGG, FiLM** | Peer-reviewed academic publications (`SIGGRAPH`, `CVPR`, `ICCV`, `HPG`, `ICLR`) | Cited purely for scholarly architectural provenance |
