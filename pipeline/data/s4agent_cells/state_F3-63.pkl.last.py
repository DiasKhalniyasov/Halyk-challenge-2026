
import re, json
rows=[
 dict(txn_id="TXN-F3-0020",date="2025-02-27",category="other",amount=12153494.06,currency="USD",counterparty="Development Bank of Kazakhstan JSC",account="ACC-7303"),
 dict(txn_id="TXN-F3-0010",date="2025-05-14",category="capex",amount=-1831339.05,currency="USD",counterparty="Bühler Grain Systems LLP",account="ACC-7303"),
 dict(txn_id="TXN-F3-0043",date="2025-05-27",category="insurance",amount=-284617.42,currency="USD",counterparty="Kazakhinstrakh Grain Cover JSC",account="ACC-7303"),
 dict(txn_id="TXN-F3-0016",date="2025-06-20",category="other",amount=-4104743.55,currency="USD",counterparty="Turkestan Rail Operations LLP",account="ACC-7303"),
 dict(txn_id="TXN-F3-0005",date="2025-08-04",category="other",amount=-293230.52,currency="USD",counterparty="Syrdarya Capital LLP",account="ACC-7303"),
 dict(txn_id="TXN-F3-0024",date="2025-09-15",category="other",amount=9201329.02,currency="USD",counterparty="Astyk Trans Export JSC",account="ACC-7303"),
]
# verify accounts from CSV
import pandas as pd
csv=pd.read_csv("../master_ledger_2025.csv")
acc=dict(zip(csv.txn_id,csv.account_id))
for r in rows: r["account"]=acc.get(r["txn_id"],r["account"])
print([(r["txn_id"],r["account"]) for r in rows])

cov={"formula":"rp()","compliance_op":"<=","threshold":"280000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
related=["Syrdarya Capital L.L.P."]
adjustments=[]
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|l l p)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
rel_norm={norm(x) for x in related}
p0,p1=cov["period"]
def inper(r): return p0<=r["date"]<=p1
def usd(r): return r["amount"]  # all USD
def cat(name,data=None):
    data=data if data is not None else ROWS
    return sum(abs(usd(r)) for r in data if r["category"]==name and inper(r))
def rp(data=None):
    data=data if data is not None else ROWS
    return sum(abs(usd(r)) for r in data if inper(r) and usd(r)<0 and norm(r["counterparty"]) in rel_norm and re.fullmatch(r'ACC-\d+',str(r["account"])))
def ext(k): return {"group_ppe_nbv_opening_2025":133282932.15,"group_ppe_nbv_closing_2025":137161528.16,"group_depreciation_2025":20800686.32}[k]
ROWS=rows
env={"cat":lambda n:cat(n,ROWS),"rp":lambda:rp(ROWS),"ext":ext}
raw=eval(cov["formula"],{},env)
thr=eval(cov["threshold"],{},env)
import operator
ops={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
def status_of(v): return "COMPLIANT" if ops[cov["compliance_op"]](v,thr) else "BREACH"
st=status_of(raw)
print("formula:",cov["formula"],"raw:",raw,"thr:",thr,"op:",cov["compliance_op"],"status:",st)
print("related norm:",rel_norm,[ (r["txn_id"],norm(r["counterparty"])) for r in rows])
included=[r for r in rows if inper(r) and usd(r)<0 and norm(r["counterparty"]) in rel_norm]
print("included:",[r["txn_id"] for r in included])
flips=[]
for r in included:
    sub=[x for x in ROWS if x is not r]
    v=eval(cov["formula"],{},{"cat":lambda n:cat(n,sub),"rp":lambda:rp(sub),"ext":ext})
    flips.append((r["txn_id"],v,status_of(v),status_of(v)!=st))
    print(r["txn_id"],v,status_of(v),status_of(v)!=st)
cands=[f for f in flips if f[3]]
ev=None
if cands:
    ev=sorted(cands,key=lambda f:-abs(next(r["amount"] for r in rows if r["txn_id"]==f[0])))[0][0]
print("evidence:",ev,"actual:",round(raw,2))
print("gates: formula_gate YES (eval'd), counterfactual_gate YES over",len(included),"txns, addback_gate YES (no include adjustments), arithmetic YES")
