---
name: axis-math-differential-equations
description: "PDE-inspired image filtering and illumination modeling for AXIS OCR (L2): anisotropic diffusion, bilateral and guided edge-preserving filters, background illumination fields, and specular hotspot inpainting."
license: MIT
---

# AXIS Differential Equations & Diffusion Filtering (L2 Lens)

Evolved from `mathematics-skills/differential-equations` for AXIS OCR (`libs/native-vision/crate/src/denoise.rs`, `hotspot_inpaint.rs`, `flash_burn.rs`, `libs/lens-cv/src/preprocess/guided-filter.util.ts`, `background-illumination.util.ts`).

## When to Activate

- Tuning edge-preserving denoising (`apply_bilateral_edge_preserve_wasm`, `apply_adaptive_bilateral_wasm`, `guided-filter.util.ts`).
- Removing uneven shadow/vignetting illumination fields (`background-illumination.util.ts`) or recovering specular flash-burn glare (`recover_flash_burn_wasm`, `spatial_inpaint_hotspots_wasm`, `temporal_inpaint_hotspots_wasm`).

## Core AXIS Rules

1. **Scale separation for illumination PDEs:** Model camera/scan shading as $I(x,y) \approx R(x,y)\cdot L(x,y)$ where illumination $L$ satisfies a smooth low-frequency boundary-value approximation. Always set the smoothing kernel radius strictly larger than $3\times$ the maximum character stroke width so dark strokes are not hollowed out into rings `[proved]`.
2. **Edge-stopping diffusivity over isotropic heat diffusion:** Standard Gaussian blur (linear heat equation $\partial_t u = \Delta u$) smears Arabic dots and thin strokes indiscriminately. Prefer edge-preserving bilateral (`apply_adaptive_bilateral_wasm`) or guided filters (`guided-filter.util.ts`) whose conductance decays across high-gradient ink boundaries.
3. **Harmonic/boundary-preserving glare inpainting:** Restrict specular hotspot inpainting (`spatial_inpaint_hotspots_wasm`, `temporal_inpaint_hotspots_wasm`) to pixels flagged by `measure_highlight_clip_ratio_wasm`; never hallucinate ink inside clipped zones—only reconstruct background continuity and warn the quality gate when text regions are clipped.
4. **Stability & parity:** Enforce CFL/step-size stability bounds on iterative schemes and verify flash-burn changes with `npm run eval:flash-burn-parity` and `npm run check:native-vision-parity`.
