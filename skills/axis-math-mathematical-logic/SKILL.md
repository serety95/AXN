---
name: axis-math-mathematical-logic
description: "Formal logic, conservation invariants, and guardrail verification for AXIS Agentic OCR: mayModify predicates, monotonic provenance rank, immutable gate registries, and PDPL Law 151/2020 non-egress invariants."
license: MIT
---

# AXIS Mathematical Logic & Formal Guardrail Invariants

Evolved from `mathematics-skills/mathematical-logic` for AXIS OCR (L7 Brain guardrails, `mayModify` conservation, immutable gate registry, and self-evolving agent safety).

## When to Activate

- Specifying or auditing agentic tool contracts (`IToolDescriptor`, read-only vs. mutating allowlists), `mayModify` conservation predicates, or self-development auto-keep/rollback predicates.
- Verifying that validation, LLM review, or flywheel artifacts cannot violate AXIS's non-negotiable invariants.

## Core AXIS Rules

1. **Conservation of raw optical reads (`mayModify`):** Express every mutation contract as an explicit precondition/postcondition pair. Validators and reconciliation agents satisfy $\forall f,\; \text{rawRead}'(f) = \text{rawRead}(f)$: they may attach labels (`verified`, `manual_verification_required`, `unparseable`) and evidence references, never mutate the optical read.
2. **Monotonic write-rank invariant:** Enforce single write-site authority with strict monotonicity: a lower-trust or generated candidate (`llm_arbitrated` or unverified heuristic) can never overwrite a validator-verified optical read.
3. **Immutable gate registry (anti-misevolution axiom):** Let $\mathcal{G}$ be the canonical gate set (`verify:fast`, `typecheck`, production build, `check:native-drift`, `docs:logic:verify`, `docs:links`, `check:model-manifest`, `eval:cr-cell-accuracy`, `eval:numeric-intelligence`). No autonomous or self-developing agent may edit $\mathcal{G}$ or weaken its own approval predicate (`gained > 0 ∧ lost = 0`).
4. **PDPL (Law 151/2020) non-egress predicate:** Formalize off-device lane eligibility as $\text{allowEgress}(\text{lane}) \iff \text{flag}(\text{lane}) \land \text{explicitConsent}(\text{lane}) \land \neg\text{rawPiiLeak}$, defaulting to `false` (browser-sovereign local-first).
5. **Proof & refutation discipline:** Pair every design claim with a concrete refutation probe (following `academic-review-debate`) and tag it `[proved]`, `[verified]`, `[literature]`, or `[hypothesis]`.
