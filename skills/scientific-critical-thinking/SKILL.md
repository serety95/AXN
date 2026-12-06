---
name: scientific-critical-thinking
description: Appraise empirical claims about AXIS OCR, ML, computer vision, and systems measurements. Use to evaluate the design, bias, uncertainty, and applicability of benchmark results or cited research.
---

# Scientific critical thinking

## Appraise one claim at a time · shipped

1. **Define the claim.** State the target setting, baseline, intervention, outcome, and practical effect that would matter. Name the sampling unit and distinguish description, prediction, and causation. State what observation would overturn the claim.
2. **Trace the evidence.** Cite the exact result and record the fixture set, run or source, sample size, denominators, exclusions, and protocol. Mark AXIS measurements `[verified]` and identify which were collected for this review and which come from earlier records. Mark outside evidence `[literature]` and explain what differs from the target setting. Use `[proved]` for a logical result under stated assumptions and `[hypothesis]` for untested explanations. Keep unreported procedures unknown.
3. **Check comparability.** Pair baseline and candidate on the same fixtures with the same ground truth and scoring. For latency or memory, check device, runtime, warmup, and cache state. Check selection, dropped failures, overlapping train and evaluation fixtures, clustered cells within a document, and post-hoc thresholds or subgroup choices. Name the strongest alternative explanation and how it could affect the result.
4. **Report the effect and its limits.** Give the difference in original units and paired outcome counts where applicable. Use an uncertainty method suited to the independent unit and sample size. If the data cannot support an interval, report the observed counts and why precision remains unknown. For OCR accuracy, check whether any previously correct read regressed. Use the existing AXIS evidence and statistics rules. [Academic review and debate](../academic-review-debate/SKILL.md)
5. **Give a bounded verdict.** State whether the claim is supported for the measured setting, inconclusive, or contradicted. Name the decisive local check and which outcome would change the verdict. Use approved local fixtures and recorded evidence. Write, suggest, or run tests only when the owner explicitly asks.

Adapted from K-Dense's appraisal workflow and guidance on dependence, denominators, and statistical interpretation. [Upstream skill](https://github.com/K-Dense-AI/scientific-agent-skills/blob/ec59a29a03d5c40f73ab40878df04860bc00e876/skills/scientific-critical-thinking/SKILL.md) · [Upstream statistical reference](https://github.com/K-Dense-AI/scientific-agent-skills/blob/ec59a29a03d5c40f73ab40878df04860bc00e876/skills/scientific-critical-thinking/references/statistical_pitfalls.md)

---

<!-- axis-doc-footer
last-updated: 2026-11-22
scope: .github/skills/scientific-critical-thinking/SKILL.md
status: canonical
lifecycle: shipped
verified-against: K-Dense-AI/scientific-agent-skills@ec59a29; .github/skills/academic-review-debate/SKILL.md
see-also: .github/skills/academic-review-debate/SKILL.md
-->

*Last updated: 2026-11-22 · Scope: .github/skills/scientific-critical-thinking/SKILL.md · Lifecycle: shipped*
