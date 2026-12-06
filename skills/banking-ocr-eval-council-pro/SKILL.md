---
name: banking-ocr-eval-council-pro
description: OCR accuracy benchmarking (CER, EMR, ECE), O(n log n) isotonic PAV calibration, multi-engine voting councils, and C_lattice specialist. Use for confidence calibration and Arabic-Indic digit recovery.
version: "5.0.0"
compatibility:
  - claude-code
  - cursor
  - codex-cli
  - github-copilot
  - gemini-cli
  - windsurf
  - cline
  - roo-code
tags:
  - ocr-eval
  - cer-emr
  - isotonic-pav
  - voting-council
---

# Banking OCR Eval Council Pro

OCR accuracy benchmarking (CER, EMR, ECE), O(n log n) isotonic PAV calibration, multi-engine voting councils, and C_lattice specialist. Use for confidence calibration and Arabic-Indic digit recovery.

## Core Execution Protocol

1. Benchmark `CER <= 0.05`, numeric `EMR >= 99.4%`, and `ECE` using `O(n log n)` stack-based Pool Adjacent Violators (`PAV`) isotonic calibration.
2. Combine multi-engine voting councils with deterministic validators and test bounded `C_lattice` candidates (`<= 32` permutations) on validation failure.
3. Mark lattice/rule-derived values as `derived` rather than raw `engine` optical reads.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
