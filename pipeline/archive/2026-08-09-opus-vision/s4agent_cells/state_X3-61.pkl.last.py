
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
df["date"]=pd.to_datetime(df["date"]); df["genuine"]=True; df["alive"]=True
cov={"formula":"cat('marketing')","compliance_op":"<=","threshold":"700000.0","applies_if":None,
     "period":["2025-01-01","2025-12-31"]}
ext={"group_capex":27612904.73,"group_leverage_ratio":3.5997,"group_total_debt":118447382.61,"group_ebitda":32905118.44}
adjustments=[]
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=' '.join(w for w in s.split() if w not in {'llp','llc','jsc','lp','inc','l','p'})
    return s
related={norm("Ereymentau Capital Partners L.L.P.")}
def cat(name,d=None):
    d=df if d is None else d
    m=d[(d.alive)&(d.genuine)&(d.category==name)&(d.date>=p0)&(d.date<=p1)]
    return float(m.amount.abs().sum())
def rp(d=None):
    d=df if d is None else d
    m=d[(d.alive)&(d.genuine)&(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(lambda c:norm(c) in related))]
    return float(m.amount.abs().sum())
def E(k): return ext[k]
env={"cat":lambda n:cat(n),"rp":rp,"ext":E}
raw=eval(cov["formula"],env)
thr=eval(str(cov["threshold"]),env)
def status_of(v):
    return "COMPLIANT" if eval(f"{v} {cov['compliance_op']} {thr}") else "BREACH"
st=status_of(raw)
print("formula:",cov["formula"],"raw:",raw,"thr:",thr,"op:",cov["compliance_op"],"status:",st)
# counterfactual
included=df[(df.alive)&(df.genuine)&(df.category=="marketing")&(df.date>=p0)&(df.date<=p1)].txn_id.tolist()
flips=[]
for t in included:
    d2=df.copy(); d2.loc[d2.txn_id==t,"alive"]=False
    env2={"cat":lambda n,d=d2:cat(n,d),"rp":lambda d=d2:rp(d),"ext":E}
    r2=eval(cov["formula"],env2); s2=status_of(r2)
    flips.append((t,r2,s2,s2!=st)); print(t,r2,s2,s2!=st)
ev=None
cands=[f for f in flips if f[3]]
if cands:
    cands.sort(key=lambda f:-abs(float(df.loc[df.txn_id==f[0],"amount"].iloc[0])))
    ev=cands[0][0]
print("evidence:",ev)
print("gates: formula YES(evaluated), cf ran over",len(included),"txns, addback: no include adjustments, actual:",round(raw,2))
