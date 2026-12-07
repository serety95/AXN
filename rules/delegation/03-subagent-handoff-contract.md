# 03 — Subagent Handoff & Parallel Ownership Contract

Delegation reduces latency and context bloat **only** when every spawned subagent has an explicit contract, bounded scope, and collected deliverable.

## Mandatory Handoff Packet

Every delegation call must specify:

```yaml
role: "<distinct 2-5 word specialist role>"
agent: "<canonical AXN or project agent id>"
tier: "T1_scout | T2_builder | T3_architect"
effort: "low | medium | high"
access: "read-only | write"
skills: ["<1-3 targeted skill names>"]
owned_files: ["<explicit disjoint file paths or globs; empty for read-only>"]
acceptance_gate: "<exact command or check proving done>"
deliverable: "<structured format to return to parent>"
```

## Parallel Execution & Disjoint Write Ownership

1. **Parallelize independent read-only scouts freely** up to `defaults.max_parallel_subagents` (global default `6`, hard cap `20` total subagents including nested calls and retries).
2. **Parallel writers MUST own strictly disjoint file sets.** Two concurrent writers may never edit the same file.
3. **Lead-owned shared files:** Shared ledgers and index files (`CHANGELOG.md`, `docs/STATUS.md`, `docs/meta/*`, `config/orchestrator.json`, lockfiles) stay with the lead orchestrator; subagents may only propose read-only diffs or summaries for them.
4. **Worktree / branch isolation for heavy parallel builds:** When two subagents must both build, test, or modify overlapping modules concurrently, isolate each writer in its own git worktree/branch and merge sequentially through the lead.

## Delegation Completion & Depth Rules

1. **No fire-and-forget delegation:** If you spawn a subagent, you own waiting for its result, integrating it, and verifying the combined output before finishing your turn.
2. **Decompose only when justified:** Do not delegate a 1-file trivial edit or a single quick lookup that fits cleanly in the current context.
3. **Depth cap (`max_depth = 2`):** `Lead -> Specialist -> Narrow Scout`. Deeper nesting causes context loss and orphaned tasks unless explicitly authorized by an automated workflow script.
4. **Reuse active specialists:** For follow-up work on the same bounded scope, message the existing subagent instead of spawning a duplicate cold context.
