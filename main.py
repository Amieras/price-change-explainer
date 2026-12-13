import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'src'))
import uvicorn
if __name__=='__main__': uvicorn.run('price_explainer.app:app',host='127.0.0.1',port=8000,reload=False)
