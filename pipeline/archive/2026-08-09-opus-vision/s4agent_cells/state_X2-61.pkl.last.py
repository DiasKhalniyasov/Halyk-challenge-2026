
import pandas as pd, json
rows=[
("TXN-X2-0009","2025-02-05","debt_drawdown",24880415.63,"USD","Halyk Bank of Kazakhstan JSC"),
("TXN-X2-0018","2025-03-27","revenue",16284733.51,"USD","Kaspi Polymer Distribution LLP"),
("TXN-X2-0031","2025-04-16","opex",-18663412.09,"USD","Aktobe Utilities Services LLP"),
("TXN-X2-0052","2025-05-19","capex",-3120884.37,"USD","Aktobe Extrusion Works LLP"),
("TXN-X2-0047","2025-06-11","opex",-2341668.72,"USD","Ural Plant Decommissioning LLP"),
("TXN-X2-0038","2025-07-14","consulting_related_party",-812443.19,"USD","Aktobe Capital Advisers LLP"),
("TXN-X2-0044","2025-08-12","consulting_related_party",-455118.62,"USD","Zhaiyk Polymer Trading LLP"),
("TXN-X2-0074","2025-08-26","capex",-1842317.44,"EUR","Nordwerk Polymertechnik GmbH"),
("TXN-X2-0025","2025-09-02","opex",-1043772.64,"USD","Kaspi Industrial Repairs LLP"),
("TXN-X2-0063","2025-10-08","revenue",13417908.26,"USD","Turan Packaging Industries LLP"),
("TXN-X2-0086","2025-11-05","other",-604277.85,"USD","Ilek Trading House LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
FX=1.07642
df["usd"]=[a*FX if c=="EUR" else a for a,c in zip(df.amount,df.currency)]
cov=json.loads('''{"formula": "cat('opex')", "compliance_op": "<=", "threshold": "25000000.0", "applies_if": null, "period": ["2025-01-01","2025-12-31"]}''')
adjustments=[]
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
ext={"one_off_decommissioning_addback":2341668.72}
killed=set()
def mk(dead):
    d=df[~df.txn_id.isin(dead)]
    return d
def helpers(dead):
    d=mk(dead)
    def cat(n): 
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.usd.abs().sum())
    rel=["aktobe capital advisers","ilek trading house"]
    def norm(x):
        import re
        x=re.sub(r'[^a-z0-9 ]','',x.lower())
        return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',x).strip()
    def rp():
        s=d[(d.usd<0)&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(lambda c: norm(c) in rel))]
        return float(s.usd.abs().sum())
    return {"cat":cat,"rp":rp,"ext":lambda k:ext[k]}
h=helpers(killed)
raw=eval(cov["formula"],{},h)
thr=eval(str(cov["threshold"]),{},h)
op=cov["compliance_op"]
def stat(v): return "COMPLIANT" if (v<=thr if op=="<=" else v>=thr) else "BREACH"
st=stat(raw)
print("formula:",cov["formula"],"raw:",raw,"thr:",thr,"op:",op,"status:",st)
incl=[t for t in df.txn_id if df.set_index("txn_id").loc[t,"category"]=="opex"]
print("included:",incl)
flips=[]
for t in incl:
    h2=helpers(killed|{t}); r2=eval(cov["formula"],{},h2); s2=stat(r2)
    flips.append((t,r2,s2,s2!=st)); print(t,round(r2,2),s2,s2!=st)
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    ev=max(cands,key=lambda t: abs(df.set_index("txn_id").loc[t,"usd"]))
print("actual",round(raw,2),"evidence",ev)
print("addback: no include adjustments -> gate YES (vacuous)")
