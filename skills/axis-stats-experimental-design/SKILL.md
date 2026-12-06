---
name: axis-stats-experimental-design
description: "Experimental design for AXIS OCR paired A/B gates and latency trials: zero-regression paired comparisons (gained > 0, lost = 0), counterbalanced ABBA warm/cold benchmarks, fixture isolation, and default-off rollout flags."
license: MIT
---

# AXIS Experimental Design (Paired Gates & A/B Trials)

Evolved from `statistics-probability-skills/experimental-design` for AXIS OCR (`scripts/ml/eval/`, `package.json`, `model-evaluation-suite`).

## When to Activate

- Designing an accuracy A/B gate, latency/memory benchmark (`eval:cr-measure-all`, `eval:independent-server-reader-ab`), or GPU off/auto/gpu parity trial.
- Setting acceptance criteria and rollout flags before changing any preprocessing, decoding, or parsing stage.

## Core AXIS Rules

1. **Paired design on identical approved fixtures:** Run baseline and candidate on the exact same fixture set, settings, and scoring canonicalizer (`--strict-baseline` for `eval:cr-cell-accuracy`). Pre-register the acceptance gate (`gained > 0`, `lost = 0`, wall-clock / memory delta) before inspecting results.
2. **Counterbalanced ABBA latency blocks:** Browser and GPU benchmarks drift over time due to thermal throttling, CPU boost decay, OS caches, and WASM/ONNX warmup. Separate cold-start runs from steady-state warm runs and alternate execution order (`A-B-B-A` or randomized blocks) with fixed repetition counts.
3. **Default-off gating for read-changing experiments:** Any experiment that alters emitted OCR reads must ship behind a default-off feature flag until paired evaluation passes and the owner explicitly promotes it.
4. **Canonical AXIS eval scripts:** Select the narrowest matching gate (`eval:cr-cell-accuracy`, `eval:cr-product-cer`, `eval:cr-cell-compare`, `eval:cr-row-records`, `eval:cr-attribution-pair`, `eval:arabic-numerals`, `eval:numeric-intelligence`, `eval:nid-cross-check`, `eval:gates`).
