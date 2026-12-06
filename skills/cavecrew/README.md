# Cavecrew

The [Cavecrew skill](SKILL.md) explains when to work inline, delegate a bounded task, or use frontier reasoning for a complex decision. The repository's tooling sync exposes the skill through the supported skill directories. [Tooling sync script](../../../scripts/sync-tooling-links.cjs)

## Available roles · shipped

| Agent | Use for | Output |
| --- | --- | --- |
| `cavecrew-investigator` | Read-only symbol and caller lookup | Locations and a short note per result |
| `cavecrew-builder` | A settled edit in one or two files | Changed locations and verification receipt |
| `cavecrew-reviewer` | Read-only diff, branch, or file review | Concise, severity-tagged findings |

The checked-in Codex profiles define these roles. Model and effort depend on the launch surface and its available settings. [Investigator](../../../.codex/agents/cavecrew-investigator.toml) · [Builder](../../../.codex/agents/cavecrew-builder.toml) · [Reviewer](../../../.codex/agents/cavecrew-reviewer.toml)

For a small fix with a known cause, brief the builder on the affected files and acceptance criteria. If independent review is warranted, send the reviewer the diff base and the same criteria. Give an investigator its own packet only when a lookup would help settle the scope. For a pure review, use the reviewer and return the findings. [Academic review protocol](../academic-review-debate/SKILL.md)

The recommender accepts the upstream repository names as well as the local skill names. This example combines interface review, scientific appraisal and implementation scope. The CLI prints the recommended skills and the condition for handing a verified finding to a worker.

```sh
npm run agents:recommend -- --task "Review the mobile results screen and the evidence for a claimed OCR accuracy gain, then fix findings using existing components" --files apps/ocr-gateway/src/app/components/ocr-gateway/partials/ocr-gateway-result-sections.component.html
```

---

<!-- axis-doc-footer
last-updated: 2026-11-22
scope: .github/skills/cavecrew/README.md
status: canonical
lifecycle: shipped
verified-against: .codex/agents/cavecrew-*.toml; scripts/sync-tooling-links.cjs
see-also: .github/skills/cavecrew/SKILL.md, .github/skills/academic-review-debate/SKILL.md
-->

*Last updated: 2026-11-22 · Scope: .github/skills/cavecrew/README.md · Lifecycle: shipped*
