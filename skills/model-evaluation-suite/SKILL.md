---
name: model-evaluation-suite
description: "Evaluate OCR/ML quality: field confidence, validation checks, doc-level scores. USE WHEN tuning accuracy metrics or Brain confidence logic. Adapted from claude-code-plugins-plus ai-ml."
---

> ✅ Verified by lily against `dev` @ e917b70a on 2026-11-04.

# Model Evaluation (AXIS OCR)

## Scope · shipped

Measure OCR **quality and contract integrity** — not generic sklearn benchmarks alone.

## Start here · shipped

| Concern | Path |
| --- | --- |
| Per-field / doc confidence | `ConfidenceScoreService`, `IFieldConfidence<T>` |
| Validation checks | `OcrValidationService`, L7 validation sub-layers |
| Unified output | `IUnifiedOcrOutput`, `validationChecks`, `fraudScore` |
| Statement arithmetic | running-balance validation (±0.01, confidence ≥ 50) |

## Metrics to track · shipped

- Field `verificationStatus`: verified / unverified / failed
- Doc-level `confidence` vs EGE thresholds
- Parser aggregate confidence before opportunistic fallback
- Validation pass rate per schema (NID, IBAN, Luhn, MRZ, TRN mod-11)

## Safe evaluation · shipped

- Use **sanitized JSON** exports only (`OcrExportService`).
- Scripts like `scripts/ml/eval/verify-arabic-accuracy.cjs` must not log full OCR text of sensitive fields.

## Upstream · shipped

[model-evaluation-suite](https://github.com/jeremylongshore/claude-code-plugins-plus-skills/tree/main/plugins/ai-ml/model-evaluation-suite)

---

<!-- axis-doc-footer
last-updated: 2026-11-04
scope: .github/skills/model-evaluation-suite/SKILL.md
status: canonical
lifecycle: shipped
-->

*Last updated: 2026-11-04 · Scope: .github/skills/model-evaluation-suite/SKILL.md · Lifecycle: shipped*

