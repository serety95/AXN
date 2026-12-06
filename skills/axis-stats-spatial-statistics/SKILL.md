---
name: axis-stats-spatial-statistics
description: "2D spatial layout statistics for AXIS OCR (L3–L5): horizontal/vertical ink projection profiles, table grid and rule detection, sub-glyph row-mass discriminators for Arabic-Indic digits (7 vs 8, 2 vs 3, 1 vs 7), and spatial density."
license: MIT
---

# AXIS Spatial Statistics (2D Page Layout & Sub-Glyph Mass)

Evolved from `statistics-probability-skills/spatial-statistics` for AXIS OCR (`libs/native-vision/crate/src/table_grid.rs`, `layout_kernels.rs`, `zonal.rs`, `libs/sub-glyph-intelligence/src/utils/indic-row-mass.util.ts`).

## When to Activate

- Detecting table grids, horizontal/vertical rules, row baselines, column gutters, or wrapped multi-line cell splits (`detect_table_grid`, `detect_horizontal_rules`, `detect_vertical_rules`, `zonal_patch_projection_wasm`).
- Disambiguating visually similar Arabic-Indic digits using spatial ink mass distributions (`indicSevenEightFromCrop`, `indicTwoThreeFromCrop`, `indicOneSevenFromCrop`, `applyIndicRowMass`).

## Core AXIS Rules

1. **1D/2D ink projection valleys:** Use normalized row and column ink-density projections (`zonal_patch_projection_wasm`, `layout_kernels_pass_wasm`) to find clean inter-line and inter-column cut valleys; slice tall multi-line Commercial Register cells (`> 120 px`) only at statistically deep projection minima so Arabic ascenders/descenders are never bisected.
2. **Spatial row-mass tie-breakers (`indic-row-mass.util.ts`):** Resolve mirror/stroke-similar Arabic-Indic digit pairs (`٧` vs `٨`, `٢` vs `٣`, `١` vs `٧`) using top/bottom row-mass distribution ratios (`applyIndicRowMass`) strictly as a deterministic tie-breaker when optical confidence is ambiguous—never override high-confidence non-confusable glyphs.
3. **Spatial clustering of errors:** Document image defects (vignetting, fold creases, stamp overlays, scanner blur) are spatially autocorrelated across adjacent cells. Account for 2D spatial correlation when diagnosing zonal failures (`eval:cr-column-consistency`, `eval:cr-band-evidence`, `eval:cr-wrapped-cell-join`).
4. **Companion routing:** For curved or heavily warped tables, pair with `banking-ocr-table-grid-viterbi-pro`.
