
import re, json, pandas as pd
rows=[
 dict(txn_id="TXN-P4-0053",date="2025-03-19",category="capex",amount=-1652704.31,currency="USD",counterparty="Ural Conveyor Works LLP",account_id="ACC-7804"),
 dict(txn_id="TXN-P4-0054",date="2025-04-08",category="opex",amount=-4431662.19,currency="USD",counterparty="Aktobe Elevator Services LLP",account_id="ACC-7804"),
 dict(txn_id="TXN-P4-0025",date="2025-06-02",category="opex",amount=-481247.63,currency="USD",counterparty="Ilek Restoration Works LLP",account_id="ACC-7804"),
 dict(txn_id="TXN-P4-0001",date="2025-07-22",category="opex",amount=-251338.94,currency="USD",counterparty="Zhaiyk Dredging LLP",account_id="ACC-7804"),
 dict(txn_id="TXN-P4-0023",date="2025-09-03",category="consulting",amount=-342905.28,currency="USD",counterparty="Aral Freight Arbitration Bureau",account_id="ACC-7804"),
 dict(txn_id="TXN-P4-0043",date="2025-10-14",category="revenue",amount=7004318.47,currency="USD",counterparty="Kazakhstan Grain Union JSC",account_id="ACC-7804"),
 dict(txn_id="TXN-P4-0048",date="2025-11-06",category="consulting",amount=-288417.52,currency="USD",counterparty="Aral Capital Partners LLP",account_id="ACC-7804"),
]
# verify account_ids from CSV
led=pd.read_csv("../master_ledger_2025.csv")
m=led.set_index("txn_id")
for r in rows:
    if r["txn_id"] in m.index: r["account_id"]=m.loc[r["txn_id"],"account_id"]
df=pd.DataFrame(rows); df["date"]=pd.to_datetime(df["date"])
print(df[["txn_id","account_id","counterparty","amount","category"]])

cov={"formula":"rp() / cat('revenue')","compliance_op":"<=","threshold":"0.04","applies_if":None,
     "period":["2025-01-01","2025-12-31"]}
ext_v={"addback_demurrage_settlement":342905.28,"addback_flood_remediation":481247.63}
related=["Aral Capital Partners, LLP"]
adjustments=[]
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])

def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|ltd)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
REL={norm(x) for x in related}

def active(d): return d[d.txn_id.isin(ACTIVE)]
def cat(name,d=None):
    d=df if d is None else d
    s=d[(d.category==name)&(d.txn_id.isin(ACTIVE))&(d.date>=p0)&(d.date<=p1)]
    return float(s.amount.abs().sum())
def rp(d=None):
    d=df if d is None else d
    sub=d[(d.txn_id.isin(ACTIVE))&(d.amount<0)&(d.date>=p0)&(d.date<=p1)]
    sub=sub[~sub.account_id.astype(str).str.match(r'ACC-\d+-\d+$')]
    sub=sub[sub.counterparty.map(lambda c: norm(c) in REL)]
    return float(sub.amount.abs().sum())
def ext(k): return ext_v[k]

ALL=set(df.txn_id); ACTIVE=set(ALL)
env={"cat":cat,"rp":rp,"ext":ext}
def compute():
    return eval(cov["formula"],{},env)
raw=compute(); thr=eval(cov["threshold"],{},env)
def stat(v):
    return "COMPLIANT" if eval(f"v {cov['compliance_op']} thr",{"v":v,"thr":thr}) else "BREACH"
st=stat(raw)
print("formula:",cov["formula"],"rp=",rp(),"revenue=",cat("revenue"),"raw=",raw,"thr=",thr,"op",cov["compliance_op"],"status",st)

# included txns
inc=[t for t in ALL if (df[df.txn_id==t].category.iloc[0]=="revenue" and cat('revenue')>0) or t in set(df[(df.amount<0)&(df.counterparty.map(lambda c:norm(c) in REL))].txn_id)]
inc=sorted(set(inc))
flips=[]
for t in inc:
    ACTIVE=ALL-{t}
    try: v=compute(); s=stat(v)
    except ZeroDivisionError: v=float('inf'); s="BREACH"
    flips.append((t,v,s,s!=st)); ACTIVE=set(ALL)
ACTIVE=set(ALL)
for f in flips: print(f)
cands=[f[0] for f in flips if f[3]]
if len(cands)>1:
    num=set(df[(df.amount<0)&(df.counterparty.map(lambda c:norm(c) in REL))].txn_id)
    cands.sort(key=lambda t:(0 if t in num else 1, -abs(df[df.txn_id==t].amount.iloc[0])))
ev=cands[0] if cands else None
print("ADDBACK: no include adjustments ->", "gate YES")
print("ANSWER",st,round(raw,2),ev)
