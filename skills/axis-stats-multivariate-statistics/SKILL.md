---
name: axis-stats-multivariate-statistics
description: "Multivariate feature modeling for AXIS OCR: contextual bandit feature vectors in LinUcbBandit, color-subspace clustering for stamp and guilloche dropout, and multi-signal fraud/tamper anomaly scoring."
license: MIT
---

# AXIS Multivariate Statistics (Routing Features & Clustering)

Evolved from `statistics-probability-skills/multivariate-statistics` for AXIS OCR (`libs/adaptive-intelligence/src/core/linucb.bandit.ts`, `libs/lens-cv`, `libs/native-vision`).

## When to Activate

- Designing context feature vectors for `LinUcbBandit` (`recommendEngineOrder`, `planCognitiveSpend`).
- Separating colored rubber stamps, wet ink signatures, or guilloché tint layers from black document ink via RGB/Lab color-channel clustering (e.g., K-Means $k = 3$ or PCA projection).
- Combining multiple L2/L7 signals into fraud or document-anomaly vectors.

## Core AXIS Rules

1. **Low-dimensional, non-PII routing features:** Restrict `LinUcbBandit` context vectors $x \in \mathbb{R}^d$ to bounded, scale-normalized, non-PII signals (Laplacian blur, contrast ratio, aspect ratio, Arabic/Latin script density, highlight clip ratio). Standardize scales so no single feature dominates $x^\top A_a^{-1} x$.
2. **Deterministic color-space clustering for stamp dropout:** When clustering pixel colors ($k$-means in perceptual Lab or decorrelated chroma space) to drop blue/red bank stamps over black ink, seed centroids deterministically (never random unseeded init — see `seeded-rng.ts`) and verify on grayscale scans that black ink is never classified as stamp.
3. **Collinearity hygiene:** Avoid feeding redundant collinear metrics (e.g., both raw variance and standard deviation of the same histogram) into linear/multivariate models; check condition numbers before inverting sample covariance matrices.
4. **Offline promotion only:** Keep multivariate routing updates in shadow mode until proven on paired eval (`eval:cr-cell-accuracy`, `eval:confidence`).
