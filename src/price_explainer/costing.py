from decimal import Decimal, ROUND_HALF_UP
from collections import defaultdict

def D(v):
    try: return Decimal(str(v or '0').replace(',',''))
    except Exception: return Decimal('0')

def normalize_price(price, price_per):
    per=D(price_per)
    if per<=0: raise ValueError('Price unit must be greater than zero')
    return D(price)/per

def latest_prices(rows, year='2026'):
    grouped=defaultdict(list)
    for r in rows:
        if str(r.get('year','')).strip()==str(year): grouped[r['item']].append(r)
    result={}
    for item, vals in grouped.items():
        # Retain all suppliers; choose latest row by effective date only for the item-level indicative price.
        vals=sorted(vals,key=lambda x:(x.get('effective_date',''),x.get('row',0)))
        result[item]=vals
    return result

def compare_product(product, current_bom, old_bom, prices, fx_rates=None, base_currency='MYR'):
    fx_rates=fx_rates or {'MYR':'1'}
    def total(lines, price_year):
        total=Decimal('0'); details=[]
        for line in lines:
            item=line['item']; qty=D(line.get('quantity','1'))
            candidates=[p for p in prices if p['item']==item and str(p.get('year',''))==str(price_year)]
            if not candidates:
                details.append({'item':item,'quantity':str(qty),'unit_price':None,'line_cost':None,'status':'missing_price','sources':[]}); continue
            # If several suppliers quote, show all; use lowest normalized base-currency quote for indicative scenario.
            normalized=[]
            for p in candidates:
                cur=p.get('currency') or base_currency
                rate=D(fx_rates.get(cur,'0'))
                if rate<=0:
                    details.append({'item':item,'status':'missing_fx','currency':cur,'sources':[p]}); continue
                unit=normalize_price(p.get('price'),p.get('price_per','1'))*rate
                normalized.append((unit,p,cur))
            if not normalized:
                details.append({'item':item,'status':'missing_fx','sources':candidates}); continue
            unit,p,cur=min(normalized,key=lambda x:x[0]); line_cost=qty*unit; total+=line_cost
            details.append({'item':item,'quantity':str(qty),'unit_price':str(unit),'line_cost':str(line_cost),'currency':base_currency,'supplier':p.get('supplier'),'remark':p.get('remark',''),'source':{k:p.get(k) for k in ('file','sheet','row')},'all_quotes':[{'supplier':q.get('supplier'),'price':q.get('price'),'currency':q.get('currency'),'remark':q.get('remark'),'source':{k:q.get(k) for k in ('file','sheet','row')}} for _,q,_ in normalized],'status':'ok'})
        return total,details
    now,now_details=total(current_bom,'2026'); old,old_details=total(old_bom,'2025')
    changes=[]
    old_map={r['item']:r for r in old_details}; now_map={r['item']:r for r in now_details}
    for item in sorted(set(old_map)|set(now_map)):
        a=old_map.get(item,{}); b=now_map.get(item,{})
        av=D(a.get('line_cost')); bv=D(b.get('line_cost'))
        delta=bv-av
        changes.append({'item':item,'old_cost':str(av) if a.get('line_cost') is not None else None,'new_cost':str(bv) if b.get('line_cost') is not None else None,'delta':str(delta),'direction':'up' if delta>0 else 'down' if delta<0 else 'unchanged','contribution_pct':str((delta/(now-old)*100).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)) if now!=old else '0','remark':b.get('remark',''),'supplier':b.get('supplier'),'source':b.get('source'),'status':b.get('status','ok'),'supplier_reasons':b.get('all_quotes',[])})
    sap_values=[D(line.get('bom_cost')) for line in current_bom if str(line.get('bom_cost','')).strip() not in ('','nan','None')]
    sap_reference=sum(sap_values,Decimal('0')) if sap_values else None
    reconciliation_delta=(now-sap_reference) if sap_reference is not None else None
    future=[]
    for line in current_bom:
        for q in prices:
            if q['item']==line['item'] and str(q.get('year'))=='2027': future.append({'item':line['item'],'supplier':q.get('supplier'),'price':q.get('price'),'currency':q.get('currency'),'price_per':q.get('price_per'),'remark':q.get('remark'),'source':{k:q.get(k) for k in ('file','sheet','row')}})
    warnings=['Indicative supplier selection uses the lowest normalized 2026 quote. Configure verified FX rates and reconcile the calculation with SAP CS03 before operational use.']
    if sap_reference is None: warnings.append('No SAP CS03 line-cost field was recognized; current cost reproduction cannot be verified from this export.')
    elif reconciliation_delta is not None and abs(reconciliation_delta)>Decimal('0.01'): warnings.append(f'SAP CS03 line-cost reconciliation difference: {reconciliation_delta} {base_currency}. Review the cost formula.')
    for detail in now_details+old_details:
        if detail.get('status')!='ok': warnings.append(f"{detail.get('item')}: {detail.get('status')} — review source price and currency mapping.")
    return {'product':product,'currency':base_currency,'old_total':str(old),'current_total':str(now),'delta':str(now-old),'changes':changes,'future_quotes_2027':future,'sap_reference_total':str(sap_reference) if sap_reference is not None else None,'sap_reconciliation_delta':str(reconciliation_delta) if reconciliation_delta is not None else None,'current_details':now_details,'old_details':old_details,'warnings':warnings}
