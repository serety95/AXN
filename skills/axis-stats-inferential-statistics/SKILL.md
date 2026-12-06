---
name: axis-stats-inferential-statistics
description: "Inferential statistics and selective risk bounds for AXIS OCR: exact McNemar discordant-pair tests, Clopper-Pearson and Wilson intervals (wilsonInterval), finite-sample RCPS bounds (SelectiveRiskController), FDR/Bonferroni, and power/MDE."
license: MIT
---

# AXIS Inferential Statistics (Paired Tests, Intervals & RCPS)

Evolved from `statistics-probability-skills/inferential-statistics` for AXIS OCR (`libs/confidence-estimator/src/roi-metrics-evaluator.util.ts`, `libs/adaptive-intelligence/src/conformal/selective-risk.ts`, `brain/brain-risk-gate.ts`).

## When to Activate

- Proving whether a candidate OCR change significantly beats baseline on binary correctness (`exact match` / `pass-fail`).
- Computing confidence intervals for EMR/precision targets (such as Egyptian NID $\ge 99.4\%$), setting selective auto-accept risk thresholds (`SelectiveRiskController`), or computing minimum detectable effect (MDE).

## Core AXIS Rules

1. **Exact McNemar on paired binary outcomes:** Compare candidate vs. baseline on identical fixtures using discordant counts $(n_{01}\text{ gained}, n_{10}\text{ lost})$. In AXIS, **$n_{10} > 0$ fails the zero-regression gate regardless of $p$-value** `[verified]`.
2. **Clopper-Pearson & Wilson intervals (`wilsonInterval(successes, n, z = 1.96)`):** Never use normal Wald intervals ($\hat{p} \pm z\sqrt{\hat{p}(1-\hat{p})/n}$) near $p \to 1$; they collapse to zero width at $100\%$ and overshoot $1.0$. Use exact Clopper-Pearson or Wilson bounds `[proved]`.
3. **Conformal selective risk (`SelectiveRiskController`, `riskUpperBound` in `selective-risk.ts`):** Gate auto-accept on finite-sample upper risk bounds at `DEFAULT_TARGET_RISK = 0.05` and `DEFAULT_DELTA = 0.05`, enforcing `RISK_MIN_CALIBRATION = 100`, `RISK_MIN_STRATUM = 150`, and `BRAIN_GATE_MAX_SAMPLES = 2000` `[verified]`. Below floor, hold in `BrainShadowLog` / manual review.
4. **Power & MDE honesty:** State the smallest detectable effect for $N$. At $n = 67$ cells, one flip is $1.49\%$; even $100/100$ NIDs yields a 95% Clopper-Pearson lower bound of $0.964 < 0.994$ `[proved]`. Flag underpowered targets honestly instead of overclaiming.
5. **Multiple comparisons:** Apply Benjamini-Hochberg FDR (exploratory multi-field sweeps) or Holm-Bonferroni (confirmatory gate families) when testing many fields or flags simultaneously.
