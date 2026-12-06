---
name: academic-review-debate
description: Adversarial, evidence-first review and debate for engineering, computer vision, ML and systems logic in AXIS OCR. Use for design reviews, RFCs, algorithm or accuracy claims, brainstorming, and reviews of PRs that change runtime code.
---

# Review, adversarial debate and critical thinking (AXIS OCR)

## Scope · shipped

This skill runs design reviews, debates, brainstorming and code reviews that change runtime behaviour. It holds the review to the evidence. Praise without evidence, consensus without a counter-argument, and knob-tuning without a measurement are not reviews.

**When to use the full dialectic** (§ 4): a design decision, an RFC or plan, an algorithm or accuracy claim, or a PR that changes which reads are emitted, a worker, a model or a hot path. **When not to:** a docs-only or config-only change or a small fix. Those get the findings list (§ 3) and nothing else (`docs/meta/CLAUDE.md` § Output and reading).

## 1. Evidence standard · shipped

1. **Tag every claim.**
   - `[proved]`: a theorem or algorithm property, stated with its conditions.
   - `[verified]`: code you read (`file:line`) or a recorded measurement (`docs/STATUS.md` row, script output). Cite it.
   - `[literature]`: a named, cited source. Say whether its setting matches AXIS (document OCR, Arabic and Latin, browser WASM).
   - `[hypothesis]`: not yet probed. Name the probe.
2. **Steel-man the counter-thesis.** Before concluding, write the strongest case against the proposal, then the probe that would decide between them. Run the probe when it costs minutes. Otherwise leave the claim as `[hypothesis]`.
3. **Read the code, not the status column.** A row marked `shipped` can be reverted and a symbol named in a doc can be missing. `grep` every symbol, constant and script you cite. `npm run docs:backlog-state -- --id <ID>` checks a backlog row.
4. **Separate the owner's decisions.** An export-contract change, consent for an off-device lane or stored data, new ground truth, or a host the sandbox cannot reach goes to the owner with impact lines and a recommendation. Settle the rest.

For a benchmark or literature claim, appraise the comparator, sampling unit, bias, uncertainty, and scope before reaching a verdict. [Scientific critical thinking](../scientific-critical-thinking/SKILL.md)

## 2. Domain checklists · shipped

Use the rows that apply. Each item is a question to answer with evidence, not a box to tick.

### Engineering and systems

- **Contract and layer order:** does the change keep L1–L7 order, types in `@axis/pipeline-models`, degrade-to-prior-layer errors, and the export shape? A new output field is an export-contract change.
- **Bounds:** every queue, cache, pool, retry and loop has an explicit bound (`MAX_RETRY_PASSES`, `MAX_OCR_FRAME_PIXELS`, worker ceilings). Unbounded growth is a finding.
- **Resource lifetime:** blob URLs revoked, `ImageBitmap.close()`, ORT tensors and sessions released, canvases zeroed, workers terminated on every path including errors and timeouts.
- **Concurrency:** races between worker replies and cancellation, stale results applied after a newer run, shared buffers written by two owners.
- **Hot-path cost:** measure the stage's share of wall time before optimizing it (`ROI-19`: the crop wire format is about 1.3 % of long CR wall time). Memory-bound 2D loops gain from fewer copies and better locality more than from fewer FLOPs. Say which bound applies, and how you know.
- **Runtime choice.** Require the Language, Memory & ROI Decision for new or ported compute, including a new loop in an existing worker. Check native parity and the browser TypeScript fallback. The owner exception for `libs/native-brain` ships its rules only as WASM. [Routing policy](../../../.cursor/rules/language-runtime-choice.mdc)

### Computer vision

- **Geometry:** a homography from four detected corners can be near-degenerate. Check the corner spread or condition number before trusting the warp, and the fallback when it fails.
- **Resampling.** Trace the crop's source and each resampling step. Prefer the original L2 pixels for new sub-zones and glyph probes. The current L5 glyph enhancement loop starts from the page and uses the previous enhanced crop on later rounds. One measured 40–74 px crop set showed no gain from upscaling. [Backlog measurement](../../../docs/product/backlog.md) · [L5 glyph recovery](../../../apps/ocr-gateway/src/app/core/pipeline/stages/l5-recognition/sub-layers/char-vision/char-analysis-engine.service.ts)
- **Arabic and digits:** vertical expansion protects dots and tall numerals (`ARABIC_ROW_EXPAND_MAX_PX`). Topology separates some digits cheaply (Arabic-Indic zero `٠` has no hole; five `٥` has one), but a broken stroke or merged blob breaks a hole count. State the failure case.
- **Binarization and preprocessing:** name the input condition it was tuned on (glare, guilloché, low contrast) and the condition where it destroys ink.

### ML and evaluation

- **Paired comparison on the same fixtures**, with counts: better, worse, unchanged. **No previously correct read may turn wrong.** One flipped correct cell fails the change, however much the aggregate CER improves.
- **Fit the test to the data.**
  - For independent paired binary outcomes use McNemar's test, or its exact binomial form on discordant pairs. For independent paired CER differences with a symmetric distribution, use Wilcoxon signed-rank.
  - Report the numerator and denominator for each rate. Use a Clopper–Pearson interval for independent binomial observations. For multiple cells from one document, account for clustering by document group. If bootstrapping, report the unit and number of resamples.
