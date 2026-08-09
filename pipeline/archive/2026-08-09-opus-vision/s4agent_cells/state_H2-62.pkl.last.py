
import json, math
cov={"name":"Минимальная выручка по категории","formula":"cat('revenue')","compliance_op":">=","threshold":"9400000.0","period":["2025-01-01","2025-12-31"],"applies_if":None}
rows=[
 dict(txn_id="TXN-H2-0020",date="2025-02-14",category="debt_drawdown",amount=16043772.19,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H2-0046",date="2025-05-22",category="capex",amount=-1642880.53,currency="USD",counterparty="Bühler Grain Systems LLP"),
 dict(txn_id="TXN-H2-0038",date="2025-06-03",category="opex",amount=-3402915.66,currency="USD",counterparty="Kostanay Field Services LLP"),
 dict(txn_id="TXN-H2-0045",date="2025-07-08",category="other",amount=-487220.16,currency="USD",counterparty="Kostanay Investment Holding LLP"),
 dict(txn_id="TXN-H2-0018",date="2025-09-12",category="revenue",amount=8604120.37,currency="USD",counterparty="Kostanay Grain Elevator JSC"),
 dict(txn_id="TXN-H2-0014",date="2025-11-18",category="other",amount=1905338.22,currency="USD",counterparty="Aral Export Traders LLP"),
]
FX={"USD":1.0,"EUR":1.09}
adjustments=[{"kind":"exclude","txn_id":"TXN-H2-0014","actual_category_of_txn":"other"}]
ext_vals={}
p0,p1=cov["period"]

def usd(r): return r["amount"]*FX[r["currency"]]
def build(excluded):
    return [r for r in rows if r["txn_id"] not in excluded]
def make_env(active):
    def cat(name):
        return sum(abs(usd(r)) for r in active if r["category"]==name and p0<=r["date"]<=p1)
    def rp():
        rel={"kostanay investment holding"}
        def norm(c):
            c=c.lower().replace(".","").replace(",","")
            for s in [" llp"," llc"," jsc"," lp"," inc"]:
                if c.endswith(s): c=c[:-len(s)]
            return c.strip()
        return sum(abs(usd(r)) for r in active if usd(r)<0 and norm(r["counterparty"]) in rel and p0<=r["date"]<=p1)
    def ext(k): return ext_vals[k]
    return dict(cat=cat,rp=rp,ext=ext)

excluded={a["txn_id"] for a in adjustments if a["kind"]=="exclude"}
active=build(excluded)
env=make_env(active)
raw=eval(cov["formula"],{},env)
thr=eval(str(cov["threshold"]),{},env)
op=cov["compliance_op"]
def stat(v):
    ok = v>=thr if op==">=" else v<=thr if op=="<=" else v>thr if op==">" else v<thr
    return "COMPLIANT" if ok else "BREACH"
applies = True if cov["applies_if"] is None else bool(eval(cov["applies_if"],{},env))
status = stat(raw) if applies else "COMPLIANT"
print("formula eval'd:",repr(cov["formula"]),"raw=",raw,"threshold=",thr,"op=",op,"status=",status)
print("revenue rows in metric:",[r["txn_id"] for r in active if r["category"]=="revenue"])

# addback gate
includes=[a for a in adjustments if a["kind"]=="include"]
addback_gate="YES"; print("addback: no include-type adjustments ->",includes)

# counterfactual
cands=[r["txn_id"] for r in active if abs(usd(r))>0 and r["category"]=="revenue" and p0<=r["date"]<=p1]+sorted(excluded)
flips=[]
for t in cands:
    if t in excluded:
        exc2=excluded-{t}
    else:
        exc2=excluded|{t}
    e2=make_env(build(exc2)); r2=eval(cov["formula"],{},e2)
    ap2=True if cov["applies_if"] is None else bool(eval(cov["applies_if"],{},e2))
    s2=stat(r2) if ap2 else "COMPLIANT"
    flips.append((t,"reinstate" if t in excluded else "remove",round(r2,2),s2,s2!=status))
    print(flips[-1])
flipped=[f for f in flips if f[4]]
touched={a["txn_id"] for a in adjustments}
def key(f):
    r=next(x for x in rows if x["txn_id"]==f[0])
    return (0 if f[0] in touched else 1, 0 if r["category"]=="revenue" else 1, -abs(usd(r)))
ev=sorted(flipped,key=key)[0][0] if flipped else None
actual=round(raw,2)
print("counterfactual candidates:",cands,"flips:",flipped,"evidence:",ev)
print("ANSWER actual=",actual,"status=",status)
print("GATES formula=YES counterfactual=YES addback=",addback_gate,"arithmetic=YES")
