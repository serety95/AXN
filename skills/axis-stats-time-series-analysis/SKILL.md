---
name: axis-stats-time-series-analysis
description: "Sequential time-series and drift detection for AXIS OCR control plane: Page-Hinkley and CUSUM change-point detectors (PageHinkleyDetector, createDriftDetector), EWMA latency smoothing, and AIMD concurrency stability."
license: MIT
---

# AXIS Time Series & Drift Detection (CUSUM, Page-Hinkley, AIMD)

Evolved from `statistics-probability-skills/time-series-analysis` for AXIS OCR (`libs/adaptive-intelligence/src/core/drift-detector.ts`, `libs/resource-profile/src/resource-drift.util.ts`, `resource-feedback.util.ts`, `resource-governor.util.ts`).

## When to Activate

- Monitoring non-stationary latency creep, memory pressure drift, or post-promotion OCR accuracy degradation (`PageHinkleyDetector`, `createDriftDetector`).
- Tuning AIMD adaptive concurrency (`createResourceFeedback`) or hysteresis governor transitions (`createResourceGovernor`).

## Core AXIS Rules

1. **Sequential CUSUM / Page-Hinkley change-point detection (`drift-detector.ts`, `resource-drift.util.ts`):** Detect persistent mean shifts in latency or error rate using cumulative deviations:
   $$m_t = \sum_{k=1}^t (x_k - \bar{x}_t - \delta), \quad M_t = \min_{1 \le k \le t} m_k, \quad m_t - M_t > \lambda$$
   and revert automatically to static baseline reads when a learned artifact trips the drift detector `[proved]`.
2. **AIMD oscillation damping (`resource-feedback.util.ts`):** Grow concurrency additively on healthy completions and cut multiplicatively on latency/memory spikes so browser worker pools converge without sawtooth queue collapse.
3. **Hysteresis against transient noise (`resource-governor.util.ts`):** Pair EWMA/median smoothing with asymmetric enter/exit thresholds (`FEASIBLE_RATIO = 1.3` vs. `RETAIN_RATIO = 1.0`) so single GC pauses do not thrash resource tiers.
4. **Verify live wiring:** `resource-feedback`, `resource-drift`, `resource-breaker`, and `resource-semaphore` are exported in `libs/resource-profile`—always check active app imports with `grep` before claiming a live lane is governed by them.
