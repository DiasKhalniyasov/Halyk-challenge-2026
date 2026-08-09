
import pandas as pd, operator
cov={"formula":"(cat('taxes') + cat('interest_paid')) / cat('revenue')","compliance_op":"<=","threshold":"0.23","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[("TXN-F1-0051","2025-02-20","debt_drawdown",10862502.05,"USD","Development Bank of Kazakhstan JSC"),
("TXN-F1-0056","2025-03-24","taxes",-742113.66,"USD","State Revenue Committee Pavlodar Office"),
("TXN-F1-0016","2025-04-12","capex",-1568051.22,"USD","Ural Process Engineering LLP"),
("TXN-F1-0062","2025-06-30","opex",-4901377.85,"USD","Pavlodar Plant Services LLP"),
("TXN-F1-0063","2025-07-08","consulting",-291228.21,"USD","Irtysh Capital LLP"),
("TXN-F1-0044","2025-08-15","interest_paid",-913447.28,"USD","Development Bank of Kazakhstan JSC"),
("TXN-F1-0003","2025-08-18","capex",-410297.69,"EUR","Rheinkatalyse Anlagen GmbH"),
("TXN-F1-0032","2025-09-30","revenue",7870278.72,"USD","Kazphosphate Trading JSC")]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"]); fxrate=82638.45/76384.20
df["usd"]=[a*fxrate if c=="EUR" else a for a,c in zip(df.amount,df.currency)]
adjustments=[]; killed=set()
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
def cat(n):
    d=df[(df.category==n)&(~df.txn_id.isin(killed))&(df.date>=p0)&(df.date<=p1)]
    return d.usd.abs().sum()
def rp():
    rel=["irtysh capital"]
    d=df[(df.usd<0)&(~df.txn_id.isin(killed))]
    def norm(s):
        s=s.lower().replace('"','').replace('.','')
        for suf in [' llp',' llc',' jsc',' lp',' inc']: s=s.replace(suf,'')
        return s.strip()
    return d[d.counterparty.map(lambda c: any(r in norm(c) for r in rel))].usd.abs().sum()
def ext(k): raise KeyError(k)
env={"cat":cat,"rp":rp,"ext":ext}
def evaluate(kill):
    global killed; killed=set(kill); v=eval(cov["formula"],dict(env)); killed=set(); return v
ops={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
thr=eval(cov["threshold"],dict(env)); raw=evaluate(set())
status="COMPLIANT" if ops[cov["compliance_op"]](raw,thr) else "BREACH"
print("FORMULA EVAL'D:",cov["formula"])
print("taxes",cat("taxes"),"interest_paid",cat("interest_paid"),"revenue",cat("revenue"),"rp",rp())
print("raw",raw,"thr",thr,"op",cov["compliance_op"],"status",status)
cats=df.set_index('txn_id').category
included=[t for t in df.txn_id if f"'{cats[t]}'" in cov["formula"]]
print("included:",included)
flips=[]
for t in included:
    v2=evaluate({t}); s2="COMPLIANT" if ops[cov["compliance_op"]](v2,thr) else "BREACH"
    fl=s2!=status; flips.append((t,round(v2,6),s2,fl)); print(" CF",t,round(v2,6),s2,"FLIP" if fl else "-")
cands=[f[0] for f in flips if f[3]]
ev=sorted(cands,key=lambda t:-abs(df.set_index('txn_id').usd[t]))[0] if cands else None
print("addback: include-type adjustments =",len([a for a in adjustments if a.get('kind')=='include']),"(none -> gate YES vacuously)")
print("counterfactual coverage",len(flips),"/",len(included))
print("EVIDENCE",ev,"ACTUAL",round(raw,2),"STATUS",status)
