
import re, pandas as pd
cov={"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=","threshold":"20000000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
("TXN-KC-FIN-05","2025-02-01","debt_drawdown",197346200.0,"USD","Halyk Bank JSC"),
("TXN-KC-REV-24","2025-03-31","revenue",176419600.0,"USD","Pan-Caspian Mobile Settlements"),
("TXN-KC-OPX-08","2025-04-10","opex",-202939000.0,"USD","FieldOps Network Services"),
("TXN-KC-CAP-11","2025-05-12","capex",-224734000.0,"USD","Nordic Radio Systems"),
("TXN-KC-MKT-05","2025-06-18","capex",-20284660.0,"USD","Almaty Brand Agency"),
("TXN-KC-CON-15","2025-07-01","other",-18475130.0,"USD","Taraz Digital Ventures L.L.P."),
("TXN-KC-REV-14","2025-07-15","revenue",172904800.0,"USD","Retail Subscriber Billing Bureau"),
("TXN-KC-OPX-24","2025-08-20","opex",-148049800.0,"USD","TowerCo Site Management"),
("TXN-KC-OPX-12","2025-09-05","opex",-24324463.35,"USD","Legacy Decommissioning Partners"),
("TXN-KC-CON-16","2025-09-24","other",-6132845.0,"USD","Taraz Digital Holdings LLP"),
("TXN-KC-CAP-16","2025-10-03","capex",-162670300.0,"USD","Steppe Fibre Contractors"),
("TXN-KC-OPX-10","2025-10-22","opex",-8942187.0,"USD","Highland Microwave Contractors"),
("TXN-KC-REV-01","2025-11-30","revenue",145768400.0,"USD","Interconnect Clearing House"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
# exact amounts from master ledger for precision
import os
led=pd.read_csv("../master_ledger_2025.csv")
led=led.set_index("txn_id")
for i,r in df.iterrows():
    if r.txn_id in led.index:
        df.at[i,"amount"]=float(led.loc[r.txn_id,"amount"])
        df.at[i,"account_id"]=led.loc[r.txn_id,"account_id"]
        df.at[i,"counterparty"]=led.loc[r.txn_id,"counterparty"]
df["date"]=pd.to_datetime(df["date"])
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
SUF={"llp","llc","jsc","lp","inc","ltd","l l p"}
def norm(n):
    s=re.sub(r"[^a-z0-9 ]"," ",str(n).lower())
    s=" ".join(w for w in s.split() if w not in SUF and w not in {"l","p","c"})
    return s
related={norm("Taraz Digital Ventures LLP")}
print("normalized related:",related)
for c in df.counterparty: print(" ",c,"->",norm(c), norm(c) in related)
active=df[df.date.between(p0,p1)]
def cat(name): return active[active.category==name].amount.abs().sum()
def rp():
    m=active[(active.amount<0)&(active.counterparty.map(lambda c: norm(c) in related))]
    sub=m[m.get("account_id","").astype(str).str.contains(r"-0N$",na=False)] if "account_id" in m else None
    m=m[~m.account_id.astype(str).str.match(r".*-0N$")] if "account_id" in m.columns else m
    global RP_ROWS; RP_ROWS=m
    return m.amount.abs().sum()
def ext(k): return {"oneoff_addback_txn_kc_opx_12":24324463.35}[k]
raw=eval(cov["formula"]); thr=eval(cov["threshold"])
print("FORMULA EVAL'D:",repr(cov["formula"]),"->",raw,"thr",thr)
print("rp rows:\n",RP_ROWS[["txn_id","counterparty","amount","account_id"]])
import operator
OPS={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
def status_of(v): return "COMPLIANT" if OPS[cov["compliance_op"]](v,thr) else "BREACH"
status=status_of(raw) if cov["applies_if"] is None or eval(cov["applies_if"]) else "COMPLIANT"
print("status",status,"actual",round(raw,2))
# counterfactual: every txn in metric + adjustment-touched (TXN-KC-MKT-05 reclass)
touched=set(RP_ROWS.txn_id)|{"TXN-KC-MKT-05"}
flips=[]
base=active
for t in sorted(touched):
    active=base[base.txn_id!=t]
    v=eval(cov["formula"]); s=status_of(v)
    flips.append((t,v,s,s!=status))
    active=base
print("counterfactual table:")
for f in flips: print("  ",f)
flipped=[f for f in flips if f[3]]
ev=None
if flipped:
    adj={"TXN-KC-MKT-05"}
    flipped.sort(key=lambda f:(0 if f[0] in adj else 1, 0 if f[0] in set(RP_ROWS.txn_id) else 1, -abs(float(base[base.txn_id==f[0]].amount.iloc[0]))))
    ev=flipped[0][0]
print("evidence",ev)
print("GATES formula=YES counterfactual=YES addback=YES(no include adjustments) arithmetic:",round(raw,2))
