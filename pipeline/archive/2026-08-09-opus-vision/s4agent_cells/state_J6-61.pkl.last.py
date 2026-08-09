
import pandas as pd
rows=[
("TXN-J6-0026","2025-02-14","rent",-412648.46,"USD","Atyrau Industrial Estates LLP"),
("TXN-J6-0049","2025-03-19","revenue_q1",3112159.46,"USD","Zhaik Transport Operator JSC"),
("TXN-J6-0017","2025-04-22","capex",-2551757.64,"USD","Kazakh Industrial Systems LLP"),
("TXN-J6-0060","2025-06-24","revenue_q2",3108935.22,"USD","Zhaik Transport Operator JSC"),
("TXN-J6-0018","2025-07-03","other",-9039554.71,"USD","Atyrau Pipeline Services LLP"),
("TXN-J6-0009","2025-08-27","revenue_q3",2725137.37,"EUR","Danube Transit Energy GmbH"),
("TXN-J6-0002","2025-09-12","interest_expense",-1128378.65,"USD","Halyk Bank of Kazakhstan JSC"),
("TXN-J6-0028","2025-11-18","revenue_q4",3298311.19,"USD","Zhaik Transport Operator JSC"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
df["usd"]=df.apply(lambda r: r.amount*(1.14 if r.currency=="EUR" else 1.0),axis=1)
cov={"formula":"abs(ext('group_consolidated_capex') - cat('capex'))","compliance_op":"<=","threshold":"20000000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
ext_vals={"group_consolidated_capex":32053535.58}
p0,p1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
adjustments=[]
def make(active):
    d=df[df.txn_id.isin(active)]
    def cat(n): 
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.usd.abs().sum())
    def rp(): return 0.0
    def ext(k): return ext_vals[k]
    return cat,rp,ext
def evaluate(active):
    cat,rp,ext=make(active)
    val=eval(cov["formula"],{"abs":abs,"cat":cat,"rp":rp,"ext":ext})
    ok = val<=float(eval(cov["threshold"],{"abs":abs,"cat":cat,"rp":rp,"ext":ext}))
    return val,("COMPLIANT" if ok else "BREACH")
all_ids=set(df.txn_id)
raw,status=evaluate(all_ids)
print("formula:",cov["formula"])
print("capex sum:",make(all_ids)[0]("capex"),"ext:",ext_vals)
print("raw:",raw,"threshold:",cov["threshold"],"op<=","status:",status)
included=[t for t in df.txn_id if df[df.txn_id==t].category.iloc[0]=="capex"]
flips=[]
for t in df.txn_id:
    v,s=evaluate(all_ids-{t})
    flips.append((t,v,s,s!=status))
    print(t,round(v,2),s,"FLIP" if s!=status else "")
cands=[f for f in flips if f[3]]
ev=None
if cands:
    ev=max(cands,key=lambda f: abs(df[df.txn_id==f[0]].usd.iloc[0]))[0]
print("evidence:",ev,"actual:",round(raw,2))
print("addback: no include adjustments -> gate YES")
