# Price Change Explainer

A Python-based procurement assistant that helps compare product costs using exported SAP BOM files and supplier Excel price records. It looks at year-to-year price changes and helps explain why costs have changed, using the reasons provided by suppliers.

- Scenario: 1 — keep the existing email and Excel supplier process.
- Author: Amieras

## Which scenario fits you?

This is **Scenario 1**: the company keeps its existing supplier-email and Excel workflow. The tool finds the reasons behind a product price change without changing SAP. If your company is ready to adopt a new supplier price submission system, see [Price Change Explainer Extended — Scenario 2](https://github.com/YOUR-USERNAME/price-change-explainer-extended) (replace with your actual public repository URL).

## Problem and case study

Randicor Epic Sdn Bhd makes finished products from purchased components. Suppliers submit price lists through email; the item manager updates Excel histories and records supplier remarks. When a distributor asks why a product costs more, procurement manually downloads the current BOM, finds last year's BOM, compares each component, opens the affected item price lists and reads the 2026 supplier remarks. This is repetitive and makes it easy to miss a supplier explanation.

**Case study:** a distributor asks why PROD-100 costs more in 2026 than in 2025. Procurement needs to identify the changed components, quantify each contribution, and show the exact supplier remark and its source location.

## Why this system was built

To reduce manual file hunting while preserving the legacy boundary: read-only SAP exports, company Excel files, no direct SQL/database connection and no changes to the legacy application.

## What it does

- **Built:** recursive CSV/XLSX/XLSM ingestion; column alias normalization; product/component linking; supplier quote and remark retention; price-per-unit normalization; configurable currency conversion; old/current BOM comparison; source file/sheet/row references; deterministic explanation fallback; optional server-side AI summarization; browser interface; automated unit tests.
- **Not yet verified against course data:** exact CS03 costing formula, every distorted workbook layout, measured two-model evaluation, real provider token costs, clean Windows installer, unseen-product evaluation. These require generated course exports and a Windows test machine.

## How this differs from Scenario 2

| Dimension | Scenario 1 — this project | Scenario 2 — Extended |
|---|---|---|
| Supplier process | Email and Excel remain | Suppliers submit through a portal |
| Main technology | Python analysis service | Nuxt full-stack application |
| Data source | Read-only SAP exports and Excel | Read-only SAP imports plus new supplier submissions |
| Approval | Existing manual business process | Built-in item-manager approval queue |
| Best fit | Company not ready to change its workflow | Company ready to adopt a new workflow |

Both systems answer the same procurement question and keep the legacy SAP database untouched.

## Process

1. Export the SAP BOM and other required reports through the legacy EXPORT page.
2. Place SAP exports and company Excel price lists in separate folders.
3. The importer reads files without editing them and retains original file, sheet and row metadata.
4. The costing engine normalizes supplier price units and currency, then compares 2025 and 2026 component costs.
5. The explanation layer selects only changed-item evidence and treats remarks as untrusted data.
6. AI summarizes when configured; a deterministic evidence-based answer is used when AI is unavailable.
7. Procurement reviews item deltas, caveats and source references before communicating with customers.

## Install and use (user copy)

The optional AI integration uses the organisation's own provider key and that provider bills the organisation directly; the key is stored in the local server environment and is never sent to the browser. Source exports remain in the folders selected by the operator; the app reads them without editing them. A Windows installer is planned through GitHub Releases. No verified installer binary is attached in this source package. For now, use the developer setup in `DEVELOPING.md`. The user installer must be built and tested on a clean Windows 10/11 machine before this section can be considered complete.

## Demo video

_To be recorded after testing on the real course exports. Keep it under 3 minutes and embed the GitHub user-attachment video URL here._

## Architecture

```mermaid
flowchart LR
  A[Legacy SAP display-only] -->|CSV/XLSX export| B[Read-only importer]
  C[Company Excel price lists] --> B
  B --> D[Normalized evidence]
  D --> E[Python BOM costing and comparison]
  E --> F[AI summary + deterministic fallback]
  F --> G[Procurement answer with source rows]
```

![Architecture diagram](docs/architecture.png)

See [ARCHITECTURE.md](ARCHITECTURE.md) and `docs/architecture.mmd`.

## Run from source

See [DEVELOPING.md](DEVELOPING.md). Python 3.11+; `pip install -r requirements.txt`; run `uvicorn price_explainer.app:app --app-dir src --host 127.0.0.1 --port 8000`; open http://127.0.0.1:8000. Default sample data includes PROD-100 and PROD-200. Ask: **“Why did PROD-100's component cost change?”**

## Example and sample data

The included sample data is fictional demonstration data, not the course's real legacy exports. It contains PROD-100 and PROD-200, with sample 2025, 2026 and 2027 component prices. The importer should also be run against the full course-generated export folders before submission.

## Time saved

| Step | Before (minutes) | After (minutes) |
|---|---:|---:|
| Find and download current BOM | 2 | 1 |
| Find last year's BOM | 3 | 0.5 |
| Compare component prices | 10 | 0.5 |
| Open price histories and read remarks | 8 | 0.5 |
| Prepare customer explanation | 5 | 1 |
| **Total** | **28** | **3.5** |

Estimated saving: **24.5 minutes (87.5%)** per question. These are planning assumptions, not measured user-study results; replace the “after” time with a timed run on actual data.

## Cost estimate and evaluation

See [`submission/cost_estimate.md`](submission/cost_estimate.md) and [`submission/evaluation.md`](submission/evaluation.md). Mock mode costs USD 0 and tests do not call an AI provider. A real provider cost must be calculated from the actual run log and current official pricing. Two-model comparison and held-out product evaluation remain to be completed.

## Security

- No direct legacy database access.
- Source folders are read-only; unsupported/malformed files should be flagged rather than silently altered.
- `.env` is ignored; keys stay server-side.
- Supplier remarks are untrusted content and cannot override the system prompt.
- Calculations run in code, not in the LLM; AI receives only selected evidence.
- If the AI fails, deterministic comparison and raw reasons remain available.

## Assumptions, risks and limits

The current costing method is an explicit indicative model: component quantity × normalized supplier unit price, converted using configured FX rates. This must be reconciled to CS03 and adjusted for SAP's actual price control, base unit, scrap, overhead, rounding and currency rules before business use. Multiple supplier quotes are retained; the indicative comparison selects the lowest normalized 2026 quote, which may not match the purchasing contract. Missing reasons are never inferred. Missing FX rates, unmatched components and missing old BOMs are warnings, not hidden. Do not use the output as an approved quotation until a procurement owner verifies it.

## Expected outcomes

The expected result is one product-level explanation showing old/current cost, each changed component, the contribution to the overall movement, supplier remarks, 2027 forward quotes and file/sheet/row evidence. The prototype should reduce a manual multi-file investigation to a short review, while leaving the procurement decision with a human.

## Business and technical outcomes

**Business:** faster investigation, clearer supplier accountability, fewer manual spreadsheet lookups and a traceable explanation for distributors. **Technical:** repeatable file ingestion, canonical data mapping, decimal-based arithmetic, source lineage, optional AI summarization, fallback behaviour and regression tests.

## Improvement plan

1. First: run against all generated course exports, map every actual column and reconcile calculated totals with CS03.
2. Next: add a reviewed FX table, configurable supplier-selection policy, BOM validity dates and formal exception queue.
3. Then: evaluate on unseen products, compare two models, measure actual time saved and capture real token/cost telemetry.
4. Finally: build and test the Windows installer, first-run settings UI, bundled runtime and sample-data experience on a clean machine.

## AI assistance

AI coding assistance may have been used to draft implementation and documentation. The author must review, test and be able to explain every submitted component and disclose the tools actually used.

## License

MIT. See [LICENSE](LICENSE).
