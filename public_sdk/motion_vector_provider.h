// =============================================================================
// ŽYREN NR (ZNR) — Public Abstract Motion Vector Provider Interface
// Copyright (c) 2026 ŽYREN FRAME / Mohamed Abouzaid. All Rights Reserved.
//
// This public header defines the swappable GPU motion-vector interface used by
// the proprietary ŽYREN NR real-time runtime. Concrete implementations (such as
// the TU117 zero-NVOFA 5x5 Census CUDA provider) reside in the private core.
// =============================================================================

#pragma once

#include <cuda_fp16.h>
#include <cuda_runtime.h>
#include <cstdint>
#include <string>

namespace zyren {

enum class FlowMode : int {
    Census3Level = 0,
    Census2Level = 1,
    Off = 2,
};

struct FlowConfig {
    FlowMode mode = FlowMode::Census3Level;
    bool reset_temporal = false;
    float sad_cut_threshold = 0.08f;
    float var_clip_sigma = 1.5f;
};

class IMotionVectorProvider {
public:
    virtual ~IMotionVectorProvider() = default;

    virtual bool initialize(int width_full, int height_full, int state_c, std::string& out_error) = 0;
    virtual void shutdown() = 0;

    virtual cudaError_t warp_and_clip_state(
        const float* d_curr_luma_h4,
        const float* d_curr_depth_h4,
        const __half* d_next_state,
        __half* d_prev_state,
        const float* d_sad_accum,
        int sad_denom,
        const FlowConfig& cfg,
        cudaStream_t stream) = 0;
};

}  // namespace zyren
