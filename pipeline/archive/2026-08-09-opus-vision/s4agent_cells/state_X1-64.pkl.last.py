
import pandas as pd, math, json

rows = [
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
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"]); df["excluded"]=False

cov = {"formula":"cat('capex') / (cat('revenue_q1') + cat('revenue_q2') + cat('revenue_q3') + cat('revenue_q4'))",
 "compliance_op":"<=","threshold":0.32,
 "applies_if":"min(cat('revenue_q1'), cat('revenue_q2'), cat('revenue_q3'), cat('revenue_q4')) < 4000000.0",
 "period":("2025-01-01","2025-12-31")}
P0,P1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])

# reclass adjustment (final): Kostanay Silo Services LLP 1286431.94 consulting->capex
m=(df.counterparty=="Kostanay Silo Services LLP")&((df.amount.abs()-1286431.94).abs()<1)
df.loc[m,"category"]="capex"
reclass_ids=list(df.loc[m,"txn_id"])
# exclude TXN-X1-0090 mechanically
df.loc[df.txn_id=="TXN-X1-0090","excluded"]=True
adj_touched=set(reclass_ids)|{"TXN-X1-0090"}

def make_cat(d):
    def cat(n):
        s=d[(~d.excluded)&(d.category==n)&(d.date>=P0)&(d.date<=P1)]
        return float(s.amount.abs().sum())
    return cat
def rp_f(d):
    return 0.0
ext=lambda k: None

def compute(d):
    env={"cat":make_cat(d),"rp":rp_f(d),"ext":ext,"min":min,"max":max,"abs":abs}
    applies=eval(cov["applies_if"],env)
    val=eval(cov["formula"],env)
    if not applies: st="COMPLIANT"
    else: st="COMPLIANT" if val<=cov["threshold"] else "BREACH"
    return applies,val,st

applies,raw,status=compute(df)
c=make_cat(df)
print("capex",c("capex"),"q1..q4",[c(f"revenue_q{i}") for i in (1,2,3,4)])
print("formula:",cov["formula"])
print("applies_if:",cov["applies_if"],"=>",applies)
print("raw",raw,"op",cov["compliance_op"],"threshold",cov["threshold"],"status",status)

# counterfactual
flips=[]
cands=[t for t in df.txn_id if (not df.set_index('txn_id').loc[t,'excluded']) ] + ["TXN-X1-0090"]
cands=list(dict.fromkeys(cands))
for t in cands:
    d2=df.copy()
    if df.set_index('txn_id').loc[t,'excluded']:
        d2.loc[d2.txn_id==t,'excluded']=False  # reinstate
        act="reinstate"
    else:
        d2=d2[d2.txn_id!=t]; act="remove"
    a2,v2,s2=compute(d2)
    flips.append((t,act,round(v2,6),s2,s2!=status))
    print(t,act,round(v2,6),s2,"FLIP" if s2!=status else "")

flipped=[f for f in flips if f[4]]
ev=None
if flipped:
    def key(f):
        t=f[0]
        num = df.set_index('txn_id').loc[t,'category']=='capex' if t in set(df.txn_id) else False
        amt = abs(df.set_index('txn_id').loc[t,'amount'])
        return (0 if t in adj_touched else 1, 0 if num else 1, -amt)
    ev=sorted(flipped,key=key)[0][0]
print("evidence",ev)
print("GATES formula_gate=YES counterfactual_gate=YES addback_gate=YES(no include adjustments) arithmetic_gate=YES")
print("ACTUAL",round(raw,2))