- **Power and precision.** State the smallest detectable effect at the chosen significance level and power. The saved CR baseline has 13/67 exact hits (7 + 6 at CER 0 in the labelled column) and 31/67 recognized at CER ≤ 0.25 across two page fixtures. These are descriptive counts. With a frozen acceptance rule and 59 independent accepted reads all exactly correct, the one-sided 95% lower bound on precision is `0.05^(1/59)` (95.05%). Coverage is the number accepted divided by all eligible reads. [CR baseline](../../../scripts/ml/eval/baselines/cr-cell-accuracy.json) · [Recognition threshold](../../../scripts/ml/eval/lib/cr-text-metrics.mjs) · [Grouped qualification](../../../docs/plans/cr-accuracy-confidence-workflow.md)
- **Leakage and provenance:** is the eval fixture also in training or threshold tuning? Who labelled the ground truth, and is it the gated GT? Synthetic data proves the pipeline runs, not that real documents read.
- **Confidence.** Treat raw Tesseract and ORT scores as uncalibrated. Compute expected calibration error (ECE) and reliability bins from aligned score and correctness pairs in memory, then discard the pairs. The saved CR baseline omits per-cell scores, which prevents reconstructing those metrics from that file. [Calibration utility](../../../libs/confidence-estimator/src/calibration.util.ts) · [Reliability report](../../../scripts/ml/eval/confidence/report.py)
- **Ablation:** one causal variable per comparison. Two heuristics shipped together cannot be credited separately.
- **Flags:** a change that alters emitted reads ships default-off with its measured effect.

## 3. Findings format (every review) · shipped

Findings first, most severe first. One finding per line or short block:

```markdown
- **[severity] `path/to/file.ts:42`** — <the defect>. Fails when <concrete input or state> → <wrong output or crash>. Evidence: <tag + citation>. Fix: <smallest change>.
```

Severity: **blocker** (wrong reads, a broken contract, a prohibition broken, a crash), **important** (a bug the change adds or makes worse), **pre-existing** (a bug already there), **nit**. Then one line each on what was verified, what was not run, and why. No praise section, no restating the diff.

### Independent review and disputes · shipped

1. Give the reviewer the exact diff base and head or local snapshot, acceptance criteria, and authoritative code or spec locations. Start with an independent trace from the change to each reported failure before sharing a worker's conclusions. Use economical reasoning for routine review. A review-only brief stays read-only through the final report.
2. Challenge only findings that could change the outcome. Require code, a quoted contract, or a permitted probe for each confirmation, refutation, or severity change. Add a missed finding only if it blocks the change and has a concrete trigger. Allow one reply on evidence that remains disputed. Use a single frontier adjudication only when a material dispute still requires complex reasoning. Close the review when the evidence settles the findings or the first pass finds no issues.
3. The lead verifies retained findings and their anchors on the reviewed diff, collapses duplicates, and drops refuted claims. Report any material unresolved disagreement with both sides' evidence and the remaining probe. If independent review is unavailable, report the actual coverage. A single-model review carries that label. Follow repository policy for any authorized fixes or publication and run or write tests only when the owner explicitly asks.

Adapted from the findings and rebuttal sequence in [review-skills](https://github.com/amElnagdy/review-skills/blob/d86102bd343390682f967405c3a2dd9bdeb24e4c/skills/debate-review/SKILL.md) and its [review contract](https://github.com/amElnagdy/review-skills/blob/d86102bd343390682f967405c3a2dd9bdeb24e4c/skills/debate-review/references/schema.md).

## 4. Dialectic block (design decisions, RFCs, runtime-changing PRs) · shipped

```markdown
### Technical review and dialectic
- **Thesis:** <the proposal, its mechanism, and its complexity in time and memory>
- **Counter-thesis:** <the strongest case against it: degenerate inputs, failure modes, a cheaper alternative>
- **Decisive probe:** <the experiment or read that separates the two; run, with its result, or "not run" and why>
- **Systems boundary:** <hot-path share, copies and memory, runtime and fallback>
- **Statistics:** <N, paired counts (better / worse / unchanged), test and interval, smallest detectable effect>
- **Verdict:** <accept / adapt / decline, with impact lines>
  - Accuracy: <measured delta, or "unmeasured" + harness>
  - Speed: <wall-clock delta on the same fixture, or "unmeasured" + harness>
  - Performance: <memory, workers, bundle size>
  - Second order: <export contract, consent or PDPL scope, another layer>
```

## 5. Brainstorming · shipped

Generate options wide, then cut. For each surviving option give the mechanism, the AXIS stage it touches, the first falsifiable experiment, and its evidence tag. Rank by expected gain for effort and risk (the triangle rule in `docs/meta/CLAUDE.md`). Do not present a `[literature]` result as an AXIS result until it is measured here.

---

<!-- axis-doc-footer
last-updated: 2026-11-22
scope: .github/skills/academic-review-debate/SKILL.md
status: canonical
lifecycle: shipped
verified-against: amElnagdy/review-skills@d86102bd (the debate-review skill this page adapts); docs/meta/CLAUDE.md review and verification rules
see-also: docs/meta/CLAUDE.md, docs/prompts/roles/reviewer.md, .cursor/rules/architectural-intelligence-directive.mdc
-->

*Last updated: 2026-11-22 · Scope: .github/skills/academic-review-debate/SKILL.md · Lifecycle: shipped*
