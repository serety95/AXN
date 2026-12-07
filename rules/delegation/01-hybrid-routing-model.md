# 01 — Hybrid Orchestration & Routing Model

AXN uses a **3-stage hybrid routing model** combining deterministic domain rules with empirical expected-cost learning. Deterministic safety always beats learned cost savings.

## Stage A — Deterministic Policy & Domain Resolution (Hard Floor)

Run `python3 scripts/orchestrator.py route --task "<task>" [--task-type <type>] [--stack <stack>] [--project <repo>] --json`.

1. Resolve the active scope chain: `global -> local -> project -> project-local`.
2. Match only rules belonging to `enabled_suites` (or suite-agnostic rules), scored by keyword hits, canonical `task_type`, `stack`, rule `priority`, and scope rank.
3. Lock the **domain lead agent**, **specialist agents**, **progressive skills** (load only the 1–3 matched skills), and **immutable guardrails**.
4. Establish the **minimum safe tier floor**:
   - High-risk tasks (`security_audit`, `architecture_plan`, `race_condition_debug`, PDPL/PII boundaries, L7 financial checksums, cross-runtime numerical parity): floor = **`T3_architect`** (safety threshold `0.90`).
   - Standard implementation (`feature_impl`, `unit_tests`, `refactor`, `api_endpoint`): default = **`T2_builder`** (safety threshold `0.75`).
   - Read-only discovery (`explore`, `grep`, `repo_map`, `lint_fix`, `boilerplate`): default = **`T1_scout`**.
   - Mechanical transforms (`commit_msg`, `docstring`, `log_summary`, `simple_transform`): default = **`T0_local`** (`$0`).

## Stage B — Learned Expected-Cost ROI Adjustment (Adaptive Layer)

Query `python3 scripts/learn-router.py --recommend --task-type <type> --stack <stack>`:

1. **Minimize expected cost subject to safety:** Pick the lowest-cost tier whose 14-day decayed pass rate meets or exceeds the task's safety floor (`0.90` high-risk / `0.75` standard).
2. **Never downgrade below deterministic risk overrides:** If Stage A matched a `security`, `axis-cv-math` parity/calibration, or `banking-pro-suite` compliance rule pinned to `T3_architect`, Stage B may not downgrade the decision reasoning step below `T3_architect`—instead, keep the **decision** at `T3_architect` and delegate bounded execution/edits to `T2_builder` and read-only lookups to `T1_scout`.
3. **Cold-start fallback:** When `recommended_tier` is `null`, use the Stage A tier from `config/orchestrator.json` and `config/cost-tiers.yaml`.

## Stage C — Split-Phase Hybrid Execution (Frontier Decides, Builder Executes, Scout Reads)

Never run an entire multi-step task at `T3_architect` when only one step needs frontier reasoning:

| Phase | Target Tier | Role | Access |
| --- | --- | --- | --- |
| 1. Discovery / Codebase Search / Symbol Lookup | `T1_scout` | Scout / Explorer | Read-only |
| 2. Unresolved Architecture / Math Proof / Risk Tradeoff | `T3_architect` | Domain Master (`architect`, `axis-cv-math-master`, `security-reviewer`) | Read-only decision |
| 3. Bounded Implementation & Refactors | `T2_builder` | Builder (`axn-orchestrator`, domain builder) | Disjoint write set |
| 4. Independent Diff Review & Verification | `T1_scout` or `T2_builder` (`T3` for security/core) | Reviewer (`code-reviewer`, `adversarial-reviewer`) | Read-only |
| 5. Commit Message / Mechanical Formatting / Log Summary | `T0_local` (fallback `T1_scout`) | Local utility | Bounded |
