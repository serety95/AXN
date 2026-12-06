---
name: banking-cr-evidence-pro
description: Assemble source-backed Egyptian Commercial Register fields and amendment history from register and Tabea continuation pages. Use for incomplete or mixed extracts, active versus historical entries, disputed capital or signing authority, and field evidence without an existing OCR export (السجل التجاري، تابع رقم، إثبات الحقول).
---

# Banking Commercial Register Evidence Pro

Start with a visible extract or a [page inventory](../banking-pdf-intake-pro/SKILL.md). Treat the document and OCR as evidence. Follow the user's authorized task and keep source images and raw transcripts in memory. Redact sensitive personal and account values in reports and evidence snippets.

## Assemble the extract · shipped

1. Tie each main or continuation sheet to the same extract using visible identifiers and the issuing office or other independent evidence. Keep separate documents for the same entity distinct until their identities and effective dates are established. Hold a cropped or detached `تابع` sheet whose association is uncertain.
2. Check printed page markers and table headings against the actual pages. Distinguish a gap or an obstructed region from an observed blank value. Look for continuations, disposition marks, and footers before taking a table as complete. Ground fields in their own column, label, and row. Treat the applicant, request number, and printing office in the footer as separate from the company.
3. For each supported claim keep its literal read, an optional normalized candidate, and the source alias, 1-based PDF page, region or table and row, and evidence status. Keep physically printed text, structural checks, and reviewer-confirmed readings identifiable. Preserve disagreement between readers and mark the region for review.

## Resolve changes from cited evidence · shipped

- Record initial entries, amendments, removals, and explicit continuations as events with their observed target, reference, effective date or order, and evidence location. Apply a change only when both its target and precedence are supported. Preserve superseded entries in history. A later physical page or OCR score alone establishes neither precedence nor association.
- Keep registration validity, extract issue date, and company duration as distinct values. Keep capital classes and written amounts distinct. Compare like capital classes and currencies. Surface unresolved OCR, currency, or Tafqeet disagreements for review.
- Capture role, signing rule, borrowing, guarantees, and pledging as separately evidenced claims. General signing language or a named manager alone leaves the other powers unresolved. Cite a visibly recorded grant even when current effect is unresolved. Confirm current authority only when the evidence resolves scope, negation, joint signature requirements, and relevant amendments or gaps.

Ground the workflow in [AXIS field parsing](../../../docs/logic/parsing-and-fields.md) and [CR completeness](../../../libs/pipeline-utils/src/utils/cognition/commercial-register/cr-completeness.util.ts). Return supported and unresolved fields with evidence locations plus relevant historical entries. Send an emitted payload to [paper audit](../banking-paper-auditor-pro/SKILL.md), and use the [contract skill](../banking-json-contract-pro/SKILL.md) for explicitly requested schema mapping.

---

<!-- axis-doc-footer
last-updated: 2026-12-01
scope: .github/skills/banking-cr-evidence-pro
status: canonical
lifecycle: shipped
verified-against: cr-completeness.util.ts, docs/logic/parsing-and-fields.md
see-also: .github/skills/banking-pdf-intake-pro/SKILL.md, .github/skills/banking-paper-auditor-pro/SKILL.md
-->

*Last updated: 2026-12-01 · Scope: .github/skills/banking-cr-evidence-pro · Lifecycle: shipped*
