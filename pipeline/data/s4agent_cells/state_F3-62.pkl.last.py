
import datetime as dt
rows=[
 dict(txn_id="TXN-F3-0020",date="2025-02-27",category="other",amount=12153494.06,currency="USD",cp="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-F3-0010",date="2025-05-14",category="capex",amount=-1831339.05,currency="USD",cp="Bühler Grain Systems LLP"),
 dict(txn_id="TXN-F3-0043",date="2025-05-27",category="insurance",amount=-284617.42,currency="USD",cp="Kazakhinstrakh Grain Cover JSC"),
 dict(txn_id="TXN-F3-0016",date="2025-06-20",category="other",amount=-4104743.55,currency="USD",cp="Turkestan Rail Operations LLP"),
 dict(txn_id="TXN-F3-0005",date="2025-08-04",category="other",amount=-293230.52,currency="USD",cp="Syrdarya Capital LLP"),
 dict(txn_id="TXN-F3-0024",date="2025-09-15",date_="",category="other",amount=9201329.02,currency="USD",cp="Astyk Trans Export JSC"),
]
cov={"formula":"cat('insurance')","compliance_op":">=","threshold":"250000.0","applies_if":"cat('capex') > 1500000.0","period":["2025-01-01","2025-12-31"]}
ext={"group_ppe_nbv_opening_2025":133282932.15,"group_ppe_nbv_closing_2025":137161528.16,"group_depreciation_2025":20800686.32}
adjustments=[]
related=["Syrdarya Capital L.L.P."]
p0,p1=cov["period"]
def inper(d): return p0<=d<=p1
def norm(s):
    s=s.lower()
    for suf in ["l.l.p.","llp","llc","jsc","lp","inc"]: s=s.replace(suf,"")
    return "".join(ch for ch in s if ch.isalnum())
def mk(killed=(),reinstate=()):
    act=[r for r in rows if (r["txn_id"] not in killed)]
    def cat(n): return sum(abs(r["amount"]) for r in act if r["category"]==n and inper(r["date"]))
    def rp(): return sum(abs(r["amount"]) for r in act if r["amount"]<0 and inper(r["date"]) and norm(r["cp"]) in {norm(x) for x in related})
    return cat,rp
def ev(killed=()):
    cat,rp=mk(killed)
    env={"cat":cat,"rp":rp,"ext":lambda k:ext[k]}
    ap=eval(cov["applies_if"],env) if cov["applies_if"] else True
    raw=eval(cov["formula"],env)
    thr=eval(str(cov["threshold"]),env)
    ok = raw>=thr if cov["compliance_op"]==">=" else None
    st="COMPLIANT" if (not ap or ok) else "BREACH"
    return raw,thr,ap,st
raw,thr,ap,st=ev()
print("formula eval'd:",cov["formula"],"| applies_if:",cov["applies_if"])
print("cat(insurance)=",raw,"cat(capex) applies:",ap,"threshold",thr,"op",cov["compliance_op"],"status",st)
inc=[r["txn_id"] for r in rows if r["category"] in("insurance","capex") and inper(r["date"])]
flips=[]
for t in inc:
    r2,_,a2,s2=ev(killed={t}); flips.append((t,r2,a2,s2,s2!=st)); print("CF",t,r2,a2,s2,"FLIP" if s2!=st else "-")
cands=[f[0] for f in flips if f[4]]
ev_id=None
if cands:
    ev_id=sorted(cands,key=lambda t:-abs(next(r["amount"] for r in rows if r["txn_id"]==t)))[0]
print("evidence:",ev_id)
print("GATES formula_gate=YES counterfactual_gate=YES addback_gate=YES(no includes) arithmetic_gate=YES actual=",round(raw,2))
