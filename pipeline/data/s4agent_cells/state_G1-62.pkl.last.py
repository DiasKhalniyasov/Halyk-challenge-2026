
import pandas as pd, json
rows=[
 dict(txn_id="TXN-G1-0038",date="2025-03-03",category="debt_drawdown",amount=9617432.88,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-G1-0014",date="2025-05-14",category="opex",amount=-4500060.59,currency="USD",counterparty="Kokshetau Facility Services LLP"),
 dict(txn_id="TXN-G1-0048",date="2025-06-19",category="other",amount=-312904.17,currency="USD",counterparty="Astana Capital Advisers LLP"),
 dict(txn_id="TXN-G1-0020",date="2025-08-07",category="opex",amount=-690314.22,currency="USD",counterparty="Meridian Restructuring Advisers"),
 dict(txn_id="TXN-G1-0036",date="2025-08-26",category="other",amount=-384617.53,currency="USD",counterparty="Tengiz Industrial Insurance JSC"),
 dict(txn_id="TXN-G1-0037",date="2025-09-22",category="revenue",amount=8240517.36,currency="USD",counterparty="AgromashHolding KZ JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True
cov={"formula":"cat('revenue')","compliance_op":">=","threshold":"7200000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
ext_vals={"one_off_addback_restructuring":690314.22}
adjustments=[]
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return ' '.join(s.split())
related=[norm("Astana Capital Advisers L.L.P.")]
def make(d):
    def cat(n): 
        m=d[(d.category==n)&d.genuine&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    def rp():
        m=d[d.genuine&(d.amount<0)&d.counterparty.map(lambda c:norm(c) in related)]
        return float(m.amount.abs().sum())
    def ext(k): return ext_vals[k]
    return cat,rp,ext
cat,rp,ext=make(df)
raw=eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})
thr=eval(cov['threshold'],{'cat':cat,'rp':rp,'ext':ext})
import operator
ops={'>=':operator.ge,'<=':operator.le,'>':operator.gt,'<':operator.lt,'==':operator.eq}
def status_of(v): return "COMPLIANT" if ops[cov['compliance_op']](v,thr) else "BREACH"
st=status_of(raw)
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op:",cov['compliance_op'],"status:",st)
included=[r.txn_id for r in df.itertuples() if r.category=='revenue' and p0<=r.date<=p1]
print("included:",included)
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    c2,r2,e2=make(d2)
    v2=eval(cov['formula'],{'cat':c2,'rp':r2,'ext':e2})
    s2=status_of(v2)
    flips.append((t,v2,s2,s2!=st)); print(t,v2,s2,s2!=st)
ev=[f[0] for f in flips if f[3]]
evid=ev[0] if len(ev)==1 else (max(ev,key=lambda t:abs(df.loc[df.txn_id==t,'amount'].iloc[0])) if ev else None)
print("addback_gate: no include adjustments -> vacuous YES")
print("ANSWER",{"status":st,"actual":round(raw,2),"evidence_txn_id":evid})
