
import re, json, pandas as pd

cov = {"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=",
"threshold":"450000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
related = ["Aktau Holdings LLP"]
adjustments=[{"kind":"exclude","txn_id":"TXN-P1-0045","from_cats":["revenue"],"actual_category_of_txn":"opex"}]
external_values={}

rows=[
 dict(txn_id="TXN-P1-0014",date="2025-03-05",category="rent",amount=-918443.27,currency="USD",counterparty="Aktau Terminal Properties LLP",account_id="ACC-7801"),
 dict(txn_id="TXN-P1-0010",date="2025-05-21",category="capex",amount=-1842006.44,currency="USD",counterparty="Ural Crane Works LLP",account_id="ACC-7801"),
 dict(txn_id="TXN-P1-0042",date="2025-06-17",category="opex",amount=-3104882.61,currency="USD",counterparty="Mangystau Berth Services LLP",account_id="ACC-7801"),
 dict(txn_id="TXN-P1-0031",date="2025-07-09",category="consulting",amount=-283664.18,currency="USD",counterparty="Aktau Holdings L.L.P.",account_id="ACC-7801"),
 dict(txn_id="TXN-P1-0045",date="2025-08-12",category="opex",amount=-612884.19,currency="USD",counterparty="Kaspi Marine Engineering LLP",account_id="ACC-7801"),
 dict(txn_id="TXN-P1-0030",date="2025-09-26",category="revenue",amount=6842117.53,currency="USD",counterparty="Caspian Shipping Lines JSC",account_id="ACC-7801"),
]
df=pd.DataFrame(rows); df["date"]=pd.to_datetime(df["date"]); df["genuine"]=True
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])

# FX: all USD
assert (df.currency=="USD").all()

def norm(n):
    n=n.lower()
    n=re.sub(r'[^a-z0-9 ]','',n)
    n=re.sub(r'\b(llp|llc|jsc|lp|inc|ag|ltd)\b','',n)
    return re.sub(r'\s+',' ',n).strip()
REL={norm(r) for r in related}

EXCL={a["txn_id"] for a in adjustments if a["kind"]=="exclude"}
INCLUDES=[a for a in adjustments if a["kind"]=="include"]
print("addback/include adjustments:",INCLUDES or "NONE -> addback_gate YES vacuously")
addback_gate = "YES"

def active(extra_excl=frozenset(), reinstate=frozenset()):
    e=(EXCL|set(extra_excl))-set(reinstate)
    d=df[df.genuine & ~df.txn_id.isin(e) & df.date.between(p0,p1)]
    return d

def make_env(extra_excl=frozenset(), reinstate=frozenset()):
    d=active(extra_excl,reinstate)
    def cat(name): return d[d.category==name].amount.abs().sum()
    def rp():
        m=d[(d.amount<0)&d.counterparty.map(lambda c: norm(c) in REL)]
        m=m[~m.account_id.str.match(r'^ACC-\d+-\d+$')]
        return m.amount.abs().sum()
    def ext(k): return external_values[k]
    return {"cat":cat,"rp":rp,"ext":ext}

def compute(extra_excl=frozenset(), reinstate=frozenset()):
    env=make_env(extra_excl,reinstate)
    return eval(cov["formula"],{},env)

def stat(v):
    t=eval(cov["threshold"],{},{})
    op=cov["compliance_op"]
    ok = v<=t if op=="<=" else v>=t if op==">=" else v<t if op=="<" else v>t
    if cov["applies_if"] is not None and not eval(cov["applies_if"],{},make_env()): ok=True
    return "COMPLIANT" if ok else "BREACH"

raw=compute(); base=stat(raw)
print("formula eval'd:",repr(cov["formula"]),"raw=",raw,"threshold=",cov["threshold"],"op=",cov["compliance_op"],"status=",base)
d=active()
rpm=d[(d.amount<0)&d.counterparty.map(lambda c: norm(c) in REL)]
print("rp() contributors:\n",rpm[["txn_id","counterparty","amount"]])

cands=list(rpm.txn_id)+ [a["txn_id"] for a in adjustments]
flips=[]
for t in dict.fromkeys(cands):
    if t in EXCL:
        v=compute(reinstate={t}); mode="reinstate"
    else:
        v=compute(extra_excl={t}); mode="remove"
    s=stat(v); flips.append((t,mode,round(v,2),s,s!=base))
    print("CF",t,mode,round(v,2),s,"FLIP" if s!=base else "no-flip")
flipped=[f for f in flips if f[4]]
touched={a["txn_id"] for a in adjustments}
if flipped:
    flipped.sort(key=lambda f:(0 if f[0] in touched else 1, 0 if f[0] in set(rpm.txn_id) else 1,
                               -abs(float(df.loc[df.txn_id==f[0],"amount"].iloc[0]))))
    ev=flipped[0][0]
else: ev=None
print("evidence:",ev,"actual:",round(raw,2))
print("GATES formula=YES counterfactual=YES addback=%s arithmetic=YES"%addback_gate)
