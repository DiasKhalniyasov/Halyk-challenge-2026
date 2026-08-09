
import pandas as pd, json
cov={"name":"...","formula":"abs(cat('revenue') - max(cat('payroll'), cat('taxes')))","compliance_op":">=","threshold":"5000000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 ("TXN-P10-0011","2025-02-17","insurance",-248663.19,"USD","Eurasia Insurance Company JSC"),
 ("TXN-P10-0021","2025-03-12","rent",-1204663.28,"USD","Saryarka Terminal Properties LLP"),
 ("TXN-P10-0020","2025-04-09","payroll",-1204118.53,"USD","Karaganda Terminal Personnel LLP"),
 ("TXN-P10-0055","2025-05-08","revenue",7204882.16,"USD","Karaganda Distribution Group JSC"),
 ("TXN-P10-0017","2025-06-04","insurance",-142118.64,"USD","Tengiz Risk Engineering Bureau"),
 ("TXN-P10-0064","2025-08-21","utilities",-418204.37,"USD","Karaganda Energy Supply JSC"),
 ("TXN-P10-0063","2025-09-15","taxes",-882447.19,"USD","State Revenue Committee"),
 ("TXN-P10-0012","2025-10-27","opex",-118447.52,"USD","Altyn Fire Protection LLP"),
 ("TXN-P10-0002","2025-12-02","other",-318663.44,"USD","Saryarka Capital Partners LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"]); df["genuine"]=True; df["killed"]=False
# adjustments: one reclass, already reflected (TXN-P10-0017 category insurance)
adjs=[{"kind":"reclass","txn_id":"TXN-P10-0017","to_cat":"insurance"}]
touched={"TXN-P10-0017"}
includes=[]  # none
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
def mk(d):
    def cat(n): 
        m=d[(d.category==n)&d.genuine&~d.killed&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    import re
    def norm(s):
        s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',str(s).lower())
        return re.sub(r'[^a-z0-9 ]','',s).strip()
    rel={norm("Saryarka Capital Partners LLP")}
    def rp():
        m=d[d.genuine&~d.killed&(d.amount<0)&(d.date>=p0)&(d.date<=p1)&d.counterparty.map(lambda c:norm(c) in rel)]
        return float(m.amount.abs().sum())
    return dict(cat=cat,rp=rp,ext=lambda k:{}[k],abs=abs,max=max,min=min)
env=mk(df)
raw=eval(cov["formula"],{"__builtins__":{}},env)
thr=eval(cov["threshold"],{"__builtins__":{}},env)
def stat(v): return "COMPLIANT" if (v>=thr if cov["compliance_op"]==">=" else v<=thr) else "BREACH"
st=stat(raw)
print("formula:",cov["formula"])
print("revenue",env["cat"]("revenue"),"payroll",env["cat"]("payroll"),"taxes",env["cat"]("taxes"))
print("raw",raw,"thr",thr,"op",cov["compliance_op"],"status",st)
included=[t for t in df.txn_id if df.set_index("txn_id").loc[t,"category"] in ("revenue","payroll","taxes")]|set() if False else None
inc=set(df[df.category.isin(["revenue","payroll","taxes"])].txn_id)|touched
flips=[]
for t in sorted(inc):
    d2=df.copy(); d2.loc[d2.txn_id==t,"killed"]=True
    r2=eval(cov["formula"],{"__builtins__":{}},mk(d2)); s2=stat(r2)
    flips.append((t,round(r2,2),s2,s2!=st)); print(t,round(r2,2),s2,"FLIP" if s2!=st else "-")
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    def key(t): return (0 if t in touched else 1, 0 if df.set_index("txn_id").loc[t,"category"]=="revenue" else 1, -abs(df.set_index("txn_id").loc[t,"amount"]))
    ev=sorted(cands,key=key)[0]
print("evidence",ev)
print("GATES formula=YES counterfactual=YES addback=YES(no include adj) arithmetic:",round(raw,2))
