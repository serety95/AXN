---
name: taste-skill
description: Design, polish, or review user-facing AXIS OCR web screens (ocr-gateway and mobile layouts) against Obsidian / Surgical Steel / Electric Blue brand. Use whenever the user asks to design, restyle, review, or visually QA a gateway route, OCR results workspace, HitL review screen, banking extraction or validation UI, empty/loading/error states, Arabic or BiDi layout, or operator accessibility. Prefer this skill for AXIS operator UI visual acceptance. Use it with banking-extraction-ui-pro for banking OCR review, and use ui-ux-pro-max for general design-system search and Angular implementation guidance.
---

# Taste skill for AXIS OCR

## Set the direction · shipped

1. Read the brief and any supplied reference. Identify the route, who uses it, their next action, the information they need to act, and the relevant states. Inspect the existing screen and nearby patterns before proposing a change. Use references to understand hierarchy and interaction. Keep the final design grounded in the AXIS workflow.
2. Reuse the existing Angular components, spacing, typography, and palette (Obsidian `#0f172a`, Surgical Steel `#94a3b8`, Electric Blue `#38bdf8`). Prefer CSS variables over ad-hoc hex. Give the primary action clear position and weight. Align related controls and results; let content determine layout. Keep labels and status messages task-specific — no pipeline jargon (WASM, ONNX, K-Means) in the primary banker view. Follow [Angular and TypeScript standards](../../../.cursor/rules/angular-typescript-standards.mdc) and [AXIS brand identity](../../../.cursor/rules/axis-brand-identity.mdc).
3. For a banking OCR review workspace, use `banking-extraction-ui-pro` for layout, BiDi rendering, validation feedback, and operator review. Use this skill for visual acceptance.
4. For a settled design, use the [Cavecrew workflow](../cavecrew/SKILL.md) to give an economical worker the owned paths, route, states, and observable criteria. Give a separate economical reviewer the same criteria and a read-only scope. If two plausible designs create a material tradeoff in task completion, accessibility, or render cost that available evidence cannot resolve, give a frontier reviewer a read-only brief with both designs and a decisive probe. Record the evidence and rationale under the [academic review protocol](../academic-review-debate/SKILL.md).

## Inspect the result · shipped

- Open the actual route in a local browser using synthetic fixtures. Check the normal task flow and applicable empty, loading, and error states at narrow/mobile and wide/desktop sizes. Look for clipping, overlap, unwanted horizontal scrolling, and reachable primary actions. Check realistic long text and Arabic or mixed-direction content when the screen presents it.
- Where interaction changes, verify keyboard reachability, focus order and visibility, accessible control names and state, and feedback that works without color alone. When motion is present, check that the screen remains usable with reduced motion. Keep document fixtures and review artifacts local.
- Record the route, viewport sizes, states and interactions actually observed, plus any unmet criteria or blocked checks. Cite the relevant code or browser evidence for findings and label unverified claims as hypotheses. Follow repository gates and run or add tests only on the owner's explicit request.

The local workflow draws on the brief, visual hierarchy, and browser inspection guidance in Leonxlnx's [`design-taste-frontend`](https://github.com/Leonxlnx/taste-skill/blob/f6b76575f949707b4e3c37cd86cb44b0b98643e8/skills/taste-skill/SKILL.md). The pinned source is a reference. Use the repository's assets, tooling, and review workflow.

---

<!-- axis-doc-footer
last-updated: 2026-12-01
scope: .github/skills/taste-skill/SKILL.md
status: canonical
lifecycle: shipped
verified-against: Leonxlnx/taste-skill@f6b76575; .cursor/rules/angular-typescript-standards.mdc; axis-brand-identity.mdc
see-also: .github/skills/banking-extraction-ui-pro/SKILL.md, .github/skills/cavecrew/SKILL.md
-->

*Last updated: 2026-12-01 · Scope: .github/skills/taste-skill/SKILL.md · Lifecycle: shipped*
