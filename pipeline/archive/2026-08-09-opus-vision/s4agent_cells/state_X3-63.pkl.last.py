
import pandas as pd, json
rows=[
 ("TXN-X3-0006","2025-02-18","debt_drawdown",23140662.85,"USD","Halyk Bank of Kazakhstan JSC"),
 ("TXN-X3-0069","2025-03-12","marketing",-487332.19,"USD","Astana Energy Media LLP"),
 ("TXN-X3-0021","2025-04-09","revenue",19845206.74,"USD","KEGOC Grid Settlements LLP"),
 ("TXN-X3-0040","2025-05-14","opex",-24617833.28,"USD","Ekibastuz Plant Services LLP"),
 ("TXN-X3-0058","2025-06-27","capex",-4218447.36,"USD","Turbine Overhaul Systems LLP"),
 ("TXN-X3-0034","2025-07-23","consulting",-918447.23,"USD","Ereymentau Capital Partners LLP"),
 ("TXN-X3-0082","2025-08-15","consulting",-382905.61,"USD","Bayanaul Power Trading LLP"),
 ("TXN-X3-0091","2025-09-30","capex",-2905118.72,"USD","Astana Grid Connection Works LLP"),
 ("TXN-X3-0077","2025-10-21","revenue",14332918.45,"USD","Pavlodar Industrial Offtake LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","cp"])
df["date"]=pd.to_datetime(df.date)
cov={"formula":"ext('group_capex') / (cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"2.75","applies_if":None,
     "period":["2025-01-01","2025-12-31"]}
ext_vals={"group_capex":27612904.73,"group_leverage_ratio":3.5997,"group_total_debt":118447382.61,"group_ebitda":32905118.44}
P0,P1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return re.sub(r'\s+',' ',s).strip()
related=[norm("Ereymentau Capital Partners L.L.P.")]
def make(d):
    def cat(n): 
        m=d[(d.category==n)&(d.date>=P0)&(d.date<=P1)]
        return float(m.amount.abs().sum())
    def rp():
        m=d[(d.amount<0)&(d.date>=P0)&(d.date<=P1)&(d.cp.map(norm).isin(related))]
        return float(m.amount.abs().sum())
    return cat,rp
def ext(k): return ext_vals[k]
def evaluate(d):
    cat,rp=make(d)
    env={"cat":cat,"rp":rp,"ext":ext}
    v=eval(cov["formula"],env)
    thr=eval(str(cov["threshold"]),env)
    ok = v<=thr if cov["compliance_op"]=="<=" else None
    if cov["applies_if"] and not eval(cov["applies_if"],env): ok=True
    return v,thr,("COMPLIANT" if ok else "BREACH")
raw,thr,status=evaluate(df)
cat,rp=make(df)
print("formula:",cov["formula"])
print("revenue",cat('revenue'),"opex",cat('opex'),"group_capex",ext('group_capex'))
print("raw",raw,"thr",thr,"op",cov["compliance_op"],"status",status)
# adjustments: none
print("adjustments: NONE -> addback_gate YES (vacuous)")
included=[t for t in df.txn_id if t in set(df[df.category.isin(["revenue","opex"])].txn_id)]
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    r2,_,s2=evaluate(d2)
    flips.append((t,round(r2,4),s2,s2!=status))
    print(t,round(r2,4),s2,"FLIP" if s2!=status else "")
cands=[f for f in flips if f[3]]
ev=None
if cands:
    cands.sort(key=lambda f:-abs(float(df[df.txn_id==f[0]].amount.iloc[0])))
    num=[c for c in cands if False]
    ev=cands[0][0]
print("evidence",ev,"actual",round(raw,2))
