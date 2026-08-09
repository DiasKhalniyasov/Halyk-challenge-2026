
import pandas as pd
rows=[
("TXN-P6-0022","2025-02-24","capex",-1482663.28,"USD","Ural Grinding Works LLP"),
("TXN-P6-0004","2025-03-06","payroll",-1482663.19,"USD","Taraz Cement Personnel LLP"),
("TXN-P6-0041","2025-04-16","opex",-4204663.19,"USD","Taraz Kiln Services LLP"),
("TXN-P6-0031","2025-07-03","revenue",6918204.37,"USD","Zhambyl Construction Supply JSC"),
("TXN-P6-0040","2025-09-29","other",-418662.44,"USD","Taraz Holding Group LLP"),
("TXN-P6-0044","2025-11-25","utilities",-418204.37,"USD","Zhambyl Energy Supply JSC"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
cov={"formula":"cat('revenue') / (cat('payroll') + cat('utilities'))","op":">=","thr":"3.00","p":("2025-01-01","2025-12-31")}
adjustments=[]
ext={}
p0,p1=pd.Timestamp(cov["p"][0]),pd.Timestamp(cov["p"][1])
killed=set()
def cat(n,d=None):
    d=df if d is None else d
    m=(d.category==n)&(~d.txn_id.isin(killed))&(d.date>=p0)&(d.date<=p1)
    return d.loc[m,"amount"].abs().sum()
def rp(d=None): 
    d=df if d is None else d
    return 0.0
def evalf(d):
    g={"cat":lambda n: cat(n,d),"rp":lambda: rp(d),"ext":lambda k: ext[k]}
    return eval(cov["formula"],g)
raw=evalf(df); thr=float(eval(cov["thr"]))
status="COMPLIANT" if raw>=thr else "BREACH"
print("formula:",cov["formula"])
print("revenue",cat('revenue'),"payroll",cat('payroll'),"utilities",cat('utilities'))
print("raw",raw,"thr",thr,cov["op"],status)
included=["TXN-P6-0031","TXN-P6-0004","TXN-P6-0044"]
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    try: r2=evalf(d2)
    except ZeroDivisionError: r2=float('inf')
    s2="COMPLIANT" if r2>=thr else "BREACH"
    flips.append((t,r2,s2,s2!=status))
    print(t,r2,s2,"FLIP" if s2!=status else "-")
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    order={"TXN-P6-0031":0}
    cands.sort(key=lambda t:(0 if t=="TXN-P6-0031" else 1, -abs(df.loc[df.txn_id==t,"amount"].iloc[0])))
    ev=cands[0]
print("actual",round(raw,2),"evidence",ev)
print("addback: no include adjustments -> gate YES; adjustments empty:",adjustments)
