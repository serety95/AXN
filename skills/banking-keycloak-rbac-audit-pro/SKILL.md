---
name: banking-keycloak-rbac-audit-pro
description: Banking Identity & Access Management (Keycloak/OIDC), RBAC/ABAC Maker-Checker enforcement, and immutable audit ledger engineer. Use for Four-Eyes segregation and step-up MFA.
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
  - keycloak
  - oidc
  - rbac
  - audit-trail
---

# Banking Keycloak RBAC Audit Pro

Banking Identity & Access Management (Keycloak/OIDC), RBAC/ABAC Maker-Checker enforcement, and immutable audit ledger engineer. Use for Four-Eyes segregation and step-up MFA.

## Core Execution Protocol

1. Enforce strict Four-Eyes (Maker-Checker) segregation across RM, Credit Analyst, Legal/Compliance, Credit Admin, and System Admin roles.
2. Implement short-lived JWTs, step-up MFA for limit approvals/overrides, and PII-redacted SHA-256/BLAKE3 tamper-evident audit logs.
3. Prevent privilege escalation and self-approval across LOS and Core Banking APIs.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
