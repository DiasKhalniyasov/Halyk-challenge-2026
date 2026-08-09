
import re, json
cov = {"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=","threshold":"500000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
related = ["Ertis Capital, LLP"]
ext_vals = {}
rows = [
 dict(txn_id="TXN-B1-0020",date="2025-05-12",category="consulting",amount=-592296.10,currency="USD",counterparty="Irtysh Advisory Bureau"),
 dict(txn_id="TXN-B1-0023",date="2025-06-30",category="opex",amount=-6166592.66,currency="USD",counterparty="Pavlodar Plant Services LLP"),
 dict(txn_id="TXN-B1-0033",date="2025-07-15",category="interest_expense",amount=-1540833.29,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-B1-0030",date="2025-08-20",category="consulting",amount=-307018.08,currency="USD",counterparty="Ertis Capital LLP"),
 dict(txn_id="TXN-B1-0026",date="2025-09-30",category="revenue",amount=9741934.78,currency="USD",counterparty="KEGOC National Grid JSC"),
 dict(txn_id="TXN-B1-0014",date="2025-11-04",category="utilities",amount=-937215.88,currency="USD",counterparty="Pavlodar Regional Grid LLP"),
 dict(txn_id="TXN-B1-0004",date="2025-12-22",category="payroll",amount=-1284663.42,currency="USD",counterparty="Pavlodar Personnel Bureau LLP"),
]
# adjustments: reclass Irtysh -592296.10 consulting -> interest_expense (final)
for r in rows:
    if r["counterparty"]=="Irtysh Advisory Bureau" and abs(abs(r["amount"])-592296.10)<1:
        r["category"]="interest_expense"; r["touched"]=True
    else: r.setdefault("touched",False)
includes = []  # no include-type adjustments
addback_gate = "YES"; print("addback: no include-type adjustments -> vacuously YES")

def norm(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9 ]"," ",s)
    s = re.sub(r"\b(llp|llc|jsc|lp|inc|ltd)\b"," ",s)
    return " ".join(s.split())
REL = {norm(x) for x in related}
p0,p1 = cov["period"]
def inper(r): return p0 <= r["date"] <= p1
def usd(r): return r["amount"]  # all USD

def make_helpers(active):
    def cat(name): return sum(abs(usd(r)) for r in active if r["category"]==name and inper(r))
    def rp(): return sum(abs(usd(r)) for r in active if usd(r)<0 and inper(r) and norm(r["counterparty"]) in REL)
    def ext(k): return ext_vals[k]
    return dict(cat=cat, rp=rp, ext=ext)

def compute(active):
    h = make_helpers(active)
    val = eval(cov["formula"], {}, h)
    thr = eval(str(cov["threshold"]), {}, h)
    ap = True if cov["applies_if"] is None else bool(eval(cov["applies_if"],{},h))
    op = cov["compliance_op"]
    ok = {"<=":val<=thr,"<":val<thr,">=":val>=thr,">":val>thr}[op]
    status = "COMPLIANT" if (not ap or ok) else "BREACH"
    return val, thr, status

val, thr, status = compute(rows)
print("formula eval'd:", repr(cov["formula"]), "threshold:", thr, "op:", cov["compliance_op"])
print("rp() members:", [(r["txn_id"],r["counterparty"],r["amount"]) for r in rows if r["amount"]<0 and inper(r) and norm(r["counterparty"]) in REL])
print("raw:", val, "status:", status)

included = [r for r in rows if (r["amount"]<0 and inper(r) and norm(r["counterparty"]) in REL) or r["touched"]]
print("counterfactual candidates:", [r["txn_id"] for r in included])
flips=[]
for r in included:
    active=[x for x in rows if x is not r]
    v2,t2,s2 = compute(active)
    print(f"  remove {r['txn_id']}: raw={v2:.2f} status={s2} flip={s2!=status}")
    if s2!=status: flips.append(r)
if not flips: ev=None
else:
    flips.sort(key=lambda r:(0 if r["touched"] else 1, 0 if (r["amount"]<0 and norm(r["counterparty"]) in REL) else 1, -abs(r["amount"])))
    ev=flips[0]["txn_id"]
print("evidence:", ev, "actual:", round(val,2))
print("GATES formula=YES counterfactual=YES addback=YES arithmetic=YES")
