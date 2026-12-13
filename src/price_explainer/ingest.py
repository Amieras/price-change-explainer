from pathlib import Path
from decimal import Decimal, InvalidOperation
import pandas as pd, re, json

ALIASES={
 'product':['product','product_id','material','finished product','parent material','header material'],
 'item':['item','component','component_id','material number','component material','child material'],
 'description':['description','material description','item description','short text'],
 'quantity':['quantity','component quantity','qty','component qty','required qty'],
 'supplier':['supplier','vendor','vendor name','supplier name'],
 'price':['price','net price','unit price','quoted price','amount'],
 'currency':['currency','curr','waers'],
 'price_per':['price per','per','pricing unit','price unit','peinh'],
 'year':['year','valid year','quote year'],
 'remark':['remark','reason','supplier remark','price reason','comment','justification'],
 'effective_date':['effective date','valid from','date','validity start'],
 'bom_cost':['bom cost','total cost','standard cost','costed bom','total value','component cost','item cost','line cost','extended cost','bom line cost'],
}

def norm(s): return re.sub(r'[^a-z0-9]+',' ',str(s or '').strip().lower()).strip()
def canonical_columns(df):
    lookup={norm(c):c for c in df.columns}; rename={}
    for target, aliases in ALIASES.items():
        for a in aliases:
            if norm(a) in lookup: rename[lookup[norm(a)]]=target; break
    return df.rename(columns=rename)

def read_table(path:Path):
    suffix=path.suffix.lower()
    if suffix=='.csv':
        try: return pd.read_csv(path, dtype=str, encoding='utf-8-sig')
        except UnicodeDecodeError: return pd.read_csv(path,dtype=str,encoding='latin-1')
    if suffix in ('.xlsx','.xlsm'):
        book=pd.ExcelFile(path); out=[]
        for sheet in book.sheet_names:
            df=pd.read_excel(path,sheet_name=sheet,dtype=str)
            out.append((sheet,df))
        return out
    return None

def iter_tables(folder:Path, warnings=None):
    if not folder.exists():
        if warnings is not None: warnings.append(f"Folder not found: {folder}")
        return
    for p in sorted(folder.rglob('*')):
        if not p.is_file() or p.name.startswith('~$'): continue
        if p.suffix.lower() not in ('.csv','.xlsx','.xlsm'): continue
        if p.stat().st_size > 25*1024*1024:
            if warnings is not None: warnings.append(f"Skipped {p.name}: file exceeds 25 MB limit")
            continue
        try:
            if p.suffix.lower()=='.csv':
                df=read_table(p)
                if df is not None: yield p.name,'',canonical_columns(df)
            else:
                for sheet,df in read_table(p): yield p.name,sheet,canonical_columns(df)
        except Exception as exc:
            if warnings is not None: warnings.append(f"Skipped unreadable file {p.name}: {type(exc).__name__}")

def clean_text(v):
    if pd.isna(v): return ''
    return re.sub(r'\s+',' ',str(v)).strip()
def dec(v, default='0'):
    if v is None: return Decimal(default)
    s=str(v).replace(',','').strip()
    if not s or s.lower() in ('nan','none','-'): return Decimal(default)
    try: return Decimal(s)
    except InvalidOperation: return Decimal(default)

def load_dataset(sap_dir:Path, company_dir:Path):
    products={}; items={}; bom_rows=[]; old_rows=[]; price_rows=[]; warnings=[]
    for folder,kind in ((sap_dir,'sap'),(company_dir,'company')):
        for filename,sheet,raw in iter_tables(folder,warnings) or []:
            df=raw.copy(); source={'file':filename,'sheet':sheet}
            if 'item' in df.columns and 'price' in df.columns:
                for ix,row in df.iterrows():
                    item=clean_text(row.get('item')); supplier=clean_text(row.get('supplier')) or 'Unknown supplier'
                    if not item: continue
                    price_rows.append({**source,'row':int(ix)+2,'item':item,'supplier':supplier,'price':str(row.get('price','')),'currency':clean_text(row.get('currency')) or 'MYR','price_per':clean_text(row.get('price_per')) or '1','year':clean_text(row.get('year')),'effective_date':clean_text(row.get('effective_date')),'remark':clean_text(row.get('remark'))})
            if 'product' in df.columns and 'item' in df.columns and 'quantity' in df.columns:
                for ix,row in df.iterrows():
                    prod=clean_text(row.get('product')); item=clean_text(row.get('item'))
                    if not prod or not item: continue
                    rec={**source,'row':int(ix)+2,'product':prod,'item':item,'description':clean_text(row.get('description')),'quantity':str(row.get('quantity','1')),'bom_cost':str(row.get('bom_cost',''))}
                    (old_rows if ('old' in filename.lower() or 'old' in sheet.lower()) else bom_rows).append(rec)
                    products.setdefault(prod,{'product':prod,'items':[]}); items.setdefault(item,{'item':item,'description':rec['description']})
                    products[prod]['items'].append(item)
            elif 'item' in df.columns:
                for _,row in df.iterrows():
                    item=clean_text(row.get('item'))
                    if item: items.setdefault(item,{'item':item,'description':clean_text(row.get('description'))})
    # Keep duplicate component lines: SAP BOMs can legitimately repeat an item.
    if not products: warnings.append('No product BOM rows were recognized. Check exported CS03 column headings and folder selection.')
    if not price_rows: warnings.append('No supplier price rows were recognized. Check company price-list column headings.')
    return {'products':products,'items':items,'bom_rows':bom_rows,'old_rows':old_rows,'prices':price_rows,'warnings':warnings}
