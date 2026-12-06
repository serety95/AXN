---
name: banking-credit-committee-memo-pro
description: Draft institutional Credit Committee (CC) Memoranda and Executive Decision Packs for CBE-regulated commercial banks and FRA NBFIs. Use when preparing credit approvals, deal theses, risk-mitigant matrices, or pricing/RAROC summaries.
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
  - credit-committee
  - underwriting
  - raroc
  - banking
---

# Banking Credit Committee Memo Pro

Draft institutional Credit Committee (CC) Memoranda and Executive Decision Packs for CBE-regulated commercial banks and FRA NBFIs. Use when preparing credit approvals, deal theses, risk-mitigant matrices, or pricing/RAROC summaries.

## Core Execution Protocol

1. Structure executive CC packs: Deal Thesis, Borrower & UBO Profile, 3-Year Financial & DSCR Summary, I-Score & Banking Behavior, Facility & Pricing/RAROC Table, Collateral & Covenants, Risk-Mitigant Matrix, and Conditions Precedent.
2. Pair every identified credit, legal, or industry risk with an enforceable structural mitigant rather than cosmetic commentary.
3. Separate binding approval conditions (`CPs`) from post-disbursement covenants (`CS`).

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
