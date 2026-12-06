---
name: banking-iscore-pro
description: Egyptian Credit Bureau (I-Score) and CCR credit report parser, DPD delinquency analyst, and bureau JSON generator. Use for credit score evaluation, DPD buckets, inquiry spikes, or thin-file/no-hit borrowers.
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
  - iscore
  - credit-bureau
  - dpd
  - ccr
  - egypt
---

# Banking ISCORE Pro

Egyptian Credit Bureau (I-Score) and CCR credit report parser, DPD delinquency analyst, and bureau JSON generator. Use for credit score evaluation, DPD buckets, inquiry spikes, or thin-file/no-hit borrowers.

## Core Execution Protocol

1. Verify report issue freshness, borrower 14-digit NID or commercial registration ID, and active inquiry consent.
2. Parse credit score, sanctioned limits, current utilization, monthly installments, and Days Past Due (`DPD`: `0-30`, `31-89`, `90+`) aging buckets.
3. Flag write-offs, legal actions, bounced checks, and 3-6 month inquiry spikes; mark `No-Hit` / thin-file profiles for compensating cash-flow/collateral controls.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
