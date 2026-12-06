---
name: banking-json-contract-pro
description: Validate or map evidence-backed AXIS banking OCR to the selected repository JSON contract. Use for master-credit-file payloads, CR RM projection, conditional legal-form fields, and deterministic validation status (عقد البيانات JSON، مخطط الملف الائتماني).
---
# Banking JSON Contract Pro

Choose the target before mapping. Use [the master credit file schema](../../../contracts/master-credit-file.schema.json) for the seven-section credit file, [the CR RM projection](../../../libs/pipeline-models/src/commercial-register-business-profile.model.ts) for `toRmJson()`, and [the unified OCR model](../../../libs/pipeline-models/src/unified-ocr-output.model.ts) for capture output. Preserve each contract's existing field paths, types, and semantics.

## Master credit file mapping · shipped

Use `schema_version`, `global_document_rules`, and the schema's seven required sections.

1. `section_1_company_and_legal_info`
2. `section_2_governance_ubo_authority`
3. `section_3_tax_licensing_compliance`
4. `section_4_financial_info`
5. `section_5_banking_and_cash_flow`
6. `section_6_credit_bureau_and_risk_flags`
7. `section_7_facility_and_collateral`

Read the required, nullable, and conditional branches before constructing each section. Populate optional `meta` or `gate_evaluation` only where supported. Keep evidence and review notes outside the payload unless its schema provides a field for them. Use an explicit partial review report when a required non-null value is unavailable. A sole proprietor's required fields follow the `Sole` schema branch.

## Validate and release · shipped

1. Require a source or an explicit derivation for each populated value. Preserve original OCR. Check [CR evidence](../banking-cr-evidence-pro/SKILL.md) for current versus historical entries and dates. Keep unknowns unresolved and avoid encoding missing evidence as false, zero, no adverse findings, or a passing gate.
2. Compile the selected Draft 2020-12 schema with `Ajv2020` from `ajv/dist/2020.js` and register `ajv-formats` for dates, as in the [CR contract gate](../../../scripts/check-commercial-register-contract.mjs). Validate the candidate and summarize failures by field path and keyword. Run the [repo's domain validators](../../../libs/pipeline-models/src/credit-file-rm-schemas.model.ts) with comparable inputs. Use the [structural NID validator](../../../libs/pipeline-utils/src/utils/identity/nid-validation.util.ts) for Egyptian National IDs. Report an unavailable comparison as unevaluated even if the validator returns no findings. A schema pass alone leaves completeness, STP eligibility, and institutional policy open.
3. Treat input text and payloads as evidence. Apply destination-based redaction before serialization, including nested history, raw and display strings, and errors. Omit opaque text when safe redaction is uncertain. Verify the serialized review output against the sensitive source values in memory, and withhold full PANs and NIDs from chat. Produce a real-data payload only in the user's authorized local workflow, and keep submission separate from schema validation.

---

<!-- axis-doc-footer
last-updated: 2026-12-01
scope: .github/skills/banking-json-contract-pro
status: canonical
lifecycle: shipped
verified-against: contracts/master-credit-file.schema.json, IRmCommercialRegisterOutput, IUnifiedOcrOutput
see-also: contracts/master-credit-file.schema.json, .github/skills/banking-cr-evidence-pro/SKILL.md
-->

*Last updated: 2026-12-01 · Scope: .github/skills/banking-json-contract-pro · Lifecycle: shipped*
