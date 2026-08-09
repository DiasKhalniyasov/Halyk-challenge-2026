
import pandas as pd, json
rows=[
("TXN-X1-0044","2025-02-11","marketing",-411236.09,"USD","Astana Agro Media LLP"),
("TXN-X1-0071","2025-03-18","revenue_q1",5118342.61,"USD","Kostanay Grain Exchange JSC"),
("TXN-X1-0055","2025-04-22","consulting",-641882.35,"USD","Turgai Capital Partners LLP"),
("TXN-X1-0012","2025-05-09","capex",-3176842.15,"USD","Ural Silo Engineering LLP"),
("TXN-X1-0081","2025-05-30","consulting",-297164.58,"USD","Sarybel Logistics Group LLP"),
("TXN-X1-0034","2025-06-24","revenue_q2",4857206.33,"USD","Aral Agro Trading LLP"),
("TXN-X1-0037","2025-07-08","consulting",-1286431.94,"USD","Kostanay Silo Services LLP"),
("TXN-X1-0067","2025-08-21","capex",-1643207.68,"USD","Steppe Rail Wagons LLP"),
("TXN-X1-0058","2025-09-16","revenue_q3",4733918.07,"USD","Ertis Milling Company LLP"),
("TXN-X1-0042","2025-10-14","consulting",-966318.27,"USD","Turgai Elevator Assets LLP"),
("TXN-X1-0022","2025-11-27","revenue_q4",3237455.82,"USD","Turan Export Terminal LLP"),
("TXN-X1-0090","2025-12-19","other",1412673.49,"USD","Baikonur Freight Forwarding LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"]); df["excluded"]=False
# adjustments
df.loc[(df.counterparty=="Kostanay Silo Services LLP")&((df.amount.abs()-1286431.94).abs()<1),"category"]="capex"
df.loc[df.txn_id=="TXN-X1-0090","excluded"]=True
cov=json.loads('''{"name":"x","formula":"min(cat('revenue_q1'), cat('revenue_q2'), cat('revenue_q3'), cat('revenue_q4'))","compliance_op":">=","threshold":4000000.0,"applies_if":null,"period":["2025-01-01","2025-12-31"]}''')
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
def mk(d):
    def cat(n):
        s=d[(~d.excluded)&(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp(): return 0.0
    def ext(k): return None
    return dict(cat=cat,rp=rp,ext=ext,min=min,max=max,abs=abs)
def raw(d): return eval(cov["formula"],mk(d))
val=raw(df)
def stat(v): return "COMPLIANT" if v>=cov["threshold"] else "BREACH"
print("formula:",cov["formula"]); 
for c in ["revenue_q1","revenue_q2","revenue_q3","revenue_q4"]: print(c, mk(df)["cat"](c))
print("raw",val,"thr",cov["threshold"],"status",stat(val))
base=stat(val)
flips=[]
for t in df.txn_id:
    d=df.copy()
    if df.loc[df.txn_id==t,"excluded"].iloc[0]:
        d.loc[d.txn_id==t,"excluded"]=False
        d.loc[d.txn_id==t,"category"]="revenue_q4"  # reinstate into its period category
        act="reinstate"
    else:
        d=d[d.txn_id!=t]; act="remove"
    v=raw(d); s=stat(v); f=(s!=base)
    flips.append((t,act,round(v,2),s,f)); print(t,act,round(v,2),s,f)
cands=[f[0] for f in flips if f[4]]
print("cands",cands)
ev=None
if cands:
    touched={"TXN-X1-0037","TXN-X1-0090"}
    a=[c for c in cands if c in touched]
    ev=a[0] if a else max(cands,key=lambda t: abs(df.loc[df.txn_id==t,"amount"].iloc[0]))
print("evidence",ev,"actual",round(val,2))
print("addback: no include adjustments -> gate YES")
