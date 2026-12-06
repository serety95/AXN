---
name: banking-islamic-finance-pro
description: Islamic Banking and Sharia-Compliant Structuring Specialist (AAOIFI & CBE/FRA) for Murabaha, Ijara Muntahia Bittamleek, Istisna'a, Salam, and Musharakah. Use to verify Sharia sequence and Charity Fund rules.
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
  - islamic-finance
  - sharia
  - murabaha
  - ijara
  - aaoifi
---

# Banking Islamic Finance Pro

Islamic Banking and Sharia-Compliant Structuring Specialist (AAOIFI & CBE/FRA) for Murabaha, Ijara Muntahia Bittamleek, Istisna'a, Salam, and Musharakah. Use to verify Sharia sequence and Charity Fund rules.

## Core Execution Protocol

1. Match economic activity to valid AAOIFI contracts (`Goods Murabaha`, `Ijara Muntahia Bittamleek`, `Istisna'a`, `Salam`, `Diminishing Musharakah`).
2. Enforce strict chronological execution: unilateral Promise to Purchase -> bank vendor acquisition & constructive possession (`قبض حكمي`) -> Murabaha Sale Contract (preventing `Bay' al-Inah`).
3. Route any late-payment deterrent fee strictly to the Bank's Charity Fund (`حساب الخيرات`) and assign major maintenance/Takaful insurance to the Lessor in Ijara.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
