
import pandas as pd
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
cov={"formula":"cat('consulting') / (cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"0.20","applies_if":None,"period":["2025-01-01","2025-12-31"]}
ext={"guarantees_total":1743286.47}
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
def make(d):
    def cat(n): 
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp(): return 0.0
    def e(k): return ext[k]
    return cat,rp,e
def evaluate(d):
    cat,rp,e=make(d)
    return eval(cov["formula"],{"cat":cat,"rp":rp,"ext":e})
def status(v):
    return "COMPLIANT" if eval(f"{v} {cov['compliance_op']} {cov['threshold']}") else "BREACH"
raw=evaluate(df); st=status(raw)
cat,_,_=make(df)
print("formula:",cov["formula"])
print("consulting",cat('consulting'),"revenue",cat('revenue'),"opex",cat('opex'))
print("raw",raw,"threshold",cov["threshold"],"op",cov["compliance_op"],"status",st,"actual",round(raw,2))
# counterfactual
included=[t for t in df.txn_id if df.set_index('txn_id').loc[t,'category'] in ('consulting','revenue','opex')]
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    try:
        v2=evaluate(d2); s2=status(v2)
    except ZeroDivisionError:
        v2=float('inf'); s2="BREACH"
    flips.append((t,v2,s2,s2!=st))
    print(t,round(v2,6),s2,"FLIP" if s2!=st else "")
cands=[f[0] for f in flips if f[3]]
adj_touched={"TXN-J3-0021"}
ev=None
if cands:
    ev=sorted(cands,key=lambda t:(0 if t in adj_touched else 1, 0 if df.set_index('txn_id').loc[t,'category']=='consulting' else 1, -abs(df.set_index('txn_id').loc[t,'amount'])))[0]
print("evidence",ev)
print("addback: no include-type adjustments -> gate YES (vacuous)")
