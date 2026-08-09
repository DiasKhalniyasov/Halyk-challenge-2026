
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
cov={"formula":"cat('rent') + cat('utilities') + cat('insurance')","compliance_op":"<=","threshold":"700000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
ext_vals={"guarantees_total":1743286.47}
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
# adjustments: reclass Kazyna 217695.10 marketing->consulting (already consulting in data)
killed=set()
def mk(d):
    def cat(n): 
        s=d[(d.category==n)&(~d.txn_id.isin(killed))&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp(): return 0.0
    def ext(k): return ext_vals[k]
    return cat,rp,ext
def compute(d):
    cat,rp,ext=mk(d)
    return eval(cov["formula"],{"cat":cat,"rp":rp,"ext":ext})
raw=compute(df)
thr=eval(cov["threshold"],{"cat":mk(df)[0],"rp":mk(df)[1],"ext":mk(df)[2]})
import operator
op=operator.le
status="COMPLIANT" if op(raw,thr) else "BREACH"
print("formula:",cov["formula"]);print("raw",raw,"thr",thr,"status",status)
incl=df[df.category.isin(["rent","utilities","insurance"])].txn_id.tolist()+["TXN-J3-0021"]
flips=[]
for t in incl:
    d2=df[df.txn_id!=t]
    r2=compute(d2); s2="COMPLIANT" if op(r2,thr) else "BREACH"
    flips.append((t,r2,s2,s2!=status)); print(t,round(r2,2),s2,s2!=status)
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    def key(t): return (0 if t=="TXN-J3-0021" else 1, -abs(float(df[df.txn_id==t].amount.iloc[0])))
    ev=sorted(cands,key=key)[0]
print("evidence",ev,"actual",round(raw,2))
print("addback: no include adjustments -> gate YES")
