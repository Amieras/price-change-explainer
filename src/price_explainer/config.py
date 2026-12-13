from pathlib import Path
import os, json
from dotenv import load_dotenv
load_dotenv()
ROOT=Path(__file__).resolve().parents[2]
DATA_ROOT=Path(os.getenv('DATA_ROOT', ROOT/'sample_data'))
SAP_DIR=Path(os.getenv('SAP_EXPORT_DIR', DATA_ROOT/'sap_exports'))
COMPANY_DIR=Path(os.getenv('COMPANY_FILES_DIR', DATA_ROOT/'company_files'))
LLM_PROVIDER=os.getenv('LLM_PROVIDER','mock').lower()
LLM_API_KEY=os.getenv('LLM_API_KEY','')
LLM_MODEL=os.getenv('LLM_MODEL','gpt-4.1-mini')
LLM_BASE_URL=os.getenv('LLM_BASE_URL') or None

try: FX_RATES=json.loads(os.getenv('FX_RATES_JSON','{\"MYR\":\"1\"}'))
except Exception: FX_RATES={'MYR':'1'}

LLM_DAILY_COST_LIMIT_USD=os.getenv('LLM_DAILY_COST_LIMIT_USD','2.00')
LLM_INPUT_PRICE_PER_MILLION=os.getenv('LLM_INPUT_PRICE_PER_MILLION','0')
LLM_OUTPUT_PRICE_PER_MILLION=os.getenv('LLM_OUTPUT_PRICE_PER_MILLION','0')
