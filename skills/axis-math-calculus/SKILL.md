---
name: axis-math-calculus
description: "Discrete image calculus for AXIS OCR (L1–L2): Sobel/Laplacian blur and edge metrics, stroke-width variance, integral-image local thresholds, bicubic resampling, and unsharp masking."
license: MIT
---

# AXIS Image Calculus (Blur, Edges, Resampling)

Evolved from `mathematics-skills/calculus` for AXIS OCR (`libs/native-vision/crate/src/stage_quality.rs`, `bicubic.rs`, `sharpen.rs`, `hro_super_res.rs`, `libs/lens-cv/src/preprocess/image-metrics.util.ts`).

## When to Activate

- Designing or tuning pre-OCR sharpness, blur, contrast, or stroke-width quality gates (`compute_stage_quality`, `laplacian_variance`, `sobel_edge_stats`, `stroke_width_variance_score`).
- Implementing integral-image local statistics (Sauvola/mean-variance), bicubic upscaling (`bicubic_upscale_wasm`), HRO enhancement (`hro_fallback_enhance_wasm`), or unsharp sharpening (`apply_document_unsharp_wasm`).

## Core AXIS Rules

1. **Resolution-aware Laplacian & Sobel scoring:** Normalize $\text{Var}(\nabla^2 I)$ (`laplacian_variance`) and gradient-magnitude quantiles (`sobel_edge_stats`) against image resolution and ink coverage so large blank margins on high-DPI scans do not masquerade as blur.
2. **$O(1)$-per-pixel integral images:** Use summed-area tables (`f64` or `u64` accumulators to prevent 32-bit overflow on 4 MP frames) for local mean and local variance in adaptive binarization and Sauvola windows `[proved]`.
3. **Bounded bicubic & unsharp overshoot:** Clamp Catmull-Rom / bicubic interpolation (`bicubic_upscale_wasm`) and unsharp gain (`apply_document_unsharp_wasm`) to $[0, 255]$ without ringing halos around thin Arabic strokes or decimal separators.
4. **Downstream CER over visual aesthetics:** Prove every derivative/sharpening/upscaling tweak improves downstream OCR on paired fixtures (`npm run eval:cr-cell-accuracy`), never on visual appearance alone.
5. **Rust/WASM first:** Keep convolution and resampling loops in `libs/native-vision` off the UI thread; verify degenerate inputs with `npm run check:native-vision-input-guard`.
