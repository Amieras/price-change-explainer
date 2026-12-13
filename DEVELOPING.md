# Developing Scenario 1

## Requirements
Python 3.11+ (tested target: 3.12), pip. Docker is needed only to run the separate legacy SAP image supplied by the course; this application does not connect to its database.

## Run on macOS/Linux
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn price_explainer.app:app --app-dir src --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000. Windows PowerShell: `py -m venv .venv`, `.venv\Scripts\Activate.ps1`, `pip install -r requirements.txt`, then the same uvicorn command.

## Data folders
By default the app uses `sample_data/sap_exports` and `sample_data/company_files`. Set `SAP_EXPORT_DIR` and `COMPANY_FILES_DIR` in `.env` to point to the two real folders. The importer recursively reads CSV, XLSX and XLSM. It never writes to source folders.

## AI configuration
Default `LLM_PROVIDER=mock` is deterministic and free. For OpenAI set `LLM_PROVIDER=openai`, `LLM_API_KEY`, and `LLM_MODEL`. Never commit `.env`. AI is optional; comparisons and evidence remain available without it.

## Tests
`pytest -q` (no network/API calls).

## Windows installer
`installer/build_windows.ps1` is intended to run on Windows with Python and Inno Setup installed. The GitHub Release workflow builds on a Windows runner. This Linux build environment cannot verify the installer on a clean Windows 10/11 machine; complete that test before claiming installer compliance.

## Source map
| Concern | File |
|---|---|
| File parsing and normalization | `src/price_explainer/ingest.py` |
| BOM costing and comparison | `src/price_explainer/costing.py` |
| AI prompt/provider/fallback | `src/price_explainer/ai.py`, `prompts/` |
| HTTP app and UI | `src/price_explainer/app.py` |
| Configuration | `src/price_explainer/config.py` |
