---
name: banking-qa-redteam-auditor-pro
description: Adversarial second-line QA challenger and policy exception auditor for banking underwriting, legal compliance, and AI outputs. Use to stress-test DSCR, catch Luhn Mod-10 NID bugs, or audit STP decisions.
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
  - qa-audit
  - redteam
  - credit-risk
  - compliance
---

# Banking QA Redteam Auditor Pro

Adversarial second-line QA challenger and policy exception auditor for banking underwriting, legal compliance, and AI outputs. Use to stress-test DSCR, catch Luhn Mod-10 NID bugs, or audit STP decisions.

## Core Execution Protocol

1. Challenge optimistic RM or automated STP assumptions against CBE concentration limits, statutory company expiry, Tafqeet mismatches, and DSCR stress (`+200 bps` rate shock / `-15%` revenue shock).
2. Flag unsubstantiated figures, Luhn Mod-10 false rejections on 14-digit Egyptian NIDs, and authority gaps between bank signing and borrowing/mortgaging.
3. Emit a pass/fail QA sign-off gate before Credit Committee or Core Banking booking.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
