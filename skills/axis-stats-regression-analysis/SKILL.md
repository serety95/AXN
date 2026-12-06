---
name: axis-stats-regression-analysis
description: "Calibration regression for AXIS OCR: online logistic and Platt scaling (PlattCalibrator), O(n log n) isotonic PAV regression (fitIsotonicCalibration), ECE and Brier scoring (CALIBRATION_MIN_SAMPLES 60, CALIBRATION_MAX_ECE 0.12)."
license: MIT
---

# AXIS Regression & Confidence Calibration (Platt & Isotonic PAV)

Evolved from `statistics-probability-skills/regression-analysis` for AXIS OCR (`libs/adaptive-intelligence/src/core/calibration.ts`, `online-logistic.ts`, `libs/confidence-estimator/src/calibration.util.ts`).

## When to Activate

- Calibrating raw OCR engine confidences into reliable error probabilities via `PlattCalibrator`, `online-logistic.ts`, or `fitIsotonicCalibration`.
- Auditing `ReliabilityMeter`, `calibrationReport`, Expected Calibration Error (ECE), or Brier scores across field strata.

## Core AXIS Rules

1. **Choose Platt vs. Isotonic PAV by sample size & shape:**
   - Use **Platt / logistic regression (`PlattCalibrator`, `online-logistic.ts`)** ($p = \sigma(a \cdot s + b)$) when calibration sample size is modest ($n \approx 60\text{–}200$) and the reliability curve is roughly sigmoidal.
   - Use **$O(n \log n)$ Isotonic PAV (`fitIsotonicCalibration`)** when $n$ is larger and raw OCR scores are clipped/multimodal (common with Tesseract word confidences clustering near 0 and 95).
2. **Enforce AXIS calibration trustworthiness gates (`calibration.ts`):** Never mark a calibrator trustworthy below `CALIBRATION_MIN_SAMPLES = 60` or above `CALIBRATION_MAX_ECE = 0.12` `[verified]`. Always report both **ECE**, **Brier score** $\frac{1}{n}\sum_i (p_i - y_i)^2$, and per-bin counts $n_b$.
3. **Anti-confidence-laundering:** Never overwrite calibrated scores with synthetic constants (such as `Math.max(prev.confidence, 90)` after an operator edit). Separate operator judgments from validator-confirmed ground truth until G3 measures operator error.
4. **Verification gates:** Run `npm run eval:confidence` and `npm run check:confidence-ladder`.
