
import pandas as pd
rows=[
 dict(txn_id="TXN-P3-0002",date="2025-03-18",category="financing_inflows",amount=5442118.93,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-P3-0024",date="2025-05-07",category="opex",amount=-612884.25,currency="EUR",counterparty="Rheinland Katalyse Service GmbH"),
 dict(txn_id="TXN-P3-0028",date="2025-06-24",category="opex",amount=-4218006.51,currency="USD",counterparty="Shymkent Plant Services LLP"),
 dict(txn_id="TXN-P3-0001",date="2025-08-05",category="consulting",amount=-264117.82,currency="USD",counterparty="Turan Capital LLP"),
 dict(txn_id="TXN-P3-0010",date="2025-09-11",category="revenue",amount=8104772.36,currency="USD",counterparty="KazMunayGas Refining JSC"),
 dict(txn_id="TXN-P3-0012",date="2025-09-27",category="insurance",amount=-211861.67,currency="USD",counterparty="Sentinel Insurance Group"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
RATE=83690.23/72146.75
df['usd']=[r.amount*(RATE if r.currency=='EUR' else 1.0) for r in df.itertuples()]
cov={"formula":"cat('financing_inflows') / (cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"1.70","applies_if":"cat('financing_inflows') > 4000000.00","period":["2025-01-01","2025-12-31"]}
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
adjustments=[]
print("adjustments:",adjustments,"-> addback_gate: no include adjustments -> YES")
def make(dead=frozenset()):
    d=df[~df.txn_id.isin(dead)]
    def cat(n): 
        m=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(m.usd.abs().sum())
    def rp(): return 0.0
    def ext(k): return None
    return cat,rp,ext
def compute(dead=frozenset()):
    cat,rp,ext=make(dead)
    env={'cat':cat,'rp':rp,'ext':ext}
    v=eval(cov['formula'],env); thr=eval(cov['threshold'],env)
    app=eval(cov['applies_if'],env)
    if not app: st="COMPLIANT"
    else: st="COMPLIANT" if eval(f"v {cov['compliance_op']} thr",{'v':v,'thr':thr}) else "BREACH"
    return v,thr,app,st
v,thr,app,st=compute()
cat,_,_=make()
print("EUR rate",RATE)
print("financing_inflows",cat('financing_inflows'),"revenue",cat('revenue'),"opex",cat('opex'))
print("formula:",cov['formula'],"raw",v,"thr",thr,"op",cov['compliance_op'],"applies",app,"status",st)
print("actual",round(v,2))
inc=df[(df.date>=p0)&(df.date<=p1)&(df.category.isin(['financing_inflows','revenue','opex']))].txn_id.tolist()
flips=[]
for t in inc:
    v2,_,_,s2=compute({t}); flips.append((t,round(v2,4),s2,s2!=st))
for f in flips: print(f)
fl=[f[0] for f in flips if f[3]]
print("flippers",fl)
ev=None
if fl:
    ev=sorted(fl,key=lambda t:-abs(df.set_index('txn_id').usd[t]))[0]
    num=[t for t in fl if df.set_index('txn_id').category[t]=='financing_inflows']
    if num: ev=sorted(num,key=lambda t:-abs(df.set_index('txn_id').usd[t]))[0]
print("evidence",ev)
