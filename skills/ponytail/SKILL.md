---
name: ponytail
description: Choose the smallest complete implementation for an AXIS coding task. Use for reuse, dependency choices, refactors and reviews of unnecessary complexity.
---

# Ponytail

## Choose the implementation · shipped

Trace the requested behavior from its entry point to its consumers. Name the observable result, existing contract and failure case. Search the surrounding code and installed dependencies before choosing an implementation.

1. Remove work whose output has no consumer or whose behavior the request makes obsolete.
2. Reuse the project component, helper or service that already meets the contract. Otherwise check whether a platform primitive or installed dependency covers it.
3. Make a direct change in the owning layer. Introduce a new dependency or abstraction when a concrete requirement, such as concurrent access or compatibility with older data, warrants it. Record the case that ruled out the simpler option.

Follow the behavior through every affected caller. Preserve required fallbacks, resource cleanup, pipeline order, and default-off flags for changed reads. For example, two consumers sharing a resource can need explicit ownership even when a single-consumer implementation would be shorter.

## Review and handoff · shipped

In a review, cite the location, the simpler implementation and the behavior it would preserve. Check the proposed simplification against failure, retry and cleanup paths. For an unresolved tradeoff, give the lead the alternatives and the observation that would distinguish them. Once settled, pass the scoped change and its acceptance criteria to an economical worker. Use the repository's verification sequence and run tests only when requested. [Cavecrew delegation](../cavecrew/SKILL.md)

When explicitly requested, use `lite` for a short scope check, `full` for the implementation and review workflow, and `ultra` to examine proposed abstractions and dependencies individually. Each mode covers the requested behavior.

This adaptation draws on the upstream implementation ladder and review guidance. [Ponytail](https://github.com/DietrichGebert/ponytail/blob/affbac13e2820804754a8380454006eb664f193e/skills/ponytail/SKILL.md) · [Ponytail review](https://github.com/DietrichGebert/ponytail/blob/affbac13e2820804754a8380454006eb664f193e/skills/ponytail-review/SKILL.md)

---

<!-- axis-doc-footer
last-updated: 2026-11-22
scope: .github/skills/ponytail/SKILL.md
status: canonical
lifecycle: shipped
verified-against: DietrichGebert/ponytail@affbac13e2820804754a8380454006eb664f193e; .github/skills/cavecrew/SKILL.md
see-also: .github/skills/cavecrew/SKILL.md, .github/skills/academic-review-debate/SKILL.md
-->

*Last updated: 2026-11-22 · Scope: .github/skills/ponytail/SKILL.md · Lifecycle: shipped*
