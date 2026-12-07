# 05 — Independent Verification, Review & Telemetry Attribution

Delegation closes the AXN ROI loop only when verification is independent of authorship and outcomes feed back deterministically into the router.

## Author != Verifier Rule

1. **Independent read-only review:** For any runtime-changing, security-sensitive, or multi-file diff, delegate a **read-only reviewer** (`code-reviewer`, `adversarial-reviewer`, or `security-reviewer`) that did not write the implementation.
2. **Findings-first output:** Reviewers report `file:line`, severity, concrete failure mode, and exact reproduction/refutation probe—zero filler praise.
3. **Adversarial & evidence-tagged claims:** For architectural, algorithmic, ML, or mathematical decisions (such as `axis-cv-math`), require evidence tags (`[proved]`, `[verified]`, `[literature]`, `[hypothesis]`) and steel-man the counter-thesis before signing off.
4. **Zero-regression gates:** Accuracy- or read-changing work must pass paired evaluation (`gained > 0`, `lost = 0`) and ship behind a default-off flag until owner approval.

## Fast-to-Slow Verification Order

Stop at the first failing gate; never hide or skip a red check:

1. **Scoped static check** (`auto-verify-loop`: lint/typecheck/py_compile on modified files).
2. **Repo fast gate** (`project.verify_command`, e.g. `.ai/verify.cmd`, `npm run verify:fast`, or `scripts/validate.sh`).
3. **Parity & domain eval gates** (cross-runtime Rust/WASM parity, paired CER/EMR gates, schema/orchestrator `check`).
4. **Full build / regression suite** when required by project policy or requested by the owner.

## Deterministic Telemetry Attribution

After completing a delegated task, emit structured `AXN_TELEMETRY` capturing `task_type`, `stack`, `initial_tier`, `final_tier`, `retries`, `escalated`, `escalated_effort`, `instincts_used`, and concrete `failure_signatures` so `orchestrator-feedback.sh` updates `scripts/learn-router.py` weights with ground-truth pass/fail outcomes rather than self-reported success.
