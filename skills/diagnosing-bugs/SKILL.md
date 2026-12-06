---
name: diagnosing-bugs
description: 6-phase scientific debugging loop for hard bugs and performance regressions. Use when diagnosing OCR, CV, pipeline, or contract failures without speculative knob tuning.
---


# Diagnosing Bugs (AXIS OCR)

## Scope · shipped

A disciplined, non-destructive debugging loop for defects, extraction anomalies, and performance regressions across the 7-layer pipeline (L1 Acquisition through L7 Brain).

Skip phases only when explicitly justified. Do not guess; follow the evidence.

## Owner rule: prefer the algorithm over the knob · shipped

Before modifying any threshold, weight, or confidence constant:
- **Never retune a knob to hide an algorithmic failure.** If a field fails extraction, inspect the root cause: anchor projection, word bounding boxes, glyph topology, BiDi clustering, or bounded edit distance.
- Retuning a threshold shifts the error distribution and degrades paired comparisons. Solve the root cause with algorithmic precision.

## Shadow protocol and redaction · shipped

- **Redact all sensitive data immediately:** write `<REDACTED>` in place of real Egyptian NID (14 digits), credit card PANs, MRZ strings, IBANs, or beneficiary names.
- Never store a raw captured image or decoded PII anywhere, temporary directories included. Reproduce with synthetic fixtures or synthetic tokens only, and keep throwaway scripts in the session scratchpad, outside the repository.

## Phase 1: Build a tight feedback loop · shipped

Do not read code to construct a theory before a tight, red-capable feedback loop exists. Jumping straight to hypotheses without an executable reproduction is a fatal debugging failure.

### Repro hierarchy (fastest to slowest):

Tests follow the repository rule: do not write, suggest or run a test unless the user asked for tests. Without that, use a throwaway script in the session scratchpad or an existing gate.

1. **Throwaway repro script at the seam:** a Node or Python script in the scratchpad that calls the exact failing utility with a synthetic input and asserts the symptom. When the user asked for tests, this may be a failing test instead (e.g. next to `indic-row-mass.util.spec.ts`).
2. **WASM/Native parity probe:** Isolated script checking byte equality between Rust and TypeScript (`*-parity.mjs` or `scripts/ml/eval/`).
3. **Paired comparison fixture:** Running the targeted stage or harness (`scripts/ml/eval/`) against a single affected test fixture.
4. **Throwaway pipeline harness:** Instantiating the specific stage service with injected mock bags to exercise the boundary in isolation.

### Completion criterion for Phase 1:
A single command that is:
- **Red-capable:** asserts the user's exact symptom and fails on the bug.
- **Deterministic:** identical result across runs.
- **Fast:** seconds, not minutes.
- **Agent-runnable:** runs headless and unattended.

## Phase 2: Reproduce and minimise · shipped

1. Run the loop and observe the failure. Verify it matches the reported symptom, not an unrelated adjacent defect.
2. **Minimise the reproduction:** strip irrelevant inputs, crop borders, extra characters, and unrelated configuration one variable at a time until every remaining element is strictly load-bearing.

## Phase 3: Rank falsifiable hypotheses · shipped

Formulate **3 to 5 ranked hypotheses** before testing any of them.
Each hypothesis must be falsifiable and state its prediction:
> *"If `<X>` is the cause, then `<changing Y>` will make the bug disappear or `<changing Z>` will make it worse."*

Rank them against the 7-layer pipeline order:
- L1 Acquisition (frame blur, lighting, stream degradation)
- L2 Lens (homography quad-warp, skew, shadow)
- L3 Sight (classification, anchor box geometry)
- L4 Extraction (crop coordinate offset, OffscreenCanvas buffer slicing)
- L5 Reading (engine decoding, char segmentation, glyph topology)
- L6 Cognition (BiDi clustering, regex parsing, lexical anchor fusion)
- L7 Brain (checksum, Luhn, EGE validation thresholds)

## Phase 4: Instrument with tagged probes · shipped

- Probe one hypothesis at a time.
- Use targeted logs tagged with a unique identifier: `[DEBUG-xxxx]` (e.g., `[DEBUG-l5-dot-count]`).
- Untagged logs survive into production by mistake; tagged logs are easily grepped and stripped in Phase 6.
- **Performance branch:** for throughput regressions, never use logging; rely on `performance.now()`, wall-clock timers, or profiler spans.

## Phase 5: Fix and prove it · shipped

1. Confirm the Phase 1 repro is red on the unfixed code.
2. If the fix adds or ports compute, a worker or a hot-path data structure, state the **Language, Memory & ROI Decision** first (`docs/meta/CLAUDE.md` § Polyglot routing gate).
3. Apply the algorithmic fix. If it changes which reads are emitted, put it behind a default-off flag.
4. Watch the repro turn green, then re-run it on the full fixture.
5. Run the paired comparison: no previously correct cell may turn wrong. State the counts (better, worse, unchanged).
6. **Only when the user asked for tests:** turn the minimised repro into a permanent regression test at the seam and watch it fail before the fix. Otherwise say in the reply that no test was added, and name the gate or script that proves the fix.

## Phase 6: Clean up and document · shipped

Before closing:
- [ ] Phase 1 reproduction loop passes green (and no raw image or PII was stored anywhere).
- [ ] No regression on previously passing test fixtures (paired comparison).
- [ ] All `[DEBUG-xxxx]` logs completely removed.
- [ ] Throwaway scripts in the session scratchpad deleted; nothing written under the repository.
- [ ] Commit message states the confirmed root cause and evidence.

---

<!-- axis-doc-footer
last-updated: 2026-11-22
scope: .github/skills/diagnosing-bugs/SKILL.md
status: canonical
lifecycle: shipped
see-also: docs/meta/CLAUDE.md, docs/governance/agent-working-method.md, docs/architecture/decisions/007-polyglot-native-compute.md
-->

*Last updated: 2026-11-22 · Scope: .github/skills/diagnosing-bugs/SKILL.md · Lifecycle: shipped*
