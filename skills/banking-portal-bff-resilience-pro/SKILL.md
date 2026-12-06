---
name: banking-portal-bff-resilience-pro
description: SME Digital Portal & Backend-for-Frontend (BFF) API gateway, idempotency, rate-limiting, and circuit-breaker architect. Use for resilient Angular-to-LOS/T24/I-Score integration.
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
  - bff
  - api-gateway
  - idempotency
  - circuit-breaker
---

# Banking Portal BFF Resilience Pro

SME Digital Portal & Backend-for-Frontend (BFF) API gateway, idempotency, rate-limiting, and circuit-breaker architect. Use for resilient Angular-to-LOS/T24/I-Score integration.

## Core Execution Protocol

1. Design resilient BFF aggregation endpoints connecting Angular SME portals with local OCR workers, LOS, I-Score, and T24/FLEXCUBE.
2. Enforce `Idempotency-Key` headers, bounded worker queues, HTTP 503 backpressure propagation, and graceful degradation to manual review.
3. Strip stack traces and raw PII from all API error responses.

## Zero-Tolerance Guardrails & Runtime Hooks

- **Egyptian Law 151/2020 (PDPL):** Enforced by `pdpl-law151-pii-egress-guard` and `session-memory-zeroize-teardown`. Never transmit raw customer PII (14-digit NIDs, IBANs, balances, CR extracts) to unauthorized external cloud endpoints.
- **14-Digit Egyptian NID:** Enforced by `egyptian-nid-luhn-prohibition-guard`. Validate structurally (`^[23][0-9]{13}$`, valid calendar `YYMMDD`, governorate `01-35, 88`, matched to printed DOB). Never apply Luhn Mod-10 checksums.
- **Evidence & Gate Integrity:** Enforced by `tafqeet-numeric-reconciliation-gate`, `gate-sequence-blocker-enforcer`, and `immutable-audit-ledger-logger`. Never fabricate missing figures (`Not Provided`).
