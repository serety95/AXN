---
name: axis-stats-survival-analysis
description: "Survival and right-censored duration analysis for AXIS OCR deadlines: 240 s run fuse, adaptive zone deadlines (adaptive-zone-deadline.util.ts), straggler cutoffs (council-straggler.util.ts), and circuit-breaker recovery."
license: MIT
---

# AXIS Survival Analysis (Deadlines, Timeouts & Right-Censoring)

Evolved from `statistics-probability-skills/survival-analysis` for AXIS OCR (`libs/zonal-block/src/utils/adaptive-zone-deadline.util.ts`, `libs/recognition/src/utils/council-straggler.util.ts`, `libs/resource-profile/src/resource-breaker.util.ts`).

## When to Activate

- Analyzing timed-out, aborted, or deadline-clipped OCR runs (240 s run fuse, `CR_WARM_PADDLE_WAIT_MS`, per-zone deadlines, council straggler cutoffs).
- Setting circuit-breaker open/half-open backoff durations (`createCircuitBreaker`) or estimating pass-completion probability before launching retry pass $k$.

## Core AXIS Rules

1. **Treat timeouts as right-censored observations:** Never drop timed-out or aborted runs from latency benchmarks and never record them as zero—both bias median and p95 downward. Report **completion rate** alongside **Kaplan-Meier / censored tail quantiles** `[proved]`.
2. **Hazard-aware retry admission (`adaptive-zone-deadline.util.ts`):** Before starting retry pass $k$ (`pass < MAX_RETRY_PASSES`), compare remaining wall budget against the upper completion-time quantile of pass $k$. Short-circuit cleanly rather than risking a 240 s fuse kill that discards an already-usable pass-0 result.
3. **Straggler truncation (`council-straggler.util.ts`):** When multi-engine council workers run in parallel, cap slow-tail stragglers once decisive consensus is reached so one stalled worker does not dominate end-to-end wall time.
4. **Abort-signal hygiene:** Ensure every deadline fuse propagates an explicit `AbortSignal` into workers and HTTP sidecars (`:8080`, `:8081`) so cancelled scans release leases and memory immediately with zero zombie runs.
