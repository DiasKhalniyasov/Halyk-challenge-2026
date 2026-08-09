
import json
rows=[
 dict(txn_id="TXN-P9-0012",date="2025-04-02",category="revenue",amount=8442118.53,currency="USD",cp="Kazakhmys Smelting JSC"),
 dict(txn_id="TXN-P9-0035",date="2025-06-26",category="capex",amount=-1204663.28,currency="USD",cp="Ural Haul Systems LLP"),
 dict(txn_id="TXN-P9-0040",date="2025-07-19",category="other",amount=-268447.19,currency="USD",cp="Ulytau Capital LLP"),
 dict(txn_id="TXN-P9-0025",date="2025-09-08",category="asset_transfers_unrestricted_subs",amount=-418204.37,currency="USD",cp="Zhezkazgan Processing Holdings LLP"),
 dict(txn_id="TXN-P9-0017",date="2025-11-12",category="asset_transfers_restricted_subs",amount=-302118.64,currency="USD",cp="Zhezkazgan Conveyor Assets LLP"),
]
cov={"formula":"cat('asset_transfers_unrestricted_subs') / (cat('asset_transfers_unrestricted_subs') + cat('asset_transfers_restricted_subs') + cat('capex'))",
"compliance_op":"<=","threshold":"0.15","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjustments=[]; ext_vals={}; related=["Ulytau Capital LLP."]
p0,p1=cov["period"]
def mk(active):
    def cat(n): return sum(abs(r["amount"]) for r in active if r["category"]==n and p0<=r["date"]<=p1)
    def rp(n=None): return 0.0
    return cat,rp
def ev(active):
    cat,rp=mk(active); ext=lambda k: ext_vals[k]
    return eval(cov["formula"],{"cat":cat,"rp":rp,"ext":ext})
import operator
OPS={"<=":operator.le,">=":operator.ge,"<":operator.lt,">":operator.gt}
def stat(v):
    thr=eval(cov["threshold"],{"cat":mk(rows)[0],"rp":mk(rows)[1],"ext":lambda k:ext_vals[k]})
    return ("COMPLIANT" if OPS[cov["compliance_op"]](v,thr) else "BREACH"),thr
raw=ev(rows); st,thr=stat(raw)
cat,_=mk(rows)
print("formula:",cov["formula"])
print("unres",cat('asset_transfers_unrestricted_subs'),"res",cat('asset_transfers_restricted_subs'),"capex",cat('capex'))
print("raw",raw,"thr",thr,"op",cov["compliance_op"],"status",st,"actual",round(raw,2))
included=[r for r in rows if r["category"] in ("asset_transfers_unrestricted_subs","asset_transfers_restricted_subs","capex") and p0<=r["date"]<=p1]
flips=[]
for r in included:
    a=[x for x in rows if x is not r]
    try: v2=ev(a)
    except ZeroDivisionError: v2=float('nan')
    s2=stat(v2)[0] if v2==v2 else "n/a"
    flips.append((r["txn_id"],r["category"],r["amount"],round(v2,6) if v2==v2 else None,s2,s2!=st))
    print(flips[-1])
cands=[f for f in flips if f[5]]
ev_id=None
if cands:
    cands.sort(key=lambda f:(0 if f[1]=="asset_transfers_unrestricted_subs" else 1,-abs(f[2])))
    ev_id=cands[0][0]
print("addback_gate: no include adjustments ->YES; adjustments:",adjustments)
print("evidence",ev_id)
print(json.dumps({"ANSWER":{"status":st,"actual":round(raw,2),"evidence_txn_id":ev_id}}))
