---
name: axis-math-geometry-trigonometry
description: "Applied Euclidean, projective, and computational geometry for AXIS OCR (L1–L4): skew-angle trigonometry, 1000x1000 normalized grids, IoU/convex hulls, and RTL Arabic row-metric nuqat expansion."
license: MIT
---

# AXIS Geometry & Trigonometry (L1–L4 Layout & Crops)

Evolved from `mathematics-skills/geometry-and-trigonometry` for AXIS OCR (`libs/lens-cv`, `libs/native-vision`, `libs/zonal-block`, `libs/pipeline-models`).

## When to Activate

- Estimating document or zonal skew angles (`estimate_skew_angle_wasm`, `estimate_skew_angle_zonal_wasm`, `libs/lens-cv/src/preprocess/deskew.util.ts`).
- Computing bounding-box intersections, IoU, tight ink bounds (`tight_bounds_wasm`), or 1000×1000 normalized grid transforms (`NORMALIZED_GRID_SIZE`).
- Adjusting Arabic RTL line padding (`expandBoxWithRowMetrics`) or projecting retry/HRO crops back to source page coordinates.

## Core AXIS Rules

1. **Noise-floor deadband on deskew:** Separate $90^\circ$ coarse rotation (`detect_rotation_90_degrees_wasm`) from continuous skew $\theta$. Skip sub-pixel rotation when $|\theta|$ lies inside the angle-estimation noise floor so clean digital PDFs avoid unnecessary interpolation blur.
2. **Canonical source projection on retries:** Project every L4 zonal retry and HRO super-resolution box back onto canonical source-page coordinates (`NORMALIZED_GRID_SIZE = 1000`) rather than chaining crops on already-resampled patches; chained warps compound rounding error and clip diacritics.
3. **Arabic RTL nuqat expansion (`libs/zonal-block/src/utils/zones/zones-line-resolve.util.ts`):** Apply `expandBoxWithRowMetrics` using `ARABIC_ROW_EXPAND_RATIO = 0.15` capped at `ARABIC_ROW_EXPAND_MAX_PX = 18` px `[verified]`. Clamp top and bottom margins strictly to page bounds and adjacent-row midlines so upward nuqat padding never bleeds into the neighboring Commercial Register row.
4. **Refusal before decode:** Validate crop geometry (positive width/height, finite coordinates, within source bounds, minimum readable pixel span) before handing a rect to Tesseract or ONNX workers.
5. **Verification gates:** Validate geometry changes with `npm run eval:zonal-fit-parity`, `npm run eval:zonal-crop-worker-parity`, and `npm run eval:cr-cell-tilt`.
