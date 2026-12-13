import json, time
from datetime import date
from decimal import Decimal
from .config import LLM_PROVIDER,LLM_API_KEY,LLM_MODEL,LLM_BASE_URL,ROOT,LLM_DAILY_COST_LIMIT_USD,LLM_INPUT_PRICE_PER_MILLION,LLM_OUTPUT_PRICE_PER_MILLION

PROMPT=(ROOT/'prompts/price_explanation_v1.md').read_text(encoding='utf-8')
def _fallback(report,evidence):
    lines=[]
    for e in evidence:
        reason=e['remark'].strip() or 'No reason recorded in the source data.'
        loc=e['source'] or {}
        quotes=e.get('supplier_reasons') or []
        supplier_notes=' '.join(f"{q.get('supplier') or 'Unknown supplier'}: {q.get('remark') or 'No reason recorded.'} [{q.get('source',{}).get('file','unknown file')} / {q.get('source',{}).get('sheet') or 'CSV'} / row {q.get('source',{}).get('row','?')}]" for q in quotes)
        lines.append(f"{e['item']} moved {e['direction']} by {e['delta']} {report['currency']}. {supplier_notes or ('Recorded reason: '+reason)} Primary source: {loc.get('file','unknown file')} / {loc.get('sheet') or 'CSV'} / row {loc.get('row','unknown')}.")
    return {'answer':' '.join(lines),'provider':'deterministic','evidence':evidence}
def explain(report):
    evidence=[]
    for c in report['changes']:
        if c.get('direction')!='unchanged':evidence.append({'item':c['item'],'direction':c['direction'],'delta':c['delta'],'supplier':c.get('supplier'),'remark':c.get('remark') or '','supplier_reasons':c.get('supplier_reasons',[]),'source':c.get('source')})
    if not evidence:return {'answer':'No price movement was calculated from the available comparable rows. Check that 2025 and 2026 data are present.','provider':'deterministic','evidence':evidence}
    safe=_fallback(report,evidence)
    if LLM_PROVIDER!='openai' or not LLM_API_KEY:return safe
    in_rate=Decimal(str(LLM_INPUT_PRICE_PER_MILLION));out_rate=Decimal(str(LLM_OUTPUT_PRICE_PER_MILLION))
    if in_rate<=0 or out_rate<=0:return {**safe,'warning':'Set current input/output token prices in .env before enabling billable AI calls.'}
    log_path=ROOT/'logs/ai_calls.jsonl';log_path.parent.mkdir(exist_ok=True);today=date.today().isoformat();daily=Decimal('0')
    if log_path.exists():
        for line in log_path.read_text(encoding='utf-8').splitlines():
            try:
                rec=json.loads(line)
                if str(rec.get('timestamp','')).startswith(today):daily+=Decimal(str(rec.get('estimated_cost_usd','0')))
            except Exception:continue
    if daily>=Decimal(str(LLM_DAILY_COST_LIMIT_USD)):return {**safe,'warning':'Daily AI cost limit reached; deterministic explanation shown.'}
    start=time.time()
    try:
        from openai import OpenAI
        client=OpenAI(api_key=LLM_API_KEY,base_url=LLM_BASE_URL,timeout=20,max_retries=1)
        response=client.chat.completions.create(model=LLM_MODEL,messages=[{'role':'system','content':PROMPT},{'role':'user','content':json.dumps({'product':report['product'],'currency':report['currency'],'changes':evidence},ensure_ascii=False)}],temperature=0)
        answer=response.choices[0].message.content or safe['answer']
        known={q.get('source',{}).get('file') for e in evidence for q in (e.get('supplier_reasons') or []) if q.get('source',{}).get('file')} | {e['source'].get('file') for e in evidence if e.get('source') and e['source'].get('file')}
        exact_reasons=[q.get('remark') for e in evidence for q in e.get('supplier_reasons',[]) if q.get('remark')]
        if (known and any(name not in answer for name in known)) or any(reason not in answer for reason in exact_reasons):return safe
        usage=response.usage;input_tokens=getattr(usage,'prompt_tokens',0) or 0;output_tokens=getattr(usage,'completion_tokens',0) or 0
        cost=(Decimal(input_tokens)*in_rate+Decimal(output_tokens)*out_rate)/Decimal(1000000)
        record={'timestamp':date.today().isoformat()+'T'+time.strftime('%H:%M:%S'),'provider':'openai','model':LLM_MODEL,'product':report['product'],'input_tokens':input_tokens,'output_tokens':output_tokens,'estimated_cost_usd':str(cost.quantize(Decimal('0.00000001'))),'elapsed_ms':int((time.time()-start)*1000)}
        with log_path.open('a',encoding='utf-8') as f:f.write(json.dumps(record)+'\n')
        return {'answer':answer,'provider':'openai','evidence':evidence,'usage':record}
    except Exception as exc:return {**safe,'warning':f'AI unavailable; deterministic explanation shown ({type(exc).__name__}).'}
