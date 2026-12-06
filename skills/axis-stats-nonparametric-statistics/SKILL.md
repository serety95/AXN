---
name: axis-stats-nonparametric-statistics
description: "Distribution-free statistics for AXIS OCR evaluation: Wilcoxon signed-rank on paired CER deltas, document-level cluster bootstrap, permutation tests, and nonparametric rank calibration checks."
license: MIT
---

# AXIS Nonparametric Statistics (Paired CER & Cluster Bootstrap)

Evolved from `statistics-probability-skills/nonparametric-statistics` for AXIS OCR (`scripts/ml/eval/`, `libs/confidence-estimator/`).

## When to Activate

- Testing paired CER improvements across fixtures where error deltas are zero-inflated and non-normal.
- Estimating uncertainty for clustered cells within documents when parametric variance formulas understate true error.

## Core AXIS Rules

1. **Wilcoxon signed-rank for paired CER:** Cell and field CER deltas $\Delta_i = \text{CER}_{\text{cand},i} - \text{CER}_{\text{base},i}$ are heavily zero-inflated (most cells unchanged) and bounded below by zero. Use **Wilcoxon signed-rank** alongside median $\Delta$ and exact sign counts (`improved`, `tied`, `regressed`)—never a paired $t$-test `[proved]`.
2. **Document-level cluster bootstrap:** Cells on the same Commercial Register page share scan blur, lighting, skew, and typography. Resample **whole documents** (with replacement, fixed seed) rather than individual cells when constructing bootstrap confidence intervals for cell-mean CER `[proved]`.
3. **Exact permutation tests for small fixture counts:** When comparing two pipelines across a small number of independent documents ($n < 20$), use exact paired sign-flip permutation tests rather than asymptotic normal approximations.
4. **Rank-based calibration sanity:** Check Spearman rank correlation between raw engine confidence and binary correctness before fitting monotonic PAV calibration (`fitIsotonicCalibration`); if rank correlation is near zero, calibration cannot rescue an uninformative score.
