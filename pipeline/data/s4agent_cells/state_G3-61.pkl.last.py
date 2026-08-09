
import pandas as pd, json
rows=[
 dict(txn_id="TXN-G3-0001",date="2025-02-20",category="debt_drawdown",amount=1340882.19,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC",description="Working-capital term loan drawdown"),
 dict(txn_id="TXN-G3-0002",date="2025-05-08",category="debt_drawdown",amount=1061447.66,currency="USD",counterparty="Eurasian Development Bank",description="Promissory note proceeds"),
 dict(txn_id="TXN-G3-0023",date="2025-06-27",category="other",amount=-261905.44,currency="USD",counterparty="Taraz Holding Advisers LLP",description="Management advisory retainer"),
 dict(txn_id="TXN-G3-0022",date="2025-09-12",category="revenue_q3",amount=6942115.28,currency="USD",counterparty="Zhambyl Commodities JSC",description="Wholesale product sales settlement 2025"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True; df['dead']=False
cov={"formula":"cat('debt_drawdown') + ext('overdraft_facility')","compliance_op":"<=","threshold":"2500000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
ext_vals={"overdraft_facility":312480.55}
adjustments=[]
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return ' '.join(s.split())
related={norm('"Taraz Holding Advisers" LLP')}
def make_env(d):
    def cat(n): 
        m=(d.category==n)&d.genuine&~d.dead&(d.date>=p0)&(d.date<=p1)
        return float(d.loc[m,'amount'].abs().sum())
    def rp():
        m=d.genuine&~d.dead&(d.amount<0)&d.counterparty.map(lambda c: norm(c) in related)
        return float(d.loc[m,'amount'].abs().sum())
    def ext(k): return float(ext_vals[k])
    return dict(cat=cat,rp=rp,ext=ext)
def raw(d):
    return eval(cov['formula'],{},make_env(d))
def status(v):
    op=cov['compliance_op']; th=eval(str(cov['threshold']),{},make_env(df))
    ok = v<=th if op=='<=' else (v>=th if op=='>=' else (v<th if op=='<' else v>th))
    return ('COMPLIANT' if ok else 'BREACH'), th
val=raw(df); st,th=status(val)
print("formula:",cov['formula'])
print("cat(debt_drawdown)=",make_env(df)['cat']('debt_drawdown'),"ext=",ext_vals['overdraft_facility'])
print("raw=",val,"th=",th,"op=",cov['compliance_op'],"status=",st)
# counterfactual
included=[r.txn_id for r in df.itertuples() if r.category=='debt_drawdown' and p0<=r.date<=p1]
flips=[]
for t in included:
    d2=df.copy(); d2.loc[d2.txn_id==t,'dead']=True
    v2=raw(d2); s2,_=status(v2); flips.append((t,v2,s2,s2!=st))
    print("remove",t,"raw",round(v2,2),s2,"FLIP" if s2!=st else "-")
cands=[f for f in flips if f[3]]
ev=None
if cands:
    amt={r.txn_id:abs(r.amount) for r in df.itertuples()}
    cands.sort(key=lambda f:-amt[f[0]]); ev=cands[0][0]
print("addback: no include adjustments ->",True)
print("ANSWER",st,round(val,2),ev)
