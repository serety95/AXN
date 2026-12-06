---
name: handoff
description: Compact the current conversation into an out-of-workspace handoff document for another agent with AXIS session anchors and zero PII.
argument-hint: "What will the next session be used for?"
---


# Handoff (AXIS OCR)

## Scope · shipped

Write a concise handoff document summarizing the current conversation and task state so a fresh agent can continue the work without context fragmentation or token exhaustion.

## Temporary file location · shipped

Save the handoff document strictly to the temporary directory of the host OS, **outside the repository workspace**, to preserve rebase-only git cleanliness:
- **Windows:** `%TEMP%\axis-handoff-<task-id>.md` (or `[System.IO.Path]::GetTempPath()`)
- **Unix / macOS:** `$TMPDIR/axis-handoff-<task-id>.md` (or `/tmp`)

Never commit a handoff document to tracked workspace directories.

## Required AXIS session anchors · shipped

The handoff document MUST declare the following anchors at the top:
1. **Active Branch & Commit State:** Target branch name, commit hash, and `git status` summary.
2. **Backlog Task ID:** Task ID from `docs/product/backlog.md` (e.g. `ROI-71`, `CR-84`, `TB-16`).
3. **Pipeline Layer (L1–L7):** Stated pipeline level for the task (L1 Acquisition through L7 Brain).
4. **Language & Memory Decision:** Active polyglot runtime selection (Rust, C++, Python, TypeScript).
5. **Verified Verification Gates:** List of all test/lint/doc gates run in the current session.

## Shadow protocol redaction · shipped

Strictly redact all sensitive data from the handoff document:
- No Egyptian NID (14 digits)
- No credit card PANs or expiry dates
- No passport MRZ strings
- No IBAN or bank account numbers
- No base64-encoded image payloads or raw image paths

## Document template · shipped

```markdown
# Session Handoff: [Backlog ID] [Task Summary]

- **Branch**: [branch-name] @ [commit-hash]
- **Backlog ID**: [ID from docs/product/backlog.md]
- **Pipeline Stage**: [L1-L7 Stage Name]
- **Language & Memory Decision**: [Target Language & Allocation Strategy]

### What was completed
- ...

### Current block / next immediate action
- ...

### Verification status
- Passed: [gates passed]
- Pending: [gates to run next]

### Reference documents
- [Link to plans or status rows]
```

---

<!-- axis-doc-footer
last-updated: 2026-11-22
scope: .github/skills/handoff/SKILL.md
status: canonical
lifecycle: shipped
see-also: docs/meta/CLAUDE.md, docs/governance/agent-working-method.md
-->

*Last updated: 2026-11-22 · Scope: .github/skills/handoff/SKILL.md · Lifecycle: shipped*
