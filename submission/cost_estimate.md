# AI cost estimate

**Status: estimate template; replace with measured provider usage before submission.**

- Default development mode: deterministic mock model; API cost is USD 0.
- Configured provider/model: set `LLM_PROVIDER`, `LLM_MODEL`, and `LLM_API_KEY`.
- Pricing source: consult the selected provider's official pricing page on the date you run the evaluation. Prices change, so no unverified rate is hard-coded here.
- Each AI request records model, input/output token counts when the provider returns them, elapsed milliseconds and estimated cost in `logs/ai_calls.jsonl`.
- Monthly estimate formula: `measured cost per question × expected questions per month`.

Do not submit this estimate as measured evidence until you have run real calls and recorded the provider's then-current rates.
