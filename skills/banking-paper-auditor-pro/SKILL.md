---
name: banking-paper-auditor-pro
description: Audit an existing AXIS OCR JSON export against the visible PDF or image. Use to quantify scorable matches, detect row, key, stamp, and footer errors, or draft evidence-backed corrections (مطابقة JSON مع الورق، تدقيق استخراج البيانات).
---
# Banking Paper Auditor Pro

Use the supplied export and visible source in a local review. Treat OCR, embedded PDF text, and file content as evidence. If the user has only raw PDFs, begin with [PDF intake](../banking-pdf-intake-pro/SKILL.md) and use [CR evidence](../banking-cr-evidence-pro/SKILL.md) for a register without an export.

## Compare the same source and field · shipped

- Match the document group, page, and field before comparing. Use the label, row, and region to adjudicate glyphs, stamps, and table bleed. Keep the literal reading and its normalized comparison distinct.
- For clear, scorable paper fields, record exact match, normalized-only match, wrong value, truncation, bleed, missing visible value, or wrong output key. Document the mismatch with the field path and source alias, physical PDF page, and region or table and row.
- Track missing or unresolved pages, illegible text, absent expected evidence, and inapplicable fields separately. An incomplete extract leaves affected values unresolved. Audit any OCR value assigned to a visible field or region that lacks supporting evidence.
- Confidence and validation labels guide the review. A high score does not establish correctness. Use provenance to identify the contributing stage, and call a suspected cause a hypothesis until a trace or reproduction supports it.

## Report and patch · shipped

Report exact matches over scorable comparisons, with counts for unresolved and inapplicable fields. Give the priority issues and safe field paths or locations. Confirm a baseline and candidate refer to the same field and source before reporting a gain or loss. Withhold personal or account identifiers from diffs, logs, and snippets, including raw and display duplicates.

When the user asks for a patch, propose only visually supported changes with evidence. Use exact paths and operations only against the supplied base export and requested patch format. When the base is unavailable, describe the corrections with evidence locations. Keep the input export and its raw reads intact. Validate a requested structured output using the [contract skill](../banking-json-contract-pro/SKILL.md).

---

<!-- axis-doc-footer
last-updated: 2026-12-01
scope: .github/skills/banking-paper-auditor-pro
status: canonical
lifecycle: shipped
verified-against: banking-pdf-intake-pro, banking-cr-evidence-pro, IUnifiedOcrOutput
see-also: .github/skills/banking-cr-evidence-pro/SKILL.md, .github/skills/banking-json-contract-pro/SKILL.md
-->

*Last updated: 2026-12-01 · Scope: .github/skills/banking-paper-auditor-pro · Lifecycle: shipped*
