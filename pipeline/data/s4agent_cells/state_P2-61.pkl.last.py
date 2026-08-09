
import pandas as pd
rows=[
 dict(txn_id="TXN-P2-0028",date="2025-02-19",category="financing_inflows",amount=4882117.46,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-P2-0036",date="2025-04-23",category="capex",amount=-3204881.55,currency="USD",counterparty="Ural Refrigeration Works LLP"),
 dict(txn_id="TXN-P2-0009",date="2025-06-30",category="opex",amount=-5918004.37,currency="USD",counterparty="Almaty Chill Logistics LLP"),
 dict(txn_id="TXN-P2-0040",date="2025-07-15",category="opex",amount=-1104663.28,currency="USD",counterparty="Tien Shan Advisory Bureau"),
 dict(txn_id="TXN-P2-0012",date="2025-08-27",category="consulting",amount=-271884.36,currency="USD",counterparty="Zhetysu Capital Partners LLP"),
 dict(txn_id="TXN-P2-0034",date="2025-10-08",category="revenue",amount=7214663.82,currency="USD",counterparty="Magnum Distribution JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov={"formula":"(cat('revenue') + cat('financing_inflows')) / (cat('opex') + cat('capex'))","compliance_op":">=","threshold":"1.20","applies_if":None,"period":["2025-01-01","2025-12-31"]}
# adjustment: reclass already applied in bootstrap category (TXN-P2-0040 opex). No include adjustments.
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]','',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return ' '.join(s.split())
related={norm(x) for x in ["Zhetysu Capital Partners LLP"]}
def make(d):
    def cat(n): 
        m=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    def rp():
        m=d[(d.amount<0)&(d.counterparty.map(lambda c:norm(c) in related))]
        return float(m.amount.abs().sum())
    def ext(k): return {}[k]
    return cat,rp,ext
def compute(d):
    cat,rp,ext=make(d)
    return eval(cov['formula'],{"cat":cat,"rp":rp,"ext":ext})
def status(v):
    thr=eval(cov['threshold'])
    ok= v>=thr if cov['compliance_op']=='>=' else None
    return "COMPLIANT" if ok else "BREACH"
raw=compute(df); st=status(raw)
cat,rp,ext=make(df)
print("formula:",cov['formula'])
print("revenue",cat('revenue'),"fin",cat('financing_inflows'),"opex",cat('opex'),"capex",cat('capex'))
print("raw",raw,"thr",1.20,"op",cov['compliance_op'],"status",st,"actual",round(raw,2))
included=[r for r in rows if r['category'] in ('revenue','financing_inflows','opex','capex')]
touched={'TXN-P2-0040'}
flips=[]
for r in included+[x for x in rows if x['txn_id'] in touched and x not in included]:
    d2=df[df.txn_id!=r['txn_id']]
    try: v2=compute(d2); s2=status(v2)
    except ZeroDivisionError: v2=float('inf'); s2=status(v2)
    print(r['txn_id'],r['category'],r['amount'],"->",round(v2,4),s2,"FLIP" if s2!=st else "")
    if s2!=st: flips.append(r)
def key(r): return (0 if r['txn_id'] in touched else 1, 0 if r['category'] in ('revenue','financing_inflows') else 1, -abs(r['amount']))
ev=sorted(flips,key=key)[0]['txn_id'] if flips else None
print("addback: no include adjustments -> gate YES")
print("EVIDENCE",ev)
