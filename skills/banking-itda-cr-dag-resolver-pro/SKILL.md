---
name: banking-itda-cr-dag-resolver-pro
description: Egyptian ITDA Commercial Register 14-table parser, Tabea continuation stitcher, and chronological Latest-Wins DAG state-machine engineer. Use to separate active board/capital from historical amendments.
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
  - itda
  - commercial-register
  - dag
  - latest-wins
---

# Banking ITDA CR DAG Resolver Pro

Egyptian ITDA Commercial Register 14-table parser, Tabea continuation stitcher, and chronological Latest-Wins DAG state-machine engineer. Use to separate active board/capital from historical amendments.

## Core Execution Protocol

1. Parse all 14 standard ITDA Commercial Register tables plus multi-page `تابع رقم X` continuations without losing mid-cell text.
2. Replay numbered margin/inline annotations (`[Seq_No] Filing_No YYYY/MM/DD`) in chronological order (`Latest-Wins`) so exited (`خروج`), resigned (`استقالة`), or deceased (`متوفى`) officers are cleanly moved to `historical_audit_trail`.
3. Detect unlinked-TRN 1-copy footers, Table 10 prior deletions (`محو`), and Tables 11-13 judicial/mortgage annotations.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
