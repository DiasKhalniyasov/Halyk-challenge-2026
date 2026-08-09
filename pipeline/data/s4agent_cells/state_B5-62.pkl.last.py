
import pandas as pd
rows=[
 dict(txn_id="TXN-B5-0040",date="2025-02-27",category="debt_drawdown",amount=14778160.01,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-B5-0035",date="2025-04-11",category="taxes",amount=-1127458.29,currency="USD",counterparty="State Revenue Committee Qyzylorda Office"),
 dict(txn_id="TXN-B5-0004",date="2025-06-18",category="opex",amount=-4863278.27,currency="USD",counterparty="Qyzylorda Rail Operations LLP"),
 dict(txn_id="TXN-B5-0007",date="2025-08-04",category="consulting",amount=-304651.41,currency="USD",counterparty="Syrdarya Capital LLP"),
 dict(txn_id="TXN-B5-0001",date="2025-08-29",category="interest_paid",amount=-1842006.73,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-B5-0033",date="2025-09-12",category="revenue",amount=11810944.19,currency="USD",counterparty="Astyk Trans Export JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov={"formula":"cat('debt_drawdown') - cat('interest_paid') - cat('taxes')","compliance_op":">=","threshold":"10000000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
p0,p1=pd.to_datetime(cov['period'][0]),pd.to_datetime(cov['period'][1])
adjustments=[]; ext_vals={}
rel=["Syrdarya Capital, LLP"]
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=' '.join(w for w in s.split() if w not in {'llp','llc','jsc','lp','inc'})
    return s
relset={norm(r) for r in rel}
def make(dead=frozenset()):
    d=df[~df.txn_id.isin(dead)]
    def cat(n):
        m=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    def rp():
        m=d[(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(lambda c:norm(c) in relset))]
        return float(m.amount.abs().sum())
    return cat,rp
def ext(k): return ext_vals[k]
def raw(dead=frozenset()):
    cat,rp=make(dead)
    return eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})
def status(v):
    thr=eval(cov['threshold'],{'cat':make()[0],'rp':make()[1],'ext':ext})
    ok = v>=thr if cov['compliance_op']=='>=' else eval(f"{v}{cov['compliance_op']}{thr}")
    if cov['applies_if'] is None: pass
    return ("COMPLIANT" if ok else "BREACH"),thr
v=raw(); st,thr=status(v)
cat,rp=make()
print("formula:",cov['formula'])
print("debt_drawdown",cat('debt_drawdown'),"interest_paid",cat('interest_paid'),"taxes",cat('taxes'))
print("raw",v,"thr",thr,"op",cov['compliance_op'],"status",st,"actual",round(v,2))
included=[t for t in df.txn_id if t in set(df[(df.category.isin(['debt_drawdown','interest_paid','taxes']))&(df.date>=p0)&(df.date<=p1)].txn_id)]
flips=[]
for t in included:
    v2=raw({t}); s2,_=status(v2)
    flips.append((t,round(v2,2),s2,s2!=st))
    print("CF",t,round(v2,2),s2,"FLIP" if s2!=st else "-")
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    ev=sorted(cands,key=lambda t:-abs(float(df.loc[df.txn_id==t,'amount'].iloc[0])))[0]
print("addback: no include adjustments ->", not any(a.get('kind')=='include' for a in adjustments))
print("EVIDENCE",ev)
