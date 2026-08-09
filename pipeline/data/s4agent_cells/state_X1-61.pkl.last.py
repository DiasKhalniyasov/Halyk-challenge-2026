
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
df["date"]=pd.to_datetime(df["date"])
# adjustments
# reclass: Kostanay Silo Services LLP 1286431.94 consulting->capex
df.loc[df.txn_id=="TXN-X1-0037","category"]="capex"
excluded={"TXN-X1-0090"}
cov=json.load(open("data/dossiers/X1.json")) if False else None
cov={"formula":"cat('marketing')","compliance_op":"<=","threshold":600000.0,"applies_if":None,"period":["2025-01-01","2025-12-31"]}
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
def make(d,exc):
    def cat(n): 
        s=d[(d.category==n)&(~d.txn_id.isin(exc))&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    related=["Turgai Capital Partners, LLP"]
    import re
    def norm(x):
        x=re.sub(r'[^a-z0-9 ]','',x.lower())
        return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',x).strip()
    rel={norm(r) for r in related}
    def rp():
        s=d[(d.amount<0)&(~d.txn_id.isin(exc))&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(lambda c:norm(c) in rel))]
        return float(s.amount.abs().sum())
    return cat,rp,(lambda k: {}[k])
cat,rp,ext=make(df,excluded)
raw=eval(cov["formula"],{"cat":cat,"rp":rp,"ext":ext})
def status_of(v): return "BREACH" if not (v<=cov["threshold"]) else "COMPLIANT"
st=status_of(raw)
print("formula:",cov["formula"],"raw:",raw,"thr:",cov["threshold"],"op:",cov["compliance_op"],"status:",st)
# counterfactual
included=list(df[(df.category=="marketing")&(~df.txn_id.isin(excluded))].txn_id)
touched=["TXN-X1-0037","TXN-X1-0090"]
cands=sorted(set(included+touched))
flips=[]
for t in cands:
    if t in excluded:
        e2=excluded-{t}; d2=df
    else:
        e2=excluded|{t}; d2=df
    c2,r2,x2=make(d2,e2)
    v2=eval(cov["formula"],{"cat":c2,"rp":r2,"ext":x2})
    flips.append((t,v2,status_of(v2),status_of(v2)!=st))
for f in flips: print(f)
fl=[f[0] for f in flips if f[3]]
ev=None
if fl:
    ev=sorted(fl,key=lambda t:(0 if t in touched else 1, 0 if t in included else 1, -abs(float(df[df.txn_id==t].amount.iloc[0]))))[0]
print("evidence:",ev,"actual:",round(raw,2))
print("addback: no include-type adjustments -> gate YES")
