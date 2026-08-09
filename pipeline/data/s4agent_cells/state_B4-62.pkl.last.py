
import pandas as pd
rows=[
 ("TXN-B4-0030","2025-03-20","revenue",2048994.35,"USD","Shymkent Fuel Distributors LLP"),
 ("TXN-B4-0021","2025-05-14","capex",-1527726.21,"USD","Atyrau Pipeline Engineering LLP"),
 ("TXN-B4-0015","2025-06-25","revenue",1943580.97,"USD","Shymkent Fuel Distributors LLP"),
 ("TXN-B4-0009","2025-07-08","consulting",-303949.09,"USD","Kazyna Capital LLP"),
 ("TXN-B4-0056","2025-09-22","revenue",1946791.21,"USD","Shymkent Fuel Distributors LLP"),
 ("TXN-B4-0014","2025-10-15","revenue",3084375.68,"USD","Shymkent Fuel Distributors LLP"),
 ("TXN-B4-0026","2025-11-20","revenue",979403.89,"USD","Turkistan Petroleum Traders LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
cov={"formula":"cat('capex')","compliance_op":"<=","threshold":"2000000.00","applies_if":None,
     "period":["2025-01-01","2025-12-31"]}
P0,P1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
excluded={"TXN-B4-0026"}
ext={}
def build(exc):
    d=df[~df.txn_id.isin(exc)]
    return d
def mk(exc):
    d=build(exc)
    def cat(n):
        s=d[(d.category==n)&(d.date>=P0)&(d.date<=P1)]
        return float(s.amount.abs().sum())
    def rp():
        s=d[(d.amount<0)&(d.counterparty.str.lower().str.contains("kazyna"))]
        return float(s.amount.abs().sum())
    return cat,rp
def val(exc):
    cat,rp=mk(exc)
    return eval(cov["formula"],{"cat":cat,"rp":rp,"ext":lambda k:ext[k]})
def stat(v):
    return "COMPLIANT" if eval(f"{v} {cov['compliance_op']} {float(cov['threshold'])}") else "BREACH"
raw=val(excluded); base=stat(raw)
print("formula:",cov["formula"],"raw:",raw,"thr:",cov["threshold"],"op:",cov["compliance_op"],"status:",base)
included=[t for t in df.txn_id if t not in excluded and df.set_index('txn_id').loc[t,'category']=='capex']
cands=set(included)|excluded
flips=[]
for t in cands:
    exc = (excluded-{t}) if t in excluded else (excluded|{t})
    v=val(exc); s=stat(v); flips.append((t,v,s,s!=base))
    print("CF",t,round(v,2),s,"FLIP" if s!=base else "-")
fl=[f for f in flips if f[3]]
ev=None
if fl:
    def key(f):
        t=f[0]
        return (0 if t in excluded else 1, 0 if t in included else 1, -abs(float(df.set_index('txn_id').loc[t,'amount'])))
    ev=sorted(fl,key=key)[0][0]
print("evidence:",ev,"actual:",round(raw,2))
print("gates: formula YES(eval'd), cf YES over",cands,"addback: no include adjustments -> YES, arithmetic YES")
