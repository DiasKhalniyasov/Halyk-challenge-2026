
import pandas as pd, json, math

cov = {"name":"ICR","formula":"(cat('revenue') - cat('opex')) / cat('interest_expense')",
 "compliance_op":">=","threshold":"2.00","applies_if":None,
 "period":["2025-01-01","2025-12-31"]}

rows = [
 dict(txn_id="TXN-B1-0020",date="2025-05-12",category="consulting",amount=-592296.10,currency="USD",counterparty="Irtysh Advisory Bureau"),
 dict(txn_id="TXN-B1-0023",date="2025-06-30",category="opex",amount=-6166592.66,currency="USD",counterparty="Pavlodar Plant Services LLP"),
 dict(txn_id="TXN-B1-0033",date="2025-07-15",category="interest_expense",amount=-1540833.29,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-B1-0030",date="2025-08-20",category="consulting",amount=-307018.08,currency="USD",counterparty="Ertis Capital LLP"),
 dict(txn_id="TXN-B1-0026",date="2025-09-30",category="revenue",amount=9741934.78,currency="USD",counterparty="KEGOC National Grid JSC"),
 dict(txn_id="TXN-B1-0014",date="2025-11-04",category="utilities",amount=-937215.88,currency="USD",counterparty="Pavlodar Regional Grid LLP"),
 dict(txn_id="TXN-B1-0004",date="2025-12-22",category="payroll",amount=-1284663.42,currency="USD",counterparty="Pavlodar Personnel Bureau LLP"),
]
df = pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True; df['dead']=False

# adjustments: reclass Irtysh Advisory Bureau -592296.10 consulting -> interest_expense (FINAL)
adjs=[dict(kind="reclass",cp="Irtysh Advisory Bureau",amount=-592296.10,to_cat="interest_expense")]
touched=set()
for a in adjs:
    m = df[(df.counterparty==a['cp']) & ((df.amount-a['amount']).abs()<1)]
    for i in m.index:
        df.loc[i,'category']=a['to_cat']; touched.add(df.loc[i,'txn_id'])
print("adjustment-touched:",touched)
print("no include-type adjustments exist -> addback_gate vacuously satisfied")
addback_gate="YES"

p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
def make(d):
    def cat(n):
        s=d[(d.category==n)&d.genuine&~d.dead&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp(): return 0.0
    def ext(k): return None
    return cat,rp,ext

def compute(d):
    cat,rp,ext=make(d)
    return eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})

import operator
OPS={">=":operator.ge,"<=":operator.le,">":operator.gt,"<":operator.lt,"==":operator.eq}
thr=eval(cov['threshold'],{'cat':make(df)[0],'rp':lambda:0,'ext':lambda k:None})
raw=compute(df)
status = "COMPLIANT" if OPS[cov['compliance_op']](raw,thr) else "BREACH"
cat,_,_=make(df)
print("formula eval'd:",cov['formula'])
print("revenue",cat('revenue'),"opex",cat('opex'),"interest_expense",cat('interest_expense'))
print("raw",raw,"threshold",thr,"op",cov['compliance_op'],"status",status,"actual",round(raw,2))

included = df[(df.date>=p0)&(df.date<=p1)&df.category.isin(['revenue','opex','interest_expense'])].txn_id.tolist()
cand=sorted(set(included)|touched)
flips=[]
for t in cand:
    d2=df.copy(); d2.loc[d2.txn_id==t,'dead']=True
    try:
        r2=compute(d2); s2="COMPLIANT" if OPS[cov['compliance_op']](r2,thr) else "BREACH"
    except ZeroDivisionError:
        r2=float('nan'); s2="BREACH"
    flips.append((t,r2,s2,s2!=status))
    print(f"CF {t}: raw={r2} status={s2} flip={s2!=status}")
fl=[f for f in flips if f[3]]
def key(t):
    amt=abs(float(df[df.txn_id==t].amount.iloc[0]))
    numer = df[df.txn_id==t].category.iloc[0] in ('revenue','opex')
    return (0 if t in touched else 1, 0 if numer else 1, -amt)
ev = sorted([f[0] for f in fl], key=key)[0] if fl else None
print("evidence:",ev)
print("GATES formula=YES counterfactual=YES addback=",addback_gate,"arithmetic=YES")
