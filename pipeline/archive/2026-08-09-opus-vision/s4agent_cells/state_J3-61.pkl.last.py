
import pandas as pd, json
rows=[
("TXN-J3-0072","2025-02-28","rent",-298865.08,"USD","Ontustik Property Holdings LLP"),
("TXN-J3-0030","2025-03-12","debt_drawdown",7212928.03,"USD","Halyk Bank of Kazakhstan JSC"),
("TXN-J3-0045","2025-04-18","consulting",-250000.04,"USD","Otyrar Legal Consulting LLP"),
("TXN-J3-0031","2025-05-30","utilities",-168194.94,"USD","Ontustik Energy Supply JSC"),
("TXN-J3-0042","2025-06-24","consulting",-202521.95,"USD","Sairam Strategy Advisers LLP"),
("TXN-J3-0028","2025-07-15","opex",-6399342.83,"USD","Shymkent Mill Services LLP"),
("TXN-J3-0007","2025-08-29","revenue",9358965.30,"USD","Turan Apparel Export LLP"),
("TXN-J3-0021","2025-09-05","consulting",-217695.10,"USD","Kazyna Brand Studio LLP"),
("TXN-J3-0034","2025-10-10","insurance",-151581.27,"USD","Kazakh Property Insurers JSC"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
cov={"formula":"(cat('debt_drawdown') + ext('guarantees_total')) / (cat('revenue') - cat('opex'))",
     "compliance_op":"<=","threshold":"3.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
EXT={"guarantees_total":1743286.47}
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
# adjustments: reclass already reflected (TXN-J3-0021 category consulting). no includes.
def mk(d):
    def cat(n): 
        m=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return m.amount.abs().sum()
    def rp(): return 0.0
    def ext(k): return EXT[k]
    return cat,rp,ext
def evalf(d):
    cat,rp,ext=mk(d)
    return eval(cov["formula"],{"cat":cat,"rp":rp,"ext":ext})
def stat(v):
    return "COMPLIANT" if eval(f"{v} {cov['compliance_op']} {cov['threshold']}") else "BREACH"
raw=evalf(df); st=stat(raw)
cat,rp,ext=mk(df)
print("formula:",cov["formula"])
print("debt_drawdown",cat("debt_drawdown"),"guar",ext("guarantees_total"),"rev",cat("revenue"),"opex",cat("opex"))
print("raw",raw,"thr",cov["threshold"],"op",cov["compliance_op"],"status",st,"actual",round(raw,2))
included=[t for t in df.txn_id if df.set_index("txn_id").loc[t,"category"] in ("debt_drawdown","revenue","opex")]
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    try:
        v2=evalf(d2); s2=stat(v2)
    except ZeroDivisionError:
        v2=float('inf'); s2="BREACH"
    flips.append((t,v2,s2,s2!=st))
    print(t,v2,s2,"FLIP" if s2!=st else "-")
fl=[f for f in flips if f[3]]
ev=None
if fl:
    touched={"TXN-J3-0021"}
    fl.sort(key=lambda f:(0 if f[0] in touched else 1, 0 if df.set_index("txn_id").loc[f[0],"category"] in ("debt_drawdown",) else 1, -abs(df.set_index("txn_id").loc[f[0],"amount"])))
    ev=fl[0][0]
print("evidence",ev)
print("gates: formula YES(eval'd), counterfactual YES(",len(included),"txns), addback YES(no include adjustments), arithmetic YES")
