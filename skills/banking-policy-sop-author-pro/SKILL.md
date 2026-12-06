---
name: banking-policy-sop-author-pro
description: Banking Credit Policy, Standard Operating Procedure (SOP), and Product Program Manual author aligned with CBE governance. Use when drafting RACI matrices, Maker-Checker controls, SLAs, and exception policies.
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
  - sop
  - credit-policy
  - governance
  - maker-checker
---

# Banking Policy SOP Author Pro

Banking Credit Policy, Standard Operating Procedure (SOP), and Product Program Manual author aligned with CBE governance. Use when drafting RACI matrices, Maker-Checker controls, SLAs, and exception policies.

## Core Execution Protocol

1. Draft audit-ready SOPs with explicit scope, RACI matrix, Maker-Checker controls, SLA timers, escalation thresholds, and exception approval authorities.
2. Embed Gate 1 / Gate 2 deterministic decision rules and PDPL Law 151/2020 data-handling standards directly into operational workflows.
3. Maintain version control, effective dates, and regulatory circular traceability.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
