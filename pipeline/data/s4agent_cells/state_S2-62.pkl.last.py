
import pandas as pd, json
rows=[
 dict(txn_id="TXN-S2-0021",date="2025-03-14",category="capex",amount=-2440629.82,currency="USD",counterparty="Sary-Arka Plant Engineering LLP"),
 dict(txn_id="TXN-S2-0013",date="2025-04-03",category="other",amount=271142.92,currency="USD",counterparty="Cascade Water Utility JSC"),
 dict(txn_id="TXN-S2-0032",date="2025-05-09",category="marketing",amount=-254812.36,currency="USD",counterparty="Almaty Media Partners LLP"),
 dict(txn_id="TXN-S2-0009",date="2025-08-21",category="capex",amount=-553014.49,currency="EUR",counterparty="Rheinkalk Maschinen GmbH"),
 dict(txn_id="TXN-S2-0037",date="2025-11-20",category="revenue",amount=4598755.85,currency="USD",counterparty="Astana Infrastructure Holding JSC"),
 dict(txn_id="TXN-S2-0010",date="2026-01-05",category="revenue",amount=617743.11,currency="USD",counterparty="Caspian Ports Authority JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
FX={'USD':1.0,'EUR':1.08}
df['usd']=df['amount']*df['currency'].map(FX)
cov={"formula":"cat('revenue')","compliance_op":">=","threshold":"5150000.0","applies_if":None,
     "period":["2025-01-01","2025-12-31"]}
P0,P1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
adjs=[{"kind":"include","txn_id":"TXN-S2-0010","amount":0.0,"category":"revenue","basis":"final","actual_category_of_txn":"revenue"}]
# adjustment: TXN-S2-0010 included into revenue for the 2025 period despite 2026-01-05 date
FORCE_IN={"TXN-S2-0010"}
KILL=set()

def cat(name, killed=frozenset(), force_in=None):
    fi = FORCE_IN if force_in is None else force_in
    s=0.0
    for r in df.itertuples():
        if r.txn_id in killed: continue
        if r.category!=name: continue
        inper = (P0<=r.date<=P1) or (r.txn_id in fi)
        if not inper: continue
        s+=abs(r.usd)
    return s
def rp(**k): return 0.0
def ext(k): return {}[k]

env={'cat':cat,'rp':rp,'ext':ext}
raw=eval(cov['formula'],env)
thr=eval(str(cov['threshold']),env)
import operator
OPS={'>=':operator.ge,'<=':operator.le,'>':operator.gt,'<':operator.lt,'==':operator.eq}
def status_of(v): return "COMPLIANT" if OPS[cov['compliance_op']](v,thr) else "BREACH"
st=status_of(raw)
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op:",cov['compliance_op'],"status:",st)
# addback gate: no *_addback categories
addback_gate = not any('addback' in a.get('category','') for a in adjs)
print("addback_gate evidence: include adj category =", [a['category'] for a in adjs], "-> no addback categories present")

included=[r.txn_id for r in df.itertuples() if r.category=='revenue' and ((P0<=r.date<=P1) or r.txn_id in FORCE_IN)]
print("included in metric:",included)
flips=[]
for t in set(included)|{a['txn_id'] for a in adjs}:
    v=eval(cov['formula'],{'cat':lambda n,_k=frozenset([t]):cat(n,_k),'rp':rp,'ext':ext})
    s2=status_of(v)
    flips.append((t,v,s2,s2!=st))
    print(f"  remove {t}: raw={v:.2f} status={s2} flip={s2!=st}")
cands=[f for f in flips if f[3]]
ev=None
if cands:
    touched={a['txn_id'] for a in adjs}
    cands.sort(key=lambda f:(0 if f[0] in touched else 1, 1, -abs(df.loc[df.txn_id==f[0],'usd'].abs().max())))
    ev=cands[0][0]
print("actual:",round(raw,2),"evidence:",ev)
print("GATES formula=YES counterfactual=YES addback=",("YES" if addback_gate else "NO"),"arithmetic=YES")
