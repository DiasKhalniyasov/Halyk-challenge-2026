
import pandas as pd
rows=[
("TXN-H5-0064","2025-02-26","insurance",-198663.44,"USD","Kazakhinstrakh Factory Cover JSC"),
("TXN-H5-0055","2025-03-14","marketing",-205440.18,"USD","Semey Media Group LLP"),
("TXN-H5-0043","2025-04-03","rent",-842116.29,"USD","Semey Industrial Properties LLP"),
("TXN-H5-0042","2025-06-05","marketing",-132880.47,"USD","Tengri Brand Studio"),
("TXN-H5-0063","2025-06-20","opex",-3214778.36,"USD","Semey Plant Services LLP"),
("TXN-H5-0024","2025-07-02","marketing",-258905.33,"USD","Semey Capital Partners LLP"),
("TXN-H5-0050","2025-08-19","marketing",-168215.55,"USD","Irtysh Outdoor Media LLP"),
("TXN-H5-0061","2025-09-30","revenue",6903551.24,"USD","Magnum Cash & Carry JSC"),
("TXN-H5-0051","2025-11-12","utilities",-523447.81,"USD","Semey Regional Grid LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
cov={"formula":"(cat('revenue') - cat('opex')) / (cat('rent') + cat('utilities') + cat('insurance'))",
"compliance_op":">=","threshold":"2.28","applies_if":None,"period":["2025-01-01","2025-12-31"]}
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
ext={}
def mk(d):
    def cat(n): 
        m=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    def rp(): return 0.0
    return cat,rp
def compute(d):
    cat,rp=mk(d)
    return float(eval(cov["formula"],{"cat":cat,"rp":rp,"ext":lambda k:ext[k]}))
raw=compute(df); thr=float(eval(cov["threshold"]))
import operator
op=operator.ge
status="COMPLIANT" if op(raw,thr) else "BREACH"
cat,_=mk(df)
for c in ["revenue","opex","rent","utilities","insurance","marketing","consulting"]: print(c,cat(c))
print("formula:",cov["formula"],"raw",raw,"thr",thr,"op >=","status",status)
# counterfactual: included txns = those in categories used by formula
used={"revenue","opex","rent","utilities","insurance"}
flips=[]
for t in df.txn_id:
    r=df[df.txn_id==t].iloc[0]
    d2=df[df.txn_id!=t]
    try: v=compute(d2)
    except ZeroDivisionError: v=float('inf')
    s2="COMPLIANT" if v>=thr else "BREACH"
    inc=r.category in used
    flips.append((t,r.category,r.amount,inc,round(v,4),s2,s2!=status))
    print(flips[-1])
cands=[f for f in flips if f[6] and (f[3] or f[0] in ("TXN-H5-0024","TXN-H5-0042"))]
adj_ids={"TXN-H5-0024","TXN-H5-0042"}
cands.sort(key=lambda f:(f[0] not in adj_ids, -abs(f[2])))
ev=cands[0][0] if cands else None
print("addback: no include adjustments -> gate YES")
print("EVIDENCE",ev,"ACTUAL",round(raw,2),"STATUS",status)
