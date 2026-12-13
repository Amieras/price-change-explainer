from pathlib import Path
from .ingest import load_dataset
from .costing import compare_product
from .ai import explain
from .config import SAP_DIR,COMPANY_DIR,FX_RATES

def dataset(): return load_dataset(SAP_DIR,COMPANY_DIR)
def product_report(product):
    data=dataset()
    current=[r for r in data['bom_rows'] if r['product']==product]
    old=[r for r in data['old_rows'] if r['product']==product]
    if not current: raise KeyError(f'Product {product} not found in current BOM exports')
    if not old: raise KeyError(f'No old BOM found for {product}; check Old Product Bom files')
    report=compare_product(product,current,old,data['prices'],fx_rates=FX_RATES)
    report['warnings']+=data['warnings']
    report['explanation']=explain(report)
    return report
