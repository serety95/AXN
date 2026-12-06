---
name: axis-cv-math-master
description: "Master router for AXIS Agentic Computer Vision Mathematics & Statistics in AXN: dispatches all 29 SkillDB mathematics and statistics-probability topics across 28 split AXIS-evolved atomic skills grounded in L0–L7 OCR, Rust/WASM, calibration, paired eval, and control theory."
license: MIT
---

# AXIS Agentic Computer Vision — Math & Statistics Master (AXN Router)

Top-level mathematical, statistical, probabilistic, and numerical router for **AXIS OCR** (`L0` intake through `L7` Brain, `libs/lens-cv`, `libs/native-vision`, `libs/native-lm`, `libs/native-brain`, `libs/adaptive-intelligence`, `libs/confidence-estimator`, `libs/resource-profile`, `libs/sub-glyph-intelligence`, `libs/zonal-block`, and `scripts/ml/eval`).

Evolves all **29 SkillDB skills** (`mathematics-skills`: 17, `statistics-probability-skills`: 12) into **28 lean, atomic AXIS-native skills** inside AXN (plus an explicit scope-out for `knot-theory`). Load only the 1–2 atomic skills matching the active pipeline layer to keep context sharp.

## Mathematics Skills (16 Atomic Skills)

| SkillDB topic | Evolved AXN skill | Primary AXIS layers & code |
| --- | --- | --- |
| `linear-algebra` | `axis-math-linear-algebra` | L1–L5 · DLT homography SVD, NCHW tensors, LinUCB (`libs/native-vision`, `libs/adaptive-intelligence`) |
| `geometry-and-trigonometry` | `axis-math-geometry-trigonometry` | L1–L4 · skew, 1000×1000 grid, `expandBoxWithRowMetrics` (`libs/lens-cv`, `libs/zonal-block`) |
| `calculus` | `axis-math-calculus` | L1–L2 · Sobel/Laplacian blur, integral images, bicubic/HRO (`stage_quality.rs`, `bicubic.rs`) |
| `complex-analysis` | `axis-math-complex-analysis` | L2 · 2D DFT/FFT guilloché & halftone suppression (`pattern_subtract.rs`) |
| `differential-equations` | `axis-math-differential-equations` | L2 · bilateral/guided filters, illumination PDEs, glare inpainting (`denoise.rs`, `flash_burn.rs`) |
| `topology` | `axis-math-topology` | L2–L5 · connected components, Euler/hole glyph topology, Arabic nuqat/`٠` preservation (`glyph_topology.rs`, `speckle.rs`) |
| `probability-theory` | `axis-math-probability-theory` | L5–L7 · log-space CTC/beam, hierarchical floor & geoMean confidence (`libs/native-lm`, `libs/confidence-estimator`) |
| `optimization` | `axis-math-optimization` | Control & Flywheel · 0-1 budget knapsack (`BUDGET_BUCKET_MS = 100`), Pareto triangle (`budget-knapsack.ts`) |
| `mathematical-modeling` | `axis-math-mathematical-modeling` | Control · Leontief rank (`FEASIBLE_RATIO = 1.3`, `K_COPIES = 4`), GPU break-even (`libs/resource-profile`) |
| `discrete-mathematics` | `axis-math-discrete-mathematics` | Orchestration & L5 · task DAGs, cycle-free graph, bounded beam/lattice, DAWG/trie, grapheme DP |
| `numerical-methods` | `axis-math-numerical-methods` | Polyglot · IEEE-754 guards, Welford `RunningStats`, FP16/INT8 quantization error (`numeric.util.ts`, `input_guard.rs`) |
| `testing-numerical-code` | `axis-math-testing-numerical-code` | Verification · analytical oracles, invariants, Rust/WASM vs TS parity gates (`check:native-vision-parity`, `check:brain-parity`) |
| `real-analysis` | `axis-math-real-analysis` | Control & Calibration · Lyapunov termination (`MAX_RETRY_PASSES = 3`, `K_max = 3`), monotonicity & hysteresis |
| `number-theory` | `axis-math-number-theory` | L7 Brain · Luhn PAN, Mod-11 TRN, Mod-97 IBAN, MRZ, minor-unit math, **strict Egyptian NID Luhn prohibition** (`checksums.rs`) |
| `abstract-algebra` | `axis-math-abstract-algebra` | L2 & L5 · $C_4 \subset D_4$ orientation group (`rotation90.rs`), tropical/log semirings, provenance lattice |
| `mathematical-logic` | `axis-math-mathematical-logic` | Guardrails · `mayModify` conservation, monotonic write-rank, immutable gate registry, PDPL non-egress |
| `knot-theory` | *Explicitly out-of-scope* | Planar 2D document OCR has no 3D ambient isotopy; use `axis-math-topology` and `banking-ocr-table-grid-viterbi-pro` instead. |

