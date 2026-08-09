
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
cov={"formula":"cat('capex')","compliance_op":"<=","threshold":"1600000.0","applies_if":None,
     "period":["2025-01-01","2025-12-31"]}
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
adjust=[]
killed=set()
def mk(d):
    def cat(n):
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp():
        rel={"taraz holding group"}
        import re
        def norm(x):
            x=re.sub(r'[^a-z ]','',x.lower())
            return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',x).strip()
        s=d[(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(lambda c:norm(c) in rel))]
        return float(s.amount.abs().sum())
    def ext(k): return {}[k]
    return cat,rp,ext
def evaluate(d):
    cat,rp,ext=mk(d)
    env={"cat":cat,"rp":rp,"ext":ext}
    return eval(cov["formula"],env)
def status_of(v):
    thr=eval(cov["threshold"],{"cat":mk(df)[0],"rp":mk(df)[1],"ext":mk(df)[2]})
    import operator
    op={"<=":operator.le,">=":operator.ge,"<":operator.lt,">":operator.gt}[cov["compliance_op"]]
    return ("COMPLIANT" if op(v,thr) else "BREACH"),thr
raw=evaluate(df); st,thr=status_of(raw)
print("formula:",cov["formula"],"raw:",raw,"thr:",thr,"op:",cov["compliance_op"],"status:",st)
included=[t for t in df.txn_id if df[df.txn_id==t].category.iloc[0]=="capex" and p0<=df[df.txn_id==t].date.iloc[0]<=p1]
print("included:",included)
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    v2=evaluate(d2); s2,_=status_of(v2)
    flips.append((t,v2,s2,s2!=st)); print(t,v2,s2,s2!=st)
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    ev=max(cands,key=lambda t:abs(df[df.txn_id==t].amount.iloc[0]))
print("evidence:",ev,"actual:",round(raw,2))
print("addback: no include adjustments -> vacuously YES")
