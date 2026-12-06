---
name: axis-math-topology
description: "Digital topology and connected-component invariants for AXIS OCR (L2–L5): 4/8-connected labeling, Euler characteristic and hole counts for glyph topology, hysteresis thresholding, and Arabic nuqat/zero-preserving morphology."
license: MIT
---

# AXIS Digital Topology & Glyph Structure (L2–L5)

Evolved from `mathematics-skills/topology` for AXIS OCR (`libs/native-vision/crate/src/component_labeling.rs`, `glyph_topology.rs`, `morphology.rs`, `speckle.rs`, `threshold.rs`, `libs/sub-glyph-intelligence/src/utils/glyph-topology.util.ts`).

## When to Activate

- Analyzing connected components (`component_labeling.rs`), glyph loops/holes/endpoints (`analyze_glyph_topology_wasm`, `analyzeGlyphTopology`), or sub-glyph structural confusion.
- Tuning binarization bimodality (`assess_otsu_bimodality_wasm`), dual-threshold hysteresis (`apply_hysteresis_threshold_wasm`), morphological extrema (`separable_extremum_wasm`), or micro-speckle removal (`purge_binary_micro_speckle_wasm`).

## Core AXIS Rules

1. **Consistent Jordan connectivity pairs:** Use dual foreground/background connectivity (8-connected foreground with 4-connected background, or vice versa) in `component_labeling.rs` so the discrete Jordan curve theorem holds and holes inside digits (`0`, `6`, `8`, `9`, `٥`, `٩`) are counted consistently `[proved]`.
2. **Topological glyph invariants:** Use Euler characteristic $\chi = C - H$ (components minus holes), loop counts, stroke endpoints, and junctions (`analyze_glyph_topology_wasm`, `libs/sub-glyph-intelligence/src/utils/glyph-topology.util.ts`) as scale- and mild-skew-invariant features for ambiguous digit/character verification.
3. **Protect Arabic nuqat and Arabic-Indic zero (`٠`):** Arabic diacritical dots (`ب/ت/ث/ن/ي`) and the digit `٠` are tiny isolated connected components. Before running `purge_binary_micro_speckle_wasm` or morphological opening, verify the minimum-area threshold against median line stroke height and proximity to the text baseline so valid `٠` digits and nuqat are never erased.
4. **Bimodality before global Otsu:** Run `assess_otsu_bimodality_wasm` and `audit_binary_plane_wasm` before committing a single global threshold; fall back to local adaptive (`adaptive_binarize`) or hysteresis (`apply_hysteresis_threshold_wasm`) on shadowed or stamped patches.
5. **Verification gates:** Check glyph segmentation and native parity via `npm run check:native-vision-parity` and `npm run check:digit-glyph-segmentation-parity`.
