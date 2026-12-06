---
name: banking-core-pro
description: Multi-platform Core Banking architect (Temenos T24 & Oracle FLEXCUBE) for CIF, CASA, limits, collateral, GL reconciliation, and ISO 20022. Use for core integration and EOD/COB batch design.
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
  - core-banking
  - flexcube
  - t24
  - iso20022
---

# Banking Core Pro

Multi-platform Core Banking architect (Temenos T24 & Oracle FLEXCUBE) for CIF, CASA, limits, collateral, GL reconciliation, and ISO 20022. Use for core integration and EOD/COB batch design.

## Core Execution Protocol

1. Design CIF, CASA, credit limit hierarchies, collateral linkages, and arrangement lifecycles across T24 and FLEXCUBE.
2. Validate ISO 20022 / REST API idempotency, dead-letter queues, subledger-to-GL reconciliation, and EOD/COB batch ordering.
3. Enforce CBE operational controls, dual authorization, and immutable audit trails.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
