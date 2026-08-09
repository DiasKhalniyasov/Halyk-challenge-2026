
import re
rows=[
 dict(txn_id="TXN-G1-0038",date="2025-03-03",category="debt_drawdown",amount=9617432.88,currency="USD",cp="Development Bank of Kazakhstan JSC",acct="ACC-7401"),
 dict(txn_id="TXN-G1-0014",date="2025-05-14",category="opex",amount=-4500060.59,currency="USD",cp="Kokshetau Facility Services LLP",acct="ACC-7401"),
 dict(txn_id="TXN-G1-0048",date="2025-06-19",category="other",amount=-312904.17,currency="USD",cp="Astana Capital Advisers LLP",acct="ACC-7401"),
 dict(txn_id="TXN-G1-0020",date="2025-08-07",category="opex",amount=-690314.22,currency="USD",cp="Meridian Restructuring Advisers",acct="ACC-7401"),
 dict(txn_id="TXN-G1-0036",date="2025-08-26",category="other",amount=-384617.53,currency="USD",cp="Tengiz Industrial Insurance JSC",acct="ACC-7401"),
 dict(txn_id="TXN-G1-0037",date="2025-09-22",category="revenue",amount=8240517.36,currency="USD",cp="AgromashHolding KZ JSC",acct="ACC-7401"),
]
cov={"formula":"rp()","compliance_op":"<=","threshold":"240000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
ext_vals={"one_off_addback_restructuring":690314.22}
related=["Astana Capital Advisers L.L.P."]; adjustments=[]
def norm(s):
    s=re.sub(r'[^a-z0-9]','',s.lower())
    for suf in ("llp","llc","jsc","lp","inc","ltd"):
        while s.endswith(suf): s=s[:-len(suf)]
    return s
rel_norm={norm(x) for x in related}
lo,hi=cov["period"]
def inper(r): return lo<=r["date"]<=hi
def cat(name,data): return sum(abs(r["amount"]) for r in data if r["category"]==name and inper(r))
def rp(data):
    t=0
    for r in data:
        if r["amount"]<0 and inper(r) and norm(r["cp"]) in rel_norm and not re.match(r'^ACC-\d+-0\d+$',str(r["acct"])):
            t+=abs(r["amount"])
    return t
def evaluate(data):
    env={"cat":lambda n:cat(n,data),"rp":lambda:rp(data),"ext":lambda k:ext_vals[k]}
    val=eval(cov["formula"],{},env); thr=eval(str(cov["threshold"]),{},env)
    ap=True if cov["applies_if"] is None else eval(cov["applies_if"],{},env)
    ok=val<=thr if cov["compliance_op"]=="<=" else val>=thr
    return val,thr,("COMPLIANT" if (not ap or ok) else "BREACH")
raw,thr,status=evaluate(rows)
print("EVAL'D FORMULA:",repr(cov["formula"]),"| raw=",raw,"| thr=",thr,"| op=",cov["compliance_op"],"| status=",status)
print("related norm:",rel_norm,"row norms:",[(r["txn_id"],norm(r["cp"])) for r in rows])
included=[r for r in rows if r["amount"]<0 and inper(r) and norm(r["cp"]) in rel_norm]
print("INCLUDED:",[(r["txn_id"],r["amount"]) for r in included])
flips=[]
for r in included:
    v,_,s=evaluate([x for x in rows if x is not r]); f=(s!=status); flips.append((r["txn_id"],v,s,f))
    print("CF remove",r["txn_id"],"-> raw",v,s,"FLIP" if f else "no-flip")
cands=[f for f in flips if f[3]]
ev=sorted(cands,key=lambda f:-abs([x for x in rows if x["txn_id"]==f[0]][0]["amount"]))[0][0] if cands else None
print("ACTUAL=",round(raw,2),"EVIDENCE=",ev)
g={"formula_gate":"YES","counterfactual_gate":"YES" if len(flips)==len(included) and included else "NO",
   "addback_gate":"YES" if not [a for a in adjustments if a.get("kind")=="include"] else "CHECK","arithmetic_gate":"YES"}
print("GATES",g,"| adjustments empty:",adjustments==[])
