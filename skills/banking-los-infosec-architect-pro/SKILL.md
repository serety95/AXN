---
name: banking-los-infosec-architect-pro
description: Banking LOS Decision Engine, Core Integration, and InfoSec/PDPL Architect aligned with CBE cybersecurity & Law 151/2020. Use for zero-trust topologies, Camunda/DMN, RBAC, and audit logs.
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
  - los
  - infosec
  - zero-trust
  - pdpl-151
---

# Banking LOS Infosec Architect Pro

Banking LOS Decision Engine, Core Integration, and InfoSec/PDPL Architect aligned with CBE cybersecurity & Law 151/2020. Use for zero-trust topologies, Camunda/DMN, RBAC, and audit logs.

## Core Execution Protocol

1. Design local-first browser WASM + air-gapped VPC sidecar (`:8080` / `:8081`) topologies with mTLS and zero external cloud PII egress.
2. Implement Camunda/DMN Gate 1 & Gate 2 STP rule engines, idempotent Core/I-Score connectors, and circuit breakers.
3. Enforce Keycloak RBAC Maker-Checker separation, Shadow Protocol PII masking, and SHA-256/BLAKE3 immutable audit trails.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
