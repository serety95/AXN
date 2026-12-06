---
name: axis-stats-descriptive-statistics
description: "Descriptive statistics and robust summaries for AXIS OCR benchmarking: grapheme CER and EMR reporting (evaluateRoiBatch), skewed wall-clock latency quantiles (median, IQR, p95), and reliability-bin diagnostics."
license: MIT
---

# AXIS Descriptive Statistics (CER/EMR & Skewed Runtime Metrics)

Evolved from `statistics-probability-skills/descriptive-statistics` for AXIS OCR (`libs/confidence-estimator/src/roi-metrics-evaluator.util.ts`, `libs/resource-profile/src/resource-benchmark.util.ts`, `scripts/ml/eval/`).

## When to Activate

- Summarizing accuracy benchmarks (`evaluateRoiBatch`, `ROI_MAX_CER = 0.05`, `ROI_TARGET_NID_EMR = 0.994`), latency runs (`/scan` wall time), or browser memory/PSS measurements.
- Auditing luminance histograms, confidence score distributions, or outlier document fixtures.

## Core AXIS Rules

1. **Always report counts alongside rates:** Pair every CER and EMR percentage with exact numerator/denominator counts (`exact / N`, `recognized / N`) and the sampling unit (cells, fields, or documents). Example: CR baseline `13/67` exact, `31/67` recognized at CER $\le 0.25$ `[verified]`.
2. **Unicode grapheme clusters for CER:** Compute CER exclusively with `canonicalizeForEval` + `graphemeEditDistance` (`roi-metrics-evaluator.util.ts`), never raw UTF-16 `.length`, because Arabic combining diacritics and presentation forms distort code-unit lengths.
3. **Robust quantiles for latency & memory (`median` in `resource-benchmark.util.ts`):** OCR wall times and WASM/ONNX memory spikes are heavily right-skewed due to GC pauses, JIT warmup, and cold shader compilation. Report **median**, **IQR (Q1–Q3)**, **p95**, sample size $n$, and core count—never an unqualified mean.
4. **Outlier inspection over silent trimming:** Never silently discard slow or high-CER outlier fixtures; inspect whether they represent a real failure mode (stamp overlay, rotated scan, low-DPI camera frame) and log them explicitly.
