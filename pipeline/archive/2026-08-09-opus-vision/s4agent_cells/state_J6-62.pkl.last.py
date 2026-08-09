
import pandas as pd
rows=[("TXN-J6-0026","2025-02-14","rent",-412648.46,"USD"),
("TXN-J6-0049","2025-03-19","revenue_q1",3112159.46,"USD"),
("TXN-J6-0017","2025-04-22","capex",-2551757.64,"USD"),
("TXN-J6-0060","2025-06-24","revenue_q2",3108935.22,"USD"),
("TXN-J6-0018","2025-07-03","other",-9039554.71,"USD"),
("TXN-J6-0009","2025-08-27","revenue_q3",2725137.37,"EUR"),
("TXN-J6-0002","2025-09-12","interest_expense",-1128378.65,"USD"),
("TXN-J6-0028","2025-11-18","revenue_q4",3298311.19,"USD")]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency"])
df["date"]=pd.to_datetime(df["date"])
df["usd"]=[r.amount*1.14 if r.currency=="EUR" else r.amount for r in df.itertuples()]
cov={"formula":"min(cat('revenue_q1'), cat('revenue_q2'), cat('revenue_q3'), cat('revenue_q4'))","compliance_op":">=","threshold":"3000000.0","applies_if":None}
p0,p1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
ext={"group_consolidated_capex":32053535.58}
def make(d):
    def cat(n): return float(d[(d.category==n)&(d.date>=p0)&(d.date<=p1)].usd.abs().sum())
    return {"cat":cat,"rp":lambda:0.0,"ext":lambda k:ext[k],"min":min,"max":max,"abs":abs}
def raw(d): return float(eval(cov["formula"],make(d)))
def status(v): return "COMPLIANT" if eval(f"{float(v)!r} {cov['compliance_op']} {cov['threshold']}") else "BREACH"
val=raw(df); st=status(val)
print("formula:",cov["formula"])
for q in ["revenue_q1","revenue_q2","revenue_q3","revenue_q4"]: print(q, round(make(df)["cat"](q),2))
print("raw",val,"thr",cov["threshold"],cov["compliance_op"],"status",st)
flips=[]
for t in df.txn_id:
    v2=raw(df[df.txn_id!=t]); s2=status(v2); f=s2!=st; flips.append((t,v2,s2,f))
    print(t,round(v2,2),s2,"FLIP" if f else "")
c=[f for f in flips if f[3]]
ev=sorted(c,key=lambda f:-abs(float(df[df.txn_id==f[0]].usd.iloc[0])))[0][0] if c else None
print("adjustments: none -> addback gate YES; counterfactual over all",len(df),"txns")
print("EVIDENCE",ev,"ACTUAL",round(val,2),"STATUS",st)
