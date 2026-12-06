---
name: banking-collateral-valuation-ltv-pro
description: Collateral appraisal audit, forced-sale haircut, Loan-to-Value (LTV), and Egyptian Movable Collateral Registry (Law 115/2015) specialist. Use for FMV/FSV calculations and security coverage.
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
  - collateral
  - ltv
  - law-115-2015
  - appraisal
---

# Banking Collateral Valuation LTV Pro

Collateral appraisal audit, forced-sale haircut, Loan-to-Value (LTV), and Egyptian Movable Collateral Registry (Law 115/2015) specialist. Use for FMV/FSV calculations and security coverage.

## Core Execution Protocol

1. Apply institutional haircuts to Fair Market Value (FMV) to derive Forced Sale Value (FSV) across cash/CDs (`95%-100%`), residential/commercial real estate (`60%-75%`), industrial machinery (`40%-50%`), and inventory (`25%-40%`).
2. Verify CBE-accredited appraiser independence, appraisal freshness (`<= 12 months`), and negative title certificates (`شهادة تصرفات عقارية`).
3. Map movable asset pledges (`معدات، مخزون، حسابات مدينة`) to Law 115/2015 electronic registry filings.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
