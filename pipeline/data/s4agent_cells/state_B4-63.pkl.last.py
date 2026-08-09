
import json,re,pandas as pd
cov={"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=","threshold":"500000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 dict(txn_id="TXN-B4-0030",date="2025-03-20",category="revenue",amount=2048994.35,currency="USD",cp="Shymkent Fuel Distributors LLP"),
 dict(txn_id="TXN-B4-0021",date="2025-05-14",category="capex",amount=-1527726.21,currency="USD",cp="Atyrau Pipeline Engineering LLP"),
 dict(txn_id="TXN-B4-0015",date="2025-06-25",category="revenue",amount=1943580.97,currency="USD",cp="Shymkent Fuel Distributors LLP"),
 dict(txn_id="TXN-B4-0009",date="2025-07-08",category="consulting",amount=-303949.09,currency="USD",cp="Kazyna Capital LLP"),
 dict(txn_id="TXN-B4-0056",date="2025-09-22",category="revenue",amount=1946791.21,currency="USD",cp="Shymkent Fuel Distributors LLP"),
 dict(txn_id="TXN-B4-0014",date="2025-10-15",category="revenue",amount=3084375.68,currency="USD",cp="Shymkent Fuel Distributors LLP"),
 dict(txn_id="TXN-B4-0026",date="2025-11-20",category="revenue",amount=979403.89,currency="USD",cp="Turkistan Petroleum Traders LLP"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df.date)
led=pd.read_csv("../master_ledger_2025.csv")
acct=dict(zip(led.txn_id,led.account_id))
df['account_id']=df.txn_id.map(acct)
print(df[['txn_id','account_id','cp','amount','category']])
related=["Kazyna Capital LLP."]
def norm(s):
    s=str(s).lower()
    s=re.sub(r'[^a-z0-9 ]','',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return ' '.join(s.split())
REL={norm(r) for r in related}
adjust_excluded={"TXN-B4-0026"}
p0,p1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
def active(excl):
    return df[~df.txn_id.isin(excl)]
def make(excl):
    d=active(excl)
    def cat(n):
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp():
        s=d[(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(d.cp.map(norm).isin(REL))]
        print("  rp rows:",list(s.txn_id),float(s.amount.abs().sum()))
        return float(s.amount.abs().sum())
    def ext(k): return {}[k]
    return dict(cat=cat,rp=rp,ext=ext)
thr=eval(cov['threshold'],{},make(adjust_excluded))
import operator
OPS={"<=":operator.le,">=":operator.ge,"<":operator.lt,">":operator.gt,"==":operator.eq}
def evaluate(excl):
    v=eval(cov['formula'],{},make(excl))
    ap=True if cov['applies_if'] is None else bool(eval(cov['applies_if'],{},make(excl)))
    st="COMPLIANT" if (not ap) else ("COMPLIANT" if OPS[cov['compliance_op']](v,thr) else "BREACH")
    return v,st
print("formula eval'd:",repr(cov['formula']))
raw,status=evaluate(adjust_excluded)
print("raw",raw,"thr",thr,"op",cov['compliance_op'],"status",status)
# counterfactual
included=[t for t in df.txn_id if t not in adjust_excluded and df.set_index('txn_id').loc[t,'amount']<0 and norm(df.set_index('txn_id').loc[t,'cp']) in REL]
touched=list(adjust_excluded)
flips=[]
cands=set(included)|set(touched)
for t in sorted(cands):
    if t in adjust_excluded:
        excl=adjust_excluded-{t}
    else:
        excl=adjust_excluded|{t}
    v,s=evaluate(excl)
    flips.append((t,v,s,s!=status))
    print("CF",t,round(v,2),s,"FLIP" if s!=status else "no-flip")
ev=None
fl=[f for f in flips if f[3]]
if fl:
    fl.sort(key=lambda f:(0 if f[0] in touched else 1, 0 if f[0] in included else 1, -abs(df.set_index('txn_id').loc[f[0],'amount'])))
    ev=fl[0][0]
print("cf_gate",len(cands)>0,"addback: no include adjustments -> gate YES")
print("ANSWER",{"status":status,"actual":round(raw,2),"evidence_txn_id":ev})
