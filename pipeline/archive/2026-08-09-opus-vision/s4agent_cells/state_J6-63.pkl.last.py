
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
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","cp"])
df["date"]=pd.to_datetime(df["date"])
df["usd"]=df.apply(lambda r: r.amount*1.14 if r.currency=="EUR" else r.amount,axis=1)
cov={"formula":"(cat('interest_expense') + cat('rent')) / ext('group_consolidated_capex')","compliance_op":"<=","threshold":"0.05","applies_if":None}
ext_vals={"group_consolidated_capex":32053535.58}
P0,P1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
adjustments=[]
def cat(n,excl=None):
    d=df[(df.category==n)&(df.date>=P0)&(df.date<=P1)]
    if excl: d=d[d.txn_id!=excl]
    return float(d.usd.abs().sum())
def rp(excl=None): return 0.0
def ext(k): return ext_vals[k]
def evaluate(excl=None):
    return eval(cov["formula"],{"cat":lambda n:cat(n,excl=excl),"rp":rp,"ext":ext})
thr=eval(cov["threshold"],{})
raw=evaluate()
def status_of(v): return "COMPLIANT" if v<=thr else "BREACH"
st=status_of(raw)
print("formula eval'd:",cov["formula"])
print("interest",cat("interest_expense"),"rent",cat("rent"),"ext",ext("group_consolidated_capex"))
print("raw",raw,"thr",thr,"op <=","status",st,"actual",round(raw,2))
idx=df.set_index('txn_id')
included=[t for t in df.txn_id if idx.loc[t,'category'] in ('interest_expense','rent')]
flips=[]
for t in included:
    v=evaluate(excl=t); s=status_of(v); flips.append((t,v,s,s!=st)); print("CF",t,round(v,6),s,"FLIP" if s!=st else "no")
cands=[f for f in flips if f[3]]
ev=sorted(cands,key=lambda f:-abs(idx.loc[f[0],'usd']))[0][0] if cands else None
print("addback: no include adjustments (none exist) -> YES")
print("counterfactual covered",len(included),"of",len(included))
print("EVIDENCE",ev)
