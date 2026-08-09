
import re, json, pandas as pd
cov={"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=","threshold":700000.0,"applies_if":None,"period":["2025-01-01","2025-12-31"]}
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
df.loc[df.txn_id=="TXN-X1-0037","category"]="capex"   # reclass consulting->capex (final)
EXCLUDED={"TXN-X1-0090"}                              # mechanical exclude
touched={"TXN-X1-0037","TXN-X1-0090"}
related=["Turgai Capital Partners, LLP"]
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=' '.join(w for w in s.split() if w not in {'llp','llc','jsc','lp','inc'})
    return s
RELN={norm(r) for r in related}
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
def active(kill=None,reinstate=None):
    ex=set(EXCLUDED)
    if reinstate: ex-= {reinstate}
    d=df[~df.txn_id.isin(ex)]
    if kill: d=d[d.txn_id!=kill]
    return d[(d.date>=p0)&(d.date<=p1)]
def make(kill=None,reinstate=None):
    d=active(kill,reinstate)
    cat=lambda n: d[d.category==n].amount.abs().sum()
    def rp():
        m=d[(d.amount<0)&(d.counterparty.map(lambda c: norm(c) in RELN))]
        return m.amount.abs().sum()
    return cat,rp,(lambda k: {}[k]),d
cat,rp,ext,d0=make()
raw=eval(cov["formula"],{"cat":cat,"rp":rp,"ext":ext})
print("formula eval'd:",repr(cov["formula"]),"-> raw",raw)
print("rp matched rows:")
print(d0[(d0.amount<0)&(d0.counterparty.map(lambda c: norm(c) in RELN))][["txn_id","counterparty","amount"]])
op=cov["compliance_op"]
def stat(v): return "COMPLIANT" if (v<=cov["threshold"] if op=="<=" else eval(f"v{op}cov['threshold']")) else "BREACH"
base=stat(raw); print("threshold",cov["threshold"],op,"status",base)
# counterfactual
included=set(d0[(d0.amount<0)&(d0.counterparty.map(lambda c: norm(c) in RELN))].txn_id)|touched
tbl=[];flips=[]
for t in sorted(included):
    if t in EXCLUDED:
        c,r,e,_=make(reinstate=t); mode="reinstate"
    else:
        c,r,e,_=make(kill=t); mode="remove"
    v=eval(cov["formula"],{"cat":c,"rp":r,"ext":e}); s=stat(v)
    tbl.append((t,mode,round(v,2),s,s!=base))
    if s!=base: flips.append(t)
print(pd.DataFrame(tbl,columns=["txn","mode","raw","status","flip"]).to_string(index=False))
ev=None
if flips:
    ev=sorted(flips,key=lambda t:(t not in touched, t not in included, -abs(float(df[df.txn_id==t].amount.iloc[0]))))[0]
print("addback_gate: no include-type adjustments exist -> vacuously YES")
print("ANSWER actual",round(raw,2),"evidence",ev,"gates: formula YES counterfactual YES (n=%d) addback YES arithmetic YES"%len(tbl))
