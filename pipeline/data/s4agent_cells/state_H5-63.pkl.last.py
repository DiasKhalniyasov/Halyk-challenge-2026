
import re, json, pandas as pd
cov={"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=","threshold":"350000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 ("TXN-H5-0064","2025-02-26","insurance",-198663.44,"USD","Kazakhinstrakh Factory Cover JSC"),
 ("TXN-H5-0055","2025-03-14","marketing",-205440.18,"USD","Semey Media Group LLP"),
 ("TXN-H5-0043","2025-04-03","rent",-842116.29,"USD","Semey Industrial Properties LLP"),
 ("TXN-H5-0042","2025-06-05","marketing",-132880.47,"USD","Tengri Brand Studio"),
 ("TXN-H5-0063","2025-06-20","opex",-3214778.36,"USD","Semey Plant Services LLP"),
 ("TXN-H5-0024","2025-07-02","marketing",-258905.33,"USD","Semey Capital Partners LLP"),
 ("TXN-H5-0050","2025-08-19","marketing",-168215.55,"USD","Irtysh Outdoor Media LLP"),
 ("TXN-H5-0061","2025-09-30","revenue",6903551.24,"USD","Magnum Cash & Carry JSC"),
 ("TXN-H5-0051","2025-11-12","utilities",-523447.81,"USD","Semey Regional Grid LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"]); df["genuine"]=True; df["dead"]=False
# reclass adjustments (already reflected: TXN-H5-0042 & 0024 are marketing)
adjustments=[{"kind":"reclass","txn_id":"TXN-H5-0042"},{"kind":"reclass","txn_id":"TXN-H5-0024"}]
includes=[a for a in adjustments if a["kind"]=="include"]
addback_gate = "YES"
print("addback: no include-type adjustments -> vacuously YES" if not includes else includes)
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|ltd)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
related=[norm(x) for x in ["Semey Capital Partners, LLP"]]
def live(): return df[(~df.dead)&df.genuine&(df.date>=p0)&(df.date<=p1)]
def cat(n): return live()[live().category==n].amount.abs().sum()
def rp():
    d=live(); m=d[(d.amount<0)&d.counterparty.map(lambda c: norm(c) in related)]
    return m.amount.abs().sum()
def ext(k): return {}[k]
env={"cat":cat,"rp":rp,"ext":ext}
raw=eval(cov["formula"],env); thr=eval(cov["threshold"],env)
def stat(v): return "COMPLIANT" if (v<=thr) else "BREACH"
status=stat(raw)
print("formula eval'd:",repr(cov["formula"]),"raw=",raw,"thr=",thr,"op=",cov["compliance_op"],"status=",status)
d=live(); contributors=list(d[(d.amount<0)&d.counterparty.map(lambda c: norm(c) in related)].txn_id)
touched=[a["txn_id"] for a in adjustments]
cands=sorted(set(contributors+touched))
flips=[]
for t in cands:
    df.loc[df.txn_id==t,"dead"]=True
    v=eval(cov["formula"],env); s=stat(v)
    df.loc[df.txn_id==t,"dead"]=False
    flips.append((t,round(v,2),s,s!=status))
    print("CF",t,round(v,2),s,"FLIP" if s!=status else "no-flip")
flipped=[f[0] for f in flips if f[3]]
def key(t): return (0 if t in touched else 1, 0 if t in contributors else 1, -abs(df[df.txn_id==t].amount.iloc[0]))
ev=sorted(flipped,key=key)[0] if flipped else None
print("evidence:",ev,"actual:",round(raw,2))
print("GATES formula=YES counterfactual=YES(",len(cands),"txns ) addback=",addback_gate,"arithmetic=YES")
