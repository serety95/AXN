# 02 — Tier, Reasoning Effort & Escalation Rules

Optimize ROI by stepping **reasoning effort before upgrading model tier**, and capping retries deterministically so failures never burn unbounded tokens or quota.

## Effort-Before-Tier Ladder

Always step horizontally along reasoning effort (`low -> medium -> high`) on the current tier before escalating vertically to a higher-cost tier:

```text
T0_local (mechanical)
   -> T1_scout (low -> medium)           [read-only lookups, lint fixes]
   -> T2_builder (low -> medium -> high) [standard implementation]
   -> T3_architect (medium -> high)      [architecture, security, hard bugs]
```

## 2-Strike Escalation Gate (`max_retries_before_upgrade: 2`)

1. Start standard implementation at `T2_builder` (`medium` effort).
2. **Strike 1** (first failure on `auto-verify-loop` or `stop-gate-verifier`): keep `T2_builder`, bump effort to `high`, feed exact failing stderr/diff back, and diagnose root cause before editing.
3. **Strike 2** (second consecutive failure on the **same root cause**): escalate once to `T3_architect` (`high` effort) with a read-only root-cause brief containing both failed attempts and exact logs.
4. **Hard Stop (Strike 3):** If the upgraded tier still fails on the same root cause, **stop immediately** and report the exact blocker, commands run, and failing output to the owner. Never enter a retry loop.

## Provider & Quota Circuit Breakers

- **Zero tight-looping on 429 / capacity / quota errors:** If any provider or subagent returns rate-limit/quota exhaustion, pause spawning new subagents for that tier, fall back to a lower/alternate authorized tier only when permitted by the active scope, or stop and report the reset window.
- **No silent model downgrades on security/architecture gates:** Never silently drop a `T3_architect` security or compliance review to `T0_local`/`T1_scout` due to quota; report the unavailable tier explicitly.
- **De-escalate immediately after resolution:** Once a `T3_architect` decision resolves the ambiguity or root cause, hand the concrete spec, owned file list, and acceptance gate back down to `T2_builder` for execution.