## Statistics & Probability Skills (12 Atomic Skills)

| SkillDB topic | Evolved AXN skill | Primary AXIS layers & code |
| --- | --- | --- |
| `bayesian-statistics` | `axis-stats-bayesian-statistics` | L5–L7 · calibrated posterior fusion, MBR, empirical-Bayes shrinkage (`PRIOR_OBSERVATION_WEIGHT = 3`), Thompson |
| `multivariate-statistics` | `axis-stats-multivariate-statistics` | L2 & Routing · `LinUcbBandit` feature vectors, deterministic color-subspace stamp clustering |
| `regression-analysis` | `axis-stats-regression-analysis` | Calibration · `PlattCalibrator`, $O(n \log n)$ isotonic PAV, ECE/Brier (`CALIBRATION_MIN_SAMPLES = 60`, `CALIBRATION_MAX_ECE = 0.12`) |
| `spatial-statistics` | `axis-stats-spatial-statistics` | L3–L5 · 2D ink projections, table grids (`detect_table_grid`), Arabic-Indic row-mass discriminators (`indic-row-mass.util.ts`) |
| `descriptive-statistics` | `axis-stats-descriptive-statistics` | Eval · grapheme CER/EMR counts (`evaluateRoiBatch`), skewed latency quantiles (median/IQR/p95) |
| `inferential-statistics` | `axis-stats-inferential-statistics` | Eval & Risk · exact McNemar, Clopper-Pearson/Wilson (`wilsonInterval`), RCPS (`SelectiveRiskController`), power/MDE |
| `nonparametric-statistics` | `axis-stats-nonparametric-statistics` | Eval · Wilcoxon signed-rank on paired CER, document-level cluster bootstrap, permutation tests |
| `experimental-design` | `axis-stats-experimental-design` | Eval · zero-regression paired gates (`gained > 0, lost = 0`), counterbalanced ABBA latency trials, default-off flags |
| `survey-sampling` | `axis-stats-survey-sampling` | Data · document-unit leak-free splits, cluster $N_{\text{eff}}$, channel/script stratification, GT vs teacher provenance |
| `causal-inference` | `axis-stats-causal-inference` | Attribution · L2 vs L5 factorial ablation, cache/thermal confounding control, Flywheel G3 operator-error bias |
| `time-series-analysis` | `axis-stats-time-series-analysis` | Control · Page-Hinkley/CUSUM drift (`PageHinkleyDetector`, `createDriftDetector`), EWMA, AIMD stability |
| `survival-analysis` | `axis-stats-survival-analysis` | Deadlines · right-censored timeout quantiles (240 s fuse), `adaptive-zone-deadline.util.ts`, straggler cutoffs |

## Companion Specialized Banking & OCR Skills in AXN

- Operational CV/ML & model assets: `banking-ocr-cv-ml-pro`, `banking-ocr-rust-pro`, `banking-ocr-onnx-pro`, `banking-ocr-paddle-pro`
- Warped table seam carving & DP: `banking-ocr-table-grid-viterbi-pro`
- Multi-engine voting & lattice: `banking-ocr-eval-council-pro`
- Adversarial evidence review & eval orchestration: `academic-review-debate`, `model-evaluation-suite`

## Non-Negotiable Governance

1. Tag every mathematical/statistical claim `[proved]`, `[verified]`, `[literature]`, or `[hypothesis]`.
2. Prefer Rust/WASM (`libs/native-vision`, `libs/native-lm`, `libs/native-brain`) over TypeScript for compute kernels, gated by cross-runtime parity checks.
3. Never promote a read-changing change without a paired gate showing `gained > 0` and `lost = 0`, shipped default-off until owner approval.
4. Enforce Egyptian Law 151/2020 (PDPL): OSS-only local-first runtime, zero raw image storage, zero PII in telemetry/logs, and never apply Luhn Mod-10 to Egyptian 14-digit NIDs.
