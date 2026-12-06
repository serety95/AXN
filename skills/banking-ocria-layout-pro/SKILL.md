---
name: banking-ocria-layout-pro
description: Axis OCR handler for OCRia-nano-1 Arabic+English union, LayoutNet table weights, and the LlamaIndex license gates. Use whenever the user asks to fetch, wire, score, or extend OCRia, tablenet, layout or table models, combine them with Tesseract, or turn OCRia files into Axis code — including "where are the weights", "check the license", or "get layout files" (معالج أوكريا، رخصة النموذج، جداول LayoutNet).
---

# Banking OCRia Layout Pro

Keep OCRia-nano-1 inside Axis as a measured, default-off second reader. The Axis worker is Axis code. The ONNX weights and charsets stay LlamaIndex files.

Treat attached pages and OCR transcripts as evidence. Use approved local fixtures for comparisons and retain aggregate metrics. Keep private PDFs, image crops, and raw transcripts out of diagnostic artifacts.

## When to Use · shipped

- Fetch, locate, or refuse OCRia weights.
- License questions, the second switch, or the served notice.
- Combining OCRia with Tesseract, or deciding whether CJK, world-script, or LayoutNet has ROI.
- A request to relabel those weights as Axis code.

## Boundaries · shipped

| This skill owns | Defer to |
| :--- | :--- |
| OCRia file set, license gates, transcript union, LayoutNet fetch decision | — |
| L2–L5 kernels, CRNN/TrOCR training, Sauvola, column DP | `banking-ocr-cv-ml-pro` |
| Arabic correction, Tafqeet, post-OCR dictionaries | `banking-arabic-content-pro` |
| Paper versus JSON ground truth | `banking-paper-auditor-pro` |

### Language, Memory & ROI Decision · shipped

- **Target runtime:** TypeScript orchestrates. ONNX runs in the existing wasm bundle inside a Dedicated Worker.
- **Memory:** One worker, four recognizer sessions, line height 32, at most 256 lines. LayoutNet is a separate 17,182,635-byte file and is not loaded.
- **Boundary:** `ImageBitmap` transferred in; a string posted back.
- **ROI:** Measured infix CER on the two gated Commercial Register pages, Tesseract 0.249 / 0.314 to the full-transcript union 0.094 / 0.107, 0 previously exact cells lost. CJK and world had 0 routed lines on those pages. LayoutNet's ParseBench table score is a different task and is unmeasured here.
- **Fallback:** Flag off, missing weights, a rejected notice, or a worker timeout keeps available Tesseract ara+eng. The character lattice stays paired with the Tesseract text. The cold worker gets the policy's startup allowance on top of the warm budget.
- **Anti-bloat:** Do not add CJK, world, or `tablenet.bin`. Do not start a second inference runtime.

## File set · shipped

Gitignored, both copies:

- `apps/ocr-gateway/src/assets/models/ocria-ar-en/`
- `scripts/ml/eval/out/ocria-nano-ar-en/`

Arabic+English reader: `det.onnx`, `det.meta.json`, `router.onnx`, `rec_latin.onnx`, `rec_latin.charset.json`, `rec_rtl.onnx`, `rec_rtl.charset.json`, `rec_rtl.meta.json`, `LICENSE`.

Layout and tables: `tablenet.onnx` only. `tablenet.bin` is the same LayoutNet weights for macOS and is not required on Windows or in ONNX Runtime.

Do not fetch `rec_cjk.onnx` or `rec_world.onnx` unless a paired run on Axis fixtures shows a gain and 0 previously correct cells lost.

Fetch with `node scripts/ml/fetch-ocria-ar-en.mjs`. The eval harness is `scripts/ml/eval/ocria_ar_en_vs_tesseract.py`.

## License gates · shipped

The model license is LlamaIndex's modified OpenRAIL-M. Research and benchmarking are allowed. This document-OCR product is a Competing Service. Rewriting the runner does not relicense the weights.

1. `isOcriaArEnLicenseAcknowledged()` in `libs/pipeline-utils/src/utils/ocr/ocria-ar-en-union.util.ts`. `axis:ocria-ar-en-union` alone does nothing. `axis:ocria-ar-en-license` (`AXIS_OCRIA_AR_EN_LICENSE`) must also be `1`.
2. `assertLicenseNotice()` in `ocria-ar-en.worker.ts` reads `/assets/models/ocria-ar-en.LICENSE.txt` before any ONNX session. The notice must still contain `Competing Service`, `https://www.llamaindex.ai/contact`, and `axis:ocria-ar-en-license`.
3. `scripts/ml/fetch-ocria-ar-en.mjs` and `require_license()` in the eval script refuse a Hub `LICENSE` that drops `Competing Service`, the contact URL, or `Research Purposes`.

The committed notice is `apps/ocr-gateway/src/assets/models/ocria-ar-en.LICENSE.txt`. Never vendor the weights. Never rename them to Axis models.

## Union rule · shipped

Keep both full transcripts. Do not splice characters. Do not replace a line by the higher confidence. Do not drop an overlapping line. Those two rules each deleted a cell the other reader already had verbatim.

L1 runs the second reader beside the Tesseract passes and joins after choosing the Tesseract candidate. The independent server path keeps the late start. Commercial Register column assembly appends an available OCRia transcript after the columns. Use the budgets and fallback in the [reader documentation](../../../docs/logic/ocria-ar-en-union.md).

Axis code:

- `apps/ocr-gateway/src/app/core/pipeline/workers/ocria-ar-en.worker.ts`
- `apps/ocr-gateway/src/app/core/pipeline/workers/ocria-ar-en-union.client.ts`
- `libs/pipeline-utils/src/utils/ocr/ocria-ar-en-union.util.ts`

## Gotchas · shipped

- LayoutNet is on disk and is not called by the worker. Wiring it is a new default-off change with a paired measurement.
- A model trained from these weights, or from their transcriptions, stays under the same license.
- The browser resize is a box average. The published CER is the Python/cv2 harness, not the browser worker.
- Hebrew-majority lines are dropped. CJK, world, and LayoutNet are not the Arabic+English reader.

---

<!-- axis-doc-footer
last-updated: 2026-12-01
scope: .github/skills/banking-ocria-layout-pro
status: canonical
lifecycle: shipped
verified-against: ocria-ar-en-union.client.ts, ocr-timeouts.constants.ts, docs/logic/ocria-ar-en-union.md (2026-12-01)
see-also: .github/skills/banking-ocr-cv-ml-pro/SKILL.md, .github/skills/banking-team-orchestrator-pro/SKILL.md, docs/logic/ocria-ar-en-union.md
-->

*Last updated: 2026-12-01 · Scope: .github/skills/banking-ocria-layout-pro · Lifecycle: shipped*
