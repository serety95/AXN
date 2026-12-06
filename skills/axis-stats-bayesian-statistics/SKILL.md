---
name: axis-stats-bayesian-statistics
description: "Bayesian inference for AXIS OCR (L5–L7 & Flywheel): multi-engine posterior fusion, Minimum Bayes Risk (MBR) decoding, empirical-Bayes prior shrinkage (PRIOR_OBSERVATION_WEIGHT 3), and Thompson sampling."
license: MIT
---

# AXIS Bayesian Statistics (Fusion, MBR & Shrinkage)

Evolved from `statistics-probability-skills/bayesian-statistics` for AXIS OCR (`libs/adaptive-intelligence`, `libs/recognition`, `libs/confidence-estimator`).

## When to Activate

- Fusing hypotheses from multiple OCR engines (Tesseract, ONNX CRNN/SVTR, PaddleOCR-VL) via `dual-engine-zone-fusion.util.ts` or Minimum Bayes Risk (MBR).
- Applying empirical-Bayes prior shrinkage (`PRIOR_OBSERVATION_WEIGHT = 3`, `PRIOR_GAIN_POINTS`) in `cognitive-gain.util.ts` or configuring `ThompsonBandit` (`thompson.bandit.ts`).

## Core AXIS Rules

1. **Calibrated log-odds fusion & MBR:** Align token sequences first (`alignEngineEvidence` in `libs/confidence-estimator/src/alignment.util.ts`), transform each engine score through its calibrated reliability map, then select the **Minimum Bayes Risk (MBR)** candidate:
   $$\hat{y}_{\text{MBR}} = \arg\min_{y \in \mathcal{H}} \sum_{h \in \mathcal{H}} P(h \mid x)\, \ell(y, h)$$
   where $\ell(y, h)$ is `graphemeEditDistance` or domain confusion cost `[proved]`.
2. **Empirical-Bayes prior shrinkage (`cognitive-priors.data.ts`, `cognitive-gain.util.ts`):** Shrink noisy small-sample observed accuracy gains toward `PRIOR_GAIN_POINTS` with weight `PRIOR_OBSERVATION_WEIGHT = 3` so single outlier scans cannot hijack cognitive routing.
3. **Beta-Bernoulli Thompson sampling (`thompson.bandit.ts`):** Keep bandit posterior updates strictly shadow-only during live browser runs; never mutate production routing priors online without passing an offline paired gate.
4. **No double counting correlated engines:** Downweight engines sharing the same binarized crop or preprocessing branch when forming posterior log-odds, because shared image defects violate conditional independence.
