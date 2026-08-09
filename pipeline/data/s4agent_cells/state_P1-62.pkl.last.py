
import pandas as pd, re
rows=[
 dict(txn_id="TXN-P1-0014",date="2025-03-05",category="rent",amount=-918443.27,currency="USD",counterparty="Aktau Terminal Properties LLP"),
 dict(txn_id="TXN-P1-0010",date="2025-05-21",category="capex",amount=-1842006.44,currency="USD",counterparty="Ural Crane Works LLP"),
 dict(txn_id="TXN-P1-0042",date="2025-06-17",category="opex",amount=-3104882.61,currency="USD",counterparty="Mangystau Berth Services LLP"),
 dict(txn_id="TXN-P1-0031",date="2025-07-09",category="consulting",amount=-283664.18,currency="USD",counterparty="Aktau Holdings L.L.P."),
 dict(txn_id="TXN-P1-0045",date="2025-08-12",category="opex",amount=-612884.19,currency="USD",counterparty="Kaspi Marine Engineering LLP"),
 dict(txn_id="TXN-P1-0030",date="2025-09-26",category="revenue",amount=6842117.53,currency="USD",counterparty="Caspian Shipping Lines JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov={"formula":"cat('revenue')","compliance_op":">=","threshold":"7100000.00","applies_if":None,
     "period":("2025-01-01","2025-12-31")}
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
excluded={"TXN-P1-0045"}  # kind exclude, mechanical
includes=[]  # none
ext={}
def mk(exc):
    d=df[~df.txn_id.isin(exc)]
    def cat(n):
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp():
        rel=['aktau holdings']
        def norm(x):
            x=re.sub(r'[^a-z ]','',x.lower())
            return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',x).strip()
        s=d[(d.amount<0)&(d.counterparty.map(lambda c: any(r in norm(c) for r in rel)))]
        return float(s.amount.abs().sum())
    return cat,rp
def evaluate(exc):
    cat,rp=mk(exc)
    env={'cat':cat,'rp':rp,'ext':lambda k:ext[k]}
    v=eval(cov['formula'],env)
    thr=eval(str(cov['threshold']),env)
    ok=(v>=thr) if cov['compliance_op']=='>=' else None
    ap=True if cov['applies_if'] is None else bool(eval(cov['applies_if'],env))
    st="COMPLIANT" if (not ap or ok) else "BREACH"
    return v,thr,st
raw,thr,status=evaluate(excluded)
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op:",cov['compliance_op'],"status:",status)
cat,rp=mk(excluded)
print("revenue sum:",cat('revenue'))
# counterfactual
cands=set(df[(df.category=='revenue')&(df.date>=p0)&(df.date<=p1)&(~df.txn_id.isin(excluded))].txn_id)|excluded
flips=[]
for t in sorted(cands):
    if t in excluded:
        exc=excluded-{t}
    else:
        exc=excluded|{t}
    v,_,s=evaluate(exc)
    flips.append((t,v,s,s!=status))
    print("CF",t,round(v,2),s,"FLIP" if s!=status else "-")
fl=[f for f in flips if f[3]]
ev=None
if fl:
    adj=[f for f in fl if f[0] in excluded]
    num=[f for f in fl if f[0] in set(df[df.category=='revenue'].txn_id)]
    pool=adj or num or fl
    ev=sorted(pool,key=lambda f:-abs(float(df[df.txn_id==f[0]].amount.iloc[0])))[0][0]
print("evidence:",ev,"actual:",round(raw,2))
print("gates: formula=YES(evald), cf=YES over",len(cands),"txns, addback: no include adjustments -> YES, arithmetic:",round(raw,2))
