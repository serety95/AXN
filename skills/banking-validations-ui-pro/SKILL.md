---
name: banking-validations-ui-pro
description: Banking Validation UI, Gate 1 Knock-Out Banner, Confidence Heatmap, and Click-to-Heal Interactive Verification Specialist. Use for 4x glyph review popovers, minChildScore badges, and 1-Click Rollback.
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
  - validation-ui
  - click-to-heal
  - confidence-heatmap
  - hitl
---

# Banking Validations UI Pro

Banking Validation UI, Gate 1 Knock-Out Banner, Confidence Heatmap, and Click-to-Heal Interactive Verification Specialist. Use for 4x glyph review popovers, minChildScore badges, and 1-Click Rollback.

## Core Execution Protocol

1. Render Sticky Gate 1 Knock-Out banners with clickable blocker chips that scroll and focus the exact field and canvas bounding box.
2. Display Emerald (`>=95%`), Amber (`80-94%` showing `minChildScore`), and Crimson (`<80%` or breach) states with legal-form-aware `Missing Mandatory` filters.
3. Implement `<2s` Click-to-Heal popovers showing a `4x` canonical L2 crop, Top-3 Council/Lattice candidates, live re-validation, and `1-Click Rollback`.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
