---
name: axis-math-mathematical-modeling
description: "Mathematical modeling of host resources and compute feasibility for AXIS OCR: Leontief bottleneck ranking, supply/demand ratios (FEASIBLE_RATIO 1.3, RETAIN_RATIO 1.0, K_COPIES 4), and GPU offload break-even modeling."
license: MIT
---

# AXIS Mathematical Modeling (Resource & Compute Feasibility)

Evolved from `mathematics-skills/mathematical-modeling` for AXIS OCR (`libs/resource-profile/src/resource-feasibility.util.ts`, `resource-rank.util.ts`, `resource-gpu-feasibility.util.ts`, `resource-profile-select.util.ts`).

## When to Activate

- Modeling memory/CPU/VRAM headroom, host tier classification (`CONSTRAINED`, `BALANCED`, `HIGH`), or buffer amplification across Web Workers and WASM arenas.
- Evaluating local 6 GB VRAM vs. burst-GPU or WebGPU vs. CPU offload break-even.

## Core AXIS Rules

1. **Leontief bottleneck production model (`resource-feasibility.util.ts`, `resource-rank.util.ts`):** Compute per-axis headroom ratios $r_{\text{mem}} = \text{supply}_{\text{mem}}/\text{demand}_{\text{mem}}$ and $r_{\text{cpu}} = \text{supply}_{\text{cpu}}/\text{demand}_{\text{cpu}}$ (`supplyOf`, `demandOf`, `ratiosOf`), where the limiting resource governs feasibility (`rankHost`, `composeKnobs`).
2. **Verified AXIS modeling constants:** Respect `FEASIBLE_RATIO = 1.3` (tier upgrade headroom), `RETAIN_RATIO = 1.0` (retention floor), `K_COPIES = 4` (worst-case RGBA/OffscreenCanvas/WASM buffer copy multiplier), and bounded ratio normalization `normalizeRatio(r) = r / (1 + r)` with inverse `denormalizeRatio(s) = s / (1 - s)` `[verified]`.
3. **GPU amortization & cold-start break-even (`resource-gpu-feasibility.util.ts`):** Gate WebGPU/CUDA offload on `usableGpu`, `gpuSupplyBytes`, and `gpuFits` (`GPU_WORKER_CREDIT = 1`). Model total session wall time as $T_{\text{init}} + n \cdot T_{\text{warm}}$ rather than warm latency alone—on single-page runs, cold shader compilation can outweigh warm speedup.
4. **Sensitivity & dimensional consistency:** Keep units explicit (bytes vs. MiB, pixels vs. MP, ms vs. s) and verify every performance model against measured `/scan` wall and PSS on real fixtures rather than extrapolating synthetic microbenchmarks.
