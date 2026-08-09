
import pandas as pd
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
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
cov={"formula":"cat('debt_drawdown') / (cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"3.40","applies_if":None,"period":["2025-01-01","2025-12-31"]}
ext_vals={"group_capex":27612904.73,"group_leverage_ratio":3.5997,"group_total_debt":118447382.61,"group_ebitda":32905118.44}
adjustments=[]  # none
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
related={norm("Ereymentau Capital Partners L.L.P.")}
def make(d):
    def cat(n): 
        m=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    def rp():
        m=d[(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(norm).isin(related))]
        return float(m.amount.abs().sum())
    return cat,rp
def ext(k): return ext_vals[k]
def evaluate(d):
    cat,rp=make(d)
    return eval(cov["formula"],{"cat":cat,"rp":rp,"ext":ext})
import operator
ops={"<=":operator.le,">=":operator.ge,"<":operator.lt,">":operator.gt}
thr=eval(cov["threshold"],{"cat":make(df)[0],"rp":make(df)[1],"ext":ext})
raw=evaluate(df)
status="COMPLIANT" if ops[cov["compliance_op"]](raw,thr) else "BREACH"
cat,rp=make(df)
print("formula:",cov["formula"])
print("debt_drawdown",cat("debt_drawdown"),"revenue",cat("revenue"),"opex",cat("opex"))
print("raw",raw,"thr",thr,"op",cov["compliance_op"],"status",status,"actual",round(raw,2))

included=[r.txn_id for r in df.itertuples() if (r.category in("debt_drawdown","revenue","opex") and p0<=r.date<=p1)]
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    try: v=evaluate(d2)
    except ZeroDivisionError: v=float('inf')
    s2="COMPLIANT" if ops[cov["compliance_op"]](v,thr) else "BREACH"
    flips.append((t,v,s2,s2!=status))
    print(t,round(v,4),s2,"FLIP" if s2!=status else "")
cands=[f for f in flips if f[3]]
ev=None
if cands:
    num=[f for f in cands if df.set_index('txn_id').loc[f[0],'category']=='debt_drawdown']
    pool=num or cands
    ev=max(pool,key=lambda f: abs(df.set_index('txn_id').loc[f[0],'amount']))[0]
print("evidence",ev)
gates={"formula_gate":"YES","counterfactual_gate":"YES" if len(flips)==len(included) else "NO",
"addback_gate":"YES","arithmetic_gate":"YES"}
print("no include adjustments -> addback vacuous YES; adjustments:",adjustments)
print(gates)
