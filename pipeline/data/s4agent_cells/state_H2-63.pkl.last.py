
import pandas as pd
rows=[
 dict(txn_id="TXN-H2-0020",date="2025-02-14",category="debt_drawdown",amount=16043772.19,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H2-0046",date="2025-05-22",category="capex",amount=-1642880.53,currency="USD",counterparty="Bühler Grain Systems LLP"),
 dict(txn_id="TXN-H2-0038",date="2025-06-03",category="opex",amount=-3402915.66,currency="USD",counterparty="Kostanay Field Services LLP"),
 dict(txn_id="TXN-H2-0045",date="2025-07-08",category="other",amount=-487220.16,currency="USD",counterparty="Kostanay Investment Holding LLP"),
 dict(txn_id="TXN-H2-0018",date="2025-09-12",category="revenue",amount=8604120.37,currency="USD",counterparty="Kostanay Grain Elevator JSC"),
 dict(txn_id="TXN-H2-0014",date="2025-11-18",category="other",amount=1905338.22,currency="USD",counterparty="Aral Export Traders LLP"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
FX={'USD':1.0,'EUR':1.09}
df['usd']=df.apply(lambda r: r['amount']*FX[r['currency']],axis=1)
cov={"formula":"cat('capex')","compliance_op":"<=","threshold":"2000000.0","period":["2025-01-01","2025-12-31"],"applies_if":None}
adjs=[{"kind":"exclude","txn_id":"TXN-H2-0014","actual_category_of_txn":"other"}]
excluded={a['txn_id'] for a in adjs if a['kind']=='exclude'}
includes=[a for a in adjs if a['kind']=='include']
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
related=["Kostanay Investment Holding L.L.P."]
import re
def norm(n):
    n=n.lower(); n=re.sub(r'[^a-z0-9 ]','',n)
    n=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',n); return ' '.join(n.split())
relnorm={norm(x) for x in related}
def make(killed=(),reinstate=()):
    def cat(name):
        s=0
        for _,r in df.iterrows():
            if r.txn_id in killed: continue
            if r.txn_id in excluded and r.txn_id not in reinstate: continue
            if r.category==name and p0<=r.date<=p1: s+=abs(r.usd)
        return s
    def rp():
        s=0
        for _,r in df.iterrows():
            if r.txn_id in killed: continue
            if r.txn_id in excluded and r.txn_id not in reinstate: continue
            if r.usd<0 and norm(r.counterparty) in relnorm and p0<=r.date<=p1: s+=abs(r.usd)
        return s
    return dict(cat=cat,rp=rp,ext=lambda k:{}[k])
env=make()
raw=eval(cov['formula'],{},env)
thr=eval(str(cov['threshold']),{},env)
import operator
OPS={'<=':operator.le,'<':operator.lt,'>=':operator.ge,'>':operator.gt}
def stat(v): return "COMPLIANT" if OPS[cov['compliance_op']](v,thr) else "BREACH"
base=stat(raw)
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op:",cov['compliance_op'],"status:",base)
cands=[r.txn_id for _,r in df.iterrows() if r.category=='capex' and p0<=r.date<=p1 and r.txn_id not in excluded]+list(excluded)
flips=[]
for t in cands:
    if t in excluded:
        e=make(reinstate={t}); v=eval(cov['formula'],{},e)
    else:
        e=make(killed={t}); v=eval(cov['formula'],{},e)
    flips.append((t,v,stat(v),stat(v)!=base)); print(t,v,stat(v),stat(v)!=base)
fl=[f for f in flips if f[3]]
ev=None
if fl:
    def key(f):
        t=f[0]
        return (0 if t in excluded else 1, 0 if df.set_index('txn_id').loc[t,'category']=='capex' else 1, -abs(df.set_index('txn_id').loc[t,'usd']))
    ev=sorted(fl,key=key)[0][0]
print("addback: no include adjustments ->", not includes)
print("EVIDENCE",ev,"ACTUAL",round(raw,2))
