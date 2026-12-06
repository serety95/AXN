---
name: cavecrew
description: Route AXIS OCR work by reasoning complexity and delegate bounded tasks to economical agents. Use when planning or delegating AXIS lookup, implementation, or review, especially when an unresolved decision precedes the work.
---

# Cavecrew

## Route the work · shipped

1. Delegate at least one bounded packet for each actionable repository task when the host supports and authorizes it. For a narrow or lead-owned change, delegate a specific read-only check where appropriate. Use up to 20 subagents in total, including nested agents and retries. Schedule independent packets in waves that fit the actual host concurrency and quota. Agent roles are listed in the [Cavecrew guide](README.md).
2. Reserve frontier reasoning at high effort for an unresolved choice with material consequences, such as competing causes with conflicting evidence or an architectural tradeoff that changes correctness, cost, or a contract. Send one read-only brief asking for the strongest alternatives, the decisive evidence or probe, and the recommended choice with its tradeoffs. The lead resolves the choice under the repo's owner rules. A large diff, specialist terminology, or a settled design alone uses the implementation route.
3. Once the decision is settled, give economical workers disjoint, authorized implementation packets. Use a read-only review packet for independent verification and follow the [academic review protocol](../academic-review-debate/SKILL.md#3-findings-format-every-review--shipped). A review-only request ends with findings. If the required reviewer or model tier is unavailable, use the best permitted route and report the actual coverage, including when the result is single-model. Identify any unresolved choice that still blocks implementation.

| Packet | Codex model and effort when available |
| --- | --- |
| Targeted lookup or routine independent review | `gpt-6.2-sol`, low |
| Bounded implementation, routine planning, or test integration | `gpt-6.2-sol`, medium |
| Unresolved material decision with competing evidence | `gpt-6.2-astra`, high, read-only |

Recommend the corresponding model tier and effort on other hosts. Use only callable, authorized models and follow the repository quota rules.

## Brief and verify · shipped

Give each worker one self-contained brief with the goal, checkout and diff base, owned paths or read-only scope, material evidence or settled decisions, constraints, and observable acceptance criteria. Include the recommended model and effort. Mention concurrent work and preserve it. Name the allowed repo checks and run or write tests only when the owner explicitly asks. Ask for the files changed or evidence inspected, check outcomes, and remaining blockers. A follow-up should carry the specific correction and updated evidence.

For a request to review and fix, inspect the requested diff first. Dispatch an edit only for a verified actionable finding and have an independent reviewer check the resulting change. A request to write a summary in the reply stays read-only, including when the user asks for suggestions or says “fix nothing.” When the user asks for a report in a named repository document, the lead writes that document even if the review finds no issues. The source files remain inspection inputs. The lead checks the diff or cited source against the brief, verifies the applicable gates, and handles any authorized commit, push or external review.

## Choose checks for the deliverable · shipped

| When the brief includes | Give the worker or reviewer |
| --- | --- |
| A claim about accuracy, latency or memory | [Scientific critical thinking](../scientific-critical-thinking/SKILL.md) to identify the independent unit, comparator and evidence that would refute the claim |
| An implementation or a proposed dependency | [Ponytail](../ponytail/SKILL.md) to find an existing implementation and choose the smallest change that meets the acceptance criteria |
| A user-facing screen or visual change | [Taste](../taste-skill/SKILL.md) to check the interface against the brief at relevant viewport sizes and report observations from the actual screen |

For example, a gateway redesign that claims faster operator review needs both a browser observation and a timed comparison on matched tasks. The worker can reuse the current components, and the independent reviewer can check the screen and the measured claim separately. Record missing measurements as open questions. [Skill source notices and pinned revisions](../THIRD-PARTY-NOTICES.txt)

Adapted from the bounded brief and lead verification patterns in [delegate-skills](https://github.com/amElnagdy/delegate-skills/blob/48b53d33b53ef260de76c3d2c1313e2c62a24820/skills/codex-delegate/SKILL.md) and its [brief-writing reference](https://github.com/amElnagdy/delegate-skills/blob/48b53d33b53ef260de76c3d2c1313e2c62a24820/skills/codex-delegate/references/writing-the-brief.md).

---

<!-- axis-doc-footer
last-updated: 2026-12-01
scope: .github/skills/cavecrew/SKILL.md
status: canonical
lifecycle: shipped
verified-against: .codex/agents/cavecrew-*.toml; scripts/sync-tooling-links.cjs; amElnagdy/delegate-skills@48b53d33 (the brief-writing pattern this page adapts)
see-also: .github/skills/cavecrew/README.md, .github/skills/academic-review-debate/SKILL.md
-->

*Last updated: 2026-12-01 · Scope: .github/skills/cavecrew/SKILL.md · Lifecycle: shipped*
