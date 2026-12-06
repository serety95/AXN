---
name: grilling
description: Relentlessly interview the user about a plan, decision, or architecture in frontier rounds with tri-axis impact lines. Use when stress-testing designs or planning OCR features.
---


# Grilling (AXIS OCR)

## Scope · shipped

Interview the user relentlessly until reaching an unambiguous, code-backed shared understanding. Map the problem as a **design tree** where each settled decision branches into subsequent technical choices.

## Frontier rounds and design tree · shipped

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask *now* without guessing at answers you haven't heard yet.

Ask the whole frontier in one round: number each question and provide your recommended answer. Then wait for the user's response before proceeding to the next round.

## Question and answer format · shipped

Every recommended answer MUST include the AXIS **Tri-Axis Impact lines** (Accuracy, Speed, Performance, 2nd-order impacts). Each line is a measured number with its source, or "unmeasured" with the harness that will measure it. Never invent a number:

```markdown
❓ **Q1** — **<Question Title>**: <Question body detailing the architectural choice>

➡️ **Recommended Answer**: <Specific technical recommendation>
- **Accuracy impact**: [Measured delta or unmeasured with target evaluation harness]
- **Speed impact**: [Wall-clock latency impact on capture/recognition pipeline]
- **Performance & memory impact**: [Heap, worker thread allocation, bundle size]
- **Second-order impact**: [Export contract, Shadow/PDPL scope, fallback parity]

---

❓ **Q2** — **<Question Title>**: <Question body detailing subsequent branch decision>

➡️ **Recommended Answer**: <Specific technical recommendation with impact lines>
```

Word each question so answering "yes" or accepting confirms the recommended path.

## Fact-finding canonical order · shipped

Finding facts is the agent's job, never the user's. Before formulating a question, dispatch sub-queries against the canonical sources in order:
1. `docs/product/backlog.md` (planned task id + status)
2. `docs/STATUS.md` (defects, historical measurements, `TB-`, `CR-`)
3. `docs/logic/README.md` and `docs/logic/` (pipeline logic justification)
4. `docs/architecture/decisions/` (ADRs 001–007)
5. Source code grep across `apps/` and `libs/`

Never ask the user for information already documented in the repository.

Stop grilling for the owner only on the decisions the owner holds: an export-contract change, consent for an off-device lane or stored data, new ground truth, or a host the sandbox cannot reach. Settle everything else from the code and recommend.

## Non-negotiables guardrail · shipped

Never grill the user on established repository invariants:
- Sacred L1–L7 pipeline order.
- Prohibitions against storing raw images or plaintext PAN/NID.
- OSS-only runtime (no external runtime API calls).
- Zoneless Angular 21.2, TypeScript strict mode, and pure reactive signals.
- Rebase-only git history and sole author identity.
- Polyglot routing gate (Rust/C++/Python/TS matrix).

---

<!-- axis-doc-footer
last-updated: 2026-11-22
scope: .github/skills/grilling/SKILL.md
status: canonical
lifecycle: shipped
see-also: docs/meta/CLAUDE.md, docs/governance/agent-working-method.md
-->

*Last updated: 2026-11-22 · Scope: .github/skills/grilling/SKILL.md · Lifecycle: shipped*
