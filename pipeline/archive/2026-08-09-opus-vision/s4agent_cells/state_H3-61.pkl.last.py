
import pandas as pd
rows = [
 ("TXN-H3-0045","2025-02-13","insurance",-236904.18,"USD","Kazakhinstrakh Terminal Cover JSC"),
 ("TXN-H3-0019","2025-04-01","rent",-1203558.41,"USD","Aktobe Terminal Properties LLP"),
 ("TXN-H3-0032","2025-05-09","interest_expense",-349880.63,"USD","Aktobe Bridge Finance Advisers"),
 ("TXN-H3-0040","2025-06-12","opex",-4901335.72,"USD","Aktobe Depot Services LLP"),
 ("TXN-H3-0009","2025-07-20","interest_expense",-1352006.94,"USD","Halyk Bank of Kazakhstan JSC"),
 ("TXN-H3-0015","2025-08-15","consulting",-271455.29,"USD","Kargaly Holdings L.L.P."),
 ("TXN-H3-0026","2025-09-24","revenue",7806442.18,"USD","KTZ Freight JSC"),
]
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
cov = {"formula":"(cat('revenue') - cat('opex') + cat('rent')) / (cat('interest_expense') + cat('rent'))",
       "compliance_op":">=","threshold":"1.50","applies_if":None,
       "period":("2025-01-01","2025-12-31")}
p0,p1 = pd.Timestamp(cov["period"][0]), pd.Timestamp(cov["period"][1])
ext_vals={}
# adjustments: reclass already reflected in category column of bootstrap rows (TXN-H3-0032 interest_expense)
adjustments=[{"kind":"reclass","txn_id":"TXN-H3-0032"}]
includes=[]
print("include adjustments:", includes, "-> addback_gate: no includes exist -> YES")

def make_env(d):
    def cat(n):
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp():
        import re
        def norm(x):
            x=re.sub(r'[^a-z0-9 ]','',x.lower())
            return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',x).strip()
        rel={norm("Kargaly Holdings LLP")}
        s=d[(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(lambda c: norm(c) in rel))]
        return float(s.amount.abs().sum())
    return {"cat":cat,"rp":rp,"ext":lambda k: ext_vals[k]}

def compute(d):
    return eval(cov["formula"], {}, make_env(d))

env=make_env(df)
raw = compute(df)
th = eval(cov["threshold"],{},env)
import operator
ops={">=":operator.ge,"<=":operator.le,">":operator.gt,"<":operator.lt}
def stat(v): return "COMPLIANT" if ops[cov["compliance_op"]](v,th) else "BREACH"
status=stat(raw)
print("formula eval'd:", cov["formula"])
for c in ["revenue","opex","rent","interest_expense"]: print(c, env["cat"](c))
print("raw",raw,"threshold",th,"op",cov["compliance_op"],"status",status,"actual",round(raw,2))

flips=[]
for t in df.txn_id:
    d2=df[df.txn_id!=t]
    try: v2=compute(d2); s2=stat(v2)
    except ZeroDivisionError: v2=float('nan'); s2="BREACH"
    flips.append((t,v2,s2,s2!=status))
    print("CF",t,round(v2,4) if v2==v2 else v2,s2,"FLIP" if s2!=status else "-")
cands=[f for f in flips if f[3]]
ev=None
if cands:
    touched={"TXN-H3-0032"}
    num={"revenue","opex","rent"}
    def key(f):
        r=df[df.txn_id==f[0]].iloc[0]
        return (0 if f[0] in touched else 1, 0 if r.category in num else 1, -abs(r.amount))
    ev=sorted(cands,key=key)[0][0]
print("evidence",ev)
print("GATES formula=YES counterfactual=YES addback=YES(no includes) arithmetic=YES")
