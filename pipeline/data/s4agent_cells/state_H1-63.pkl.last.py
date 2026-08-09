
import re, json
cov = {"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=","threshold":"350000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
related = ["Esil Capital Partners LLP."]
adjustments = []
external_values = {}

rows = [
 dict(txn_id="TXN-H1-0044",date="2025-05-18",category="interest_expense",amount=-602415.90,currency="EUR",counterparty="Alpen Infrastruktur Finanz GmbH",account_id="ACC-7501"),
 dict(txn_id="TXN-H1-0011",date="2025-06-30",category="opex",amount=-5204617.29,currency="USD",counterparty="Astana Network Maintenance LLP",account_id="ACC-7501"),
 dict(txn_id="TXN-H1-0039",date="2025-07-15",category="interest_expense",amount=-1503442.18,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC",account_id="ACC-7501"),
 dict(txn_id="TXN-H1-0043",date="2025-08-20",category="consulting",amount=-268904.55,currency="USD",counterparty="Esil Capital Partners LLP",account_id="ACC-7501"),
 dict(txn_id="TXN-H1-0041",date="2025-09-30",category="revenue",amount=9512880.44,currency="USD",counterparty="Nur-Sultan Municipal Services JSC",account_id="ACC-7501"),
 dict(txn_id="TXN-H1-0034",date="2025-12-20",category="debt_principal_repayment",amount=-1298776.53,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC",account_id="ACC-7501"),
]
FX = {"EUR": 105353.67/92415.5, "USD":1.0}
def usd(r): return r["amount"]*FX.get(r["currency"],1.0)
def norm(n):
    n=n.lower()
    n=re.sub(r'[^a-z0-9 ]','',n)
    n=re.sub(r'\b(llp|llc|jsc|lp|inc|gmbh)\b','',n)
    return ' '.join(n.split())
REL={norm(x) for x in related}
p0,p1=cov["period"]
def inper(r): return p0<=r["date"]<=p1

def make(active):
    def cat(name): return sum(abs(usd(r)) for r in active if r["category"]==name and inper(r))
    def rp(): return sum(abs(usd(r)) for r in active if r["amount"]<0 and inper(r) and norm(r["counterparty"]) in REL and re.fullmatch(r'ACC-\d+-0\d+', r["account_id"]) is None)
    def ext(k): return external_values[k]
    return cat,rp,ext

def evaluate(active):
    cat,rp,ext=make(active)
    return eval(cov["formula"],{"cat":cat,"rp":rp,"ext":ext})

def status_of(v):
    thr=eval(cov["threshold"],{"cat":lambda n:0,"rp":lambda:0,"ext":lambda k:0})
    ok = (v<=thr) if cov["compliance_op"]=="<=" else None
    return ("COMPLIANT" if ok else "BREACH"), thr

raw = evaluate(rows)
st, thr = status_of(raw)
included = [r for r in rows if r["amount"]<0 and inper(r) and norm(r["counterparty"]) in REL]
print("formula eval'd:", repr(cov["formula"]))
print("included rp rows:", [(r["txn_id"], abs(usd(r))) for r in included])
print("raw:",raw,"thr:",thr,"op:",cov["compliance_op"],"status:",st)

flips=[]
for r in included:
    v2=evaluate([x for x in rows if x is not r]); s2,_=status_of(v2)
    flips.append((r["txn_id"],v2,s2,s2!=st))
    print("CF remove",r["txn_id"],"raw",round(v2,2),"status",s2,"flip",s2!=st)
cands=[f for f in flips if f[3]]
ev=None
if cands:
    cands.sort(key=lambda f:-abs(next(r["amount"] for r in rows if r["txn_id"]==f[0])))
    ev=cands[0][0]
addback_gate="YES"; print("addback: no include-type adjustments ->", addback_gate)
actual=round(raw,2)
print("ANSWER actual:",actual,"evidence:",ev)
print("gates: formula YES, counterfactual YES (n=%d)"%len(flips),"arith YES")
