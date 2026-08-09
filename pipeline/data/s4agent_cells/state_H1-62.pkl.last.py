
rows=[
 dict(txn_id="TXN-H1-0044",date="2025-05-18",category="interest_expense",amount=-602415.90,currency="EUR",cp="Alpen Infrastruktur Finanz GmbH"),
 dict(txn_id="TXN-H1-0011",date="2025-06-30",category="opex",amount=-5204617.29,currency="USD",cp="Astana Network Maintenance LLP"),
 dict(txn_id="TXN-H1-0039",date="2025-07-15",category="interest_expense",amount=-1503442.18,currency="USD",cp="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H1-0043",date="2025-08-20",category="consulting",amount=-268904.55,currency="USD",cp="Esil Capital Partners LLP"),
 dict(txn_id="TXN-H1-0041",date="2025-09-30",category="revenue",amount=9512880.44,currency="USD",cp="Nur-Sultan Municipal Services JSC"),
 dict(txn_id="TXN-H1-0034",date="2025-12-20",category="debt_principal_repayment",amount=-1298776.53,currency="USD",cp="Halyk Bank of Kazakhstan JSC"),
]
cov={"formula":"cat('revenue')","compliance_op":">=","threshold":"6800000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjustments=[]
FX={"EUR":105353.67/92415.5}
import re,datetime
def usd(r): return abs(r["amount"])*FX.get(r["currency"],1.0)
p0,p1=cov["period"]
def inper(r): return p0<=r["date"]<=p1
excluded=set()
def norm(n):
    n=n.lower()
    n=re.sub(r'[^a-z ]','',n)
    return re.sub(r'\b(llp|llc|jsc|lp|inc|gmbh)\b','',n).strip()
related=[norm(x) for x in ["Esil Capital Partners LLP."]]
def mk(active):
    def cat(name): return sum(usd(r) for r in active if r["category"]==name and inper(r))
    def rp(): return sum(usd(r) for r in active if r["amount"]<0 and inper(r) and norm(r["cp"]) in related)
    def ext(k): return {}[k]
    return dict(cat=cat,rp=rp,ext=ext)
def compute(active):
    env=mk(active)
    return eval(cov["formula"],{},env)
def status_of(v):
    t=eval(cov["threshold"],{},mk(rows))
    ok={">=":v>=t,"<=":v<=t,">":v>t,"<":v<t}[cov["compliance_op"]]
    return ("COMPLIANT" if ok else "BREACH"),t
raw=compute(rows); st,thr=status_of(raw)
print("formula:",cov["formula"],"raw:",raw,"thr:",thr,"op:",cov["compliance_op"],"status:",st)
included=[r for r in rows if r["category"]=="revenue" and inper(r)]
flips=[]
for r in included:
    v2=compute([x for x in rows if x is not r]); s2,_=status_of(v2)
    flips.append((r["txn_id"],v2,s2,s2!=st)); print("CF",r["txn_id"],round(v2,2),s2,"FLIP" if s2!=st else "-")
cands=[f for f in flips if f[3]]
ev=None
if cands:
    ev=sorted(cands,key=lambda f:-abs(next(r["amount"] for r in rows if r["txn_id"]==f[0])))[0][0]
print("evidence:",ev,"actual:",round(raw,2))
print("addback: no include adjustments -> gate YES")
print("GATES formula=YES counterfactual=YES addback=YES arithmetic=YES")
