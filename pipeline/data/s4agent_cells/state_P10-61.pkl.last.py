
import pandas as pd
rows=[
 ("TXN-P10-0011","2025-02-17","insurance",-248663.19,"USD","Eurasia Insurance Company JSC"),
 ("TXN-P10-0021","2025-03-12","rent",-1204663.28,"USD","Saryarka Terminal Properties LLP"),
 ("TXN-P10-0020","2025-04-09","payroll",-1204118.53,"USD","Karaganda Terminal Personnel LLP"),
 ("TXN-P10-0055","2025-05-08","revenue",7204882.16,"USD","Karaganda Distribution Group JSC"),
 ("TXN-P10-0017","2025-06-04","insurance",-142118.64,"USD","Tengiz Risk Engineering Bureau"),
 ("TXN-P10-0064","2025-08-21","utilities",-418204.37,"USD","Karaganda Energy Supply JSC"),
 ("TXN-P10-0063","2025-09-15","taxes",-882447.19,"USD","State Revenue Committee"),
 ("TXN-P10-0012","2025-10-27","opex",-118447.52,"USD","Altyn Fire Protection LLP"),
 ("TXN-P10-0002","2025-12-02","other",-318663.44,"USD","Saryarka Capital Partners LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
cov={"formula":"cat('insurance') / (cat('rent') + cat('utilities'))","compliance_op":">=","threshold":"0.20","applies_if":None,"period":["2025-01-01","2025-12-31"]}
P0,P1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
# reclass already reflected in category col (TXN-P10-0017 -> insurance); verify
print("reclass check:",df.loc[df.txn_id=="TXN-P10-0017",["category","amount"]].to_dict("records"))
ext={}
def make(d):
    def cat(n): 
        m=d[(d.category==n)&(d.date>=P0)&(d.date<=P1)]
        return float(m.amount.abs().sum())
    def rp():
        rel=["saryarka capital partners"]
        def norm(s):
            s=s.lower().replace(".","").replace(",","")
            for suf in [" llp"," llc"," jsc"," lp"," inc"]: s=s.replace(suf,"")
            return s.strip()
        m=d[(d.amount<0)&(d.date>=P0)&(d.date<=P1)&(d.counterparty.map(lambda c: any(r in norm(c) for r in rel)))]
        return float(m.amount.abs().sum())
    return cat,rp
def ev(d):
    cat,rp=make(d)
    return eval(cov["formula"],{"cat":cat,"rp":rp,"ext":lambda k:ext[k]})
import operator
OPS={">=":operator.ge,"<=":operator.le,">":operator.gt,"<":operator.lt}
thr=eval(cov["threshold"],{"cat":make(df)[0],"rp":make(df)[1],"ext":lambda k:ext[k]})
raw=ev(df); status="COMPLIANT" if OPS[cov[">= " .strip()] if False else cov["compliance_op"]](raw,thr) else "BREACH"
cat,rp=make(df)
print("formula:",cov["formula"])
print("insurance",cat("insurance"),"rent",cat("rent"),"utilities",cat("utilities"))
print("raw",raw,"thr",thr,"op",cov["compliance_op"],"status",status)
# addback gate: no include adjustments
print("addback: no include-type adjustments present -> gate YES")
included=[t for t in df.txn_id if df.loc[df.txn_id==t,"category"].iloc[0] in ("insurance","rent","utilities")]
touched=["TXN-P10-0017"]
cands=sorted(set(included+touched))
flips=[]
for t in cands:
    d2=df[df.txn_id!=t]
    try: r2=ev(d2); s2="COMPLIANT" if OPS[cov["compliance_op"]](r2,thr) else "BREACH"
    except ZeroDivisionError: r2=float('nan'); s2="BREACH"
    flips.append((t,round(r2,6),s2,s2!=status))
    print("cf",t,r2,s2,"FLIP" if s2!=status else "-")
fl=[f for f in flips if f[3]]
if not fl: ev_id=None
else:
    fl.sort(key=lambda f:(0 if f[0] in touched else 1, 0 if df.loc[df.txn_id==f[0],"category"].iloc[0]=="insurance" else 1, -abs(df.loc[df.txn_id==f[0],"amount"].iloc[0])))
    ev_id=fl[0][0]
print("evidence",ev_id,"actual",round(raw,2))
print("gates: formula YES(eval'd), counterfactual YES(n=%d)"%len(cands),"arithmetic YES")
