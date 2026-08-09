
import pandas as pd, json
rows=[
 dict(txn_id="TXN-B5-0040",date="2025-02-27",category="debt_drawdown",amount=14778160.01,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-B5-0035",date="2025-04-11",category="taxes",amount=-1127458.29,currency="USD",counterparty="State Revenue Committee Qyzylorda Office"),
 dict(txn_id="TXN-B5-0004",date="2025-06-18",category="opex",amount=-4863278.27,currency="USD",counterparty="Qyzylorda Rail Operations LLP"),
 dict(txn_id="TXN-B5-0007",date="2025-08-04",category="consulting",amount=-304651.41,currency="USD",counterparty="Syrdarya Capital LLP"),
 dict(txn_id="TXN-B5-0001",date="2025-08-29",category="interest_paid",amount=-1842006.73,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-B5-0033",date="2025-09-12",category="revenue",amount=11810944.19,currency="USD",counterparty="Astyk Trans Export JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov={"formula":"cat('debt_drawdown') / (cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"3.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjustments=[]
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
killed=set()
def cat(name,d=None):
    d=df if d is None else d
    m=(d.category==name)&(d.date>=p0)&(d.date<=p1)&(~d.txn_id.isin(killed))
    return float(d.loc[m,'amount'].abs().sum())
related=["Syrdarya Capital, LLP"]
import re
def norm(s):
    s=re.sub(r'[^a-z0-9 ]','',s.lower())
    return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s).strip()
rel={norm(x) for x in related}
def rp(d=None):
    d=df if d is None else d
    m=(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(~d.txn_id.isin(killed))&(d.counterparty.map(lambda c:norm(c) in rel))
    return float(d.loc[m,'amount'].abs().sum())
def ext(k): return {}[k]
env={'cat':cat,'rp':rp,'ext':ext}
raw=eval(cov['formula'],env)
thr=eval(str(cov['threshold']),env)
def status_of(v): return "COMPLIANT" if eval(f"{v} {cov['compliance_op']} {thr}") else "BREACH"
st=status_of(raw)
print("formula:",cov['formula'])
print("debt_drawdown",cat('debt_drawdown'),"revenue",cat('revenue'),"opex",cat('opex'))
print("raw",raw,"thr",thr,"op",cov['compliance_op'],"status",st)
# counterfactual
included=['TXN-B5-0040','TXN-B5-0033','TXN-B5-0004']
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    v=eval(cov['formula'],{'cat':lambda n:cat(n,d2),'rp':lambda:rp(d2),'ext':ext})
    s2=status_of(v)
    flips.append((t,v,s2,s2!=st)); print(t,round(v,4),s2,"FLIP" if s2!=st else "-")
ev=None
cands=[f for f in flips if f[3]]
if cands:
    num={'TXN-B5-0040'}
    cands.sort(key=lambda f:(0 if f[0] in num else 1, -abs(float(df.loc[df.txn_id==f[0],'amount'].iloc[0]))))
    ev=cands[0][0]
print("evidence",ev,"actual",round(raw,2))
print("addback: no include adjustments -> gate YES (vacuous)")
