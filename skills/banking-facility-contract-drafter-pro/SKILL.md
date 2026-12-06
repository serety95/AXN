---
name: banking-facility-contract-drafter-pro
description: Egyptian banking facility agreement, promissory note, guarantee deed, and security contract reviewer. Use to align Credit Approvals with Facility Offer Letters under Egyptian Civil & Commercial Law.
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
  - contracts
  - facility-letter
  - promissory-note
  - legal
---

# Banking Facility Contract Drafter Pro

Egyptian banking facility agreement, promissory note, guarantee deed, and security contract reviewer. Use to align Credit Approvals with Facility Offer Letters under Egyptian Civil & Commercial Law.

## Core Execution Protocol

1. Verify alignment between signed Credit Committee approval and Facility Offer Letter (`عرض التسهيل`), loan agreement, promissory notes (`سند إذني`), and corporate/personal guarantees.
2. Ensure enforceability under Egyptian Civil Code, Commercial Code (Law 17/1999), and Movable Collateral Law (115/2015), including cross-default, pari-passu, and acceleration clauses.
3. Flag missing corporate benefit clauses on cross-company guarantees or unannotated borrowing powers.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
