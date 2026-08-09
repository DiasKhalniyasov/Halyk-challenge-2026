
import pandas as pd, math, json
FX=2307111.34/2143386.00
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
df["usd"]=df.apply(lambda r: r.amount*FX if r.currency=="EUR" else r.amount,axis=1)
cov={"formula":"cat('capex')","compliance_op":"<=","threshold":"5050000.0",
"applies_if":"(cat('debt_drawdown') / (cat('revenue') - cat('opex') + ext('one_off_decommissioning_addback'))) > 2.40",
"period":["2025-01-01","2025-12-31"]}
ext_vals={"one_off_decommissioning_addback":2341668.72}
adjustments=[]
P0,P1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
related=["Aktobe Capital Advisers LLP","Ilek Trading House LLP"]
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]','',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|gmbh)\b','',s)
    return ' '.join(s.split())
RN={norm(x) for x in related}
def mk(d):
    def cat(n):
        m=d[(d.category==n)&(pd.to_datetime(d.date).between(P0,P1))]
        return m.usd.abs().sum()
    def rp():
        m=d[(d.usd<0)&(d.counterparty.map(lambda c: norm(c) in RN))&(pd.to_datetime(d.date).between(P0,P1))]
        return m.usd.abs().sum()
    return cat,rp
def ext(k): return ext_vals[k]
def evaluate(d):
    cat,rp=mk(d)
    env={"cat":cat,"rp":rp,"ext":ext}
    val=eval(cov["formula"],env)
    app=eval(cov["applies_if"],env)
    thr=float(eval(cov["threshold"],env))
    if not app: st="COMPLIANT"
    else: st="COMPLIANT" if eval(f"val {cov['compliance_op']} thr",{"val":val,"thr":thr}) else "BREACH"
    return val,thr,app,st
val,thr,app,st=evaluate(df)
cat,rp=mk(df)
print("formula:",cov["formula"],"applies_if:",cov["applies_if"])
print("capex",cat('capex'),"debt",cat('debt_drawdown'),"rev",cat('revenue'),"opex",cat('opex'))
print("ratio",cat('debt_drawdown')/(cat('revenue')-cat('opex')+ext('one_off_decommissioning_addback')))
print("raw",val,"thr",thr,"applies",app,"status",st)
included=df[(df.category.isin(["capex","debt_drawdown","revenue","opex"]))].txn_id.tolist()
flips=[]
for t in included:
    v2,_,_,s2=evaluate(df[df.txn_id!=t])
    flips.append((t,round(v2,2),s2,s2!=st))
    print("CF",t,round(v2,2),s2,s2!=st)
cands=[f for f in flips if f[3]]
ev=None
if cands:
    num=set(df[df.category=="capex"].txn_id)
    cands.sort(key=lambda f:(0 if f[0] in num else 1, -abs(df[df.txn_id==f[0]].usd.abs().iloc[0])))
    ev=cands[0][0]
print("evidence",ev)
print("GATES formula_gate YES; counterfactual over",len(included),"txns; addback: no include adjustments -> YES; actual",round(val,2))
