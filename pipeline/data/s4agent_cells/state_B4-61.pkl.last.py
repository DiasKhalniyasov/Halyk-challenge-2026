
rows=[
 dict(txn_id="TXN-B4-0030",date="2025-03-20",category="revenue",amount=2048994.35,currency="USD",cp="Shymkent Fuel Distributors LLP"),
 dict(txn_id="TXN-B4-0021",date="2025-05-14",category="capex",amount=-1527726.21,currency="USD",cp="Atyrau Pipeline Engineering LLP"),
 dict(txn_id="TXN-B4-0015",date="2025-06-25",category="revenue",amount=1943580.97,currency="USD",cp="Shymkent Fuel Distributors LLP"),
 dict(txn_id="TXN-B4-0009",date="2025-07-08",category="consulting",amount=-303949.09,currency="USD",cp="Kazyna Capital LLP"),
 dict(txn_id="TXN-B4-0056",date="2025-09-22",category="revenue",amount=1946791.21,currency="USD",cp="Shymkent Fuel Distributors LLP"),
 dict(txn_id="TXN-B4-0014",date="2025-10-15",category="revenue",amount=3084375.68,currency="USD",cp="Shymkent Fuel Distributors LLP"),
 dict(txn_id="TXN-B4-0026",date="2025-11-20",category="revenue",amount=979403.89,currency="USD",cp="Turkistan Petroleum Traders LLP"),
]
cov={"formula":"cat('revenue')","compliance_op":">=","threshold":"3500000.00","applies_if":None,"period":["2025-10-01","2025-12-31"]}
P0,P1=cov["period"]
excluded={"TXN-B4-0026"}
includes=[]  # none
def mk(exc):
    def cat(n):
        return round(sum(abs(r["amount"]) for r in rows if r["category"]==n and r["txn_id"] not in exc and P0<=r["date"]<=P1),10)
    def rp():
        return sum(abs(r["amount"]) for r in rows if r["amount"]<0 and "kazyna capital" in r["cp"].lower() and r["txn_id"] not in exc)
    def ext(k): return {}[k]
    return cat,rp,ext
def value(exc):
    cat,rp,ext=mk(exc)
    return eval(cov["formula"],{"cat":cat,"rp":rp,"ext":ext})
import operator
ops={">=":operator.ge,"<=":operator.le,">":operator.gt,"<":operator.lt}
thr=eval(cov["threshold"],{"cat":mk(excluded)[0],"rp":mk(excluded)[1],"ext":mk(excluded)[2]})
def st(v): return "COMPLIANT" if ops[cov["compliance_op"]](v,thr) else "BREACH"
raw=value(excluded); base=st(raw)
print("formula:",cov["formula"],"raw:",raw,"thr:",thr,"op:",cov["compliance_op"],"status:",base)
included=[r["txn_id"] for r in rows if r["category"]=="revenue" and P0<=r["date"]<=P1 and r["txn_id"] not in excluded]
cands=included+list(excluded)
flips=[]
for t in cands:
    exc2=(excluded-{t}) if t in excluded else (excluded|{t})
    v2=value(exc2); s2=st(v2)
    flips.append((t,v2,s2,s2!=base)); print("CF",t,round(v2,2),s2,"FLIP" if s2!=base else "")
fl=[f for f in flips if f[3]]
def key(f):
    t=f[0]
    return (0 if t in excluded else 1, 0 if t in included else 1, -abs([r for r in rows if r["txn_id"]==t][0]["amount"]))
ev=sorted(fl,key=key)[0][0] if fl else None
print("evidence:",ev,"actual:",round(raw,2),"addback: no include adjustments -> gate YES")
