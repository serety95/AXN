# Delegation Rules — Hybrid Orchestration & Routing Model

This folder is AXN's canonical delegation ruleset governing how the master orchestrator (`axn-orchestrator`) and domain leads (`axis-cv-math-master`, `banking-orchestrator-agent`, `architect`, `security-reviewer`) decompose work, pick models/tiers, spawn subagents, enforce boundaries, and verify outputs across **Global**, **Local**, and **Project** scopes.

## Rule Files

| File | Scope | Governs |
| --- | --- | --- |
| [01-hybrid-routing-model.md](./01-hybrid-routing-model.md) | Routing | 3-stage hybrid model: deterministic policy SSOT (`scripts/orchestrator.py`) + learned expected-cost ROI (`scripts/learn-router.py`) + local/cloud execution selection. |
| [02-tier-and-effort-escalation.md](./02-tier-and-effort-escalation.md) | Cost & Recovery | 4-tier ladder (`T0_local -> T1_scout -> T2_builder -> T3_architect`), effort-before-tier stepping, 2-strike escalation gate, and 429/quota circuit breaking. |
| [03-subagent-handoff-contract.md](./03-subagent-handoff-contract.md) | Delegation | Mandatory handoff packet schema, disjoint write ownership, parallel fan-out caps, depth limits, and completion collection contract. |
| [04-scope-precedence-and-guardrails.md](./04-scope-precedence-and-guardrails.md) | Governance | `Global -> Local -> Project -> Project-Local` precedence, monotonic `immutable_guardrails`, PDPL/PII local-first boundaries, and anti-misevolution rules. |
| [05-verification-and-review-delegation.md](./05-verification-and-review-delegation.md) | Quality & Learning | Independent author/verifier separation, evidence tagging, paired zero-regression gates, and `AXN_TELEMETRY` feedback attribution. |

## Quick Enforcement Check

- Single Source of Truth config: `config/orchestrator.json` (global), `~/.axn/local.orchestrator.json` (local), `<repo>/.axn/orchestrator.json` (project).
- Validate rules and routing integrity: `python3 scripts/orchestrator.py check [--project <repo>]`.
- Route any task deterministically: `python3 scripts/orchestrator.py route --task "<task>" [--project <repo>] --json`.
