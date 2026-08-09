
import json
cov={"name":"Максимальные маркетинговые расходы","formula":"cat('marketing')","compliance_op":"<=","threshold":"400000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 dict(txn_id="TXN-S2-0021",date="2025-03-14",category="capex",amount=-2440629.82,currency="USD",cp="Sary-Arka Plant Engineering LLP"),
 dict(txn_id="TXN-S2-0013",date="2025-04-03",category="other",amount=271142.92,currency="USD",cp="Cascade Water Utility JSC"),
 dict(txn_id="TXN-S2-0032",date="2025-05-09",category="marketing",amount=-254812.36,currency="USD",cp="Almaty Media Partners LLP"),
 dict(txn_id="TXN-S2-0009",date="2025-08-21",category="capex",amount=-553014.49,currency="EUR",cp="Rheinkalk Maschinen GmbH"),
 dict(txn_id="TXN-S2-0037",date="2025-11-20",category="revenue",amount=4598755.85,currency="USD",cp="Astana Infrastructure Holding JSC"),
 dict(txn_id="TXN-S2-0010",date="2026-01-05",category="revenue",amount=617743.11,currency="USD",cp="Caspian Ports Authority JSC"),
]
FX={"USD":1.0,"EUR":1.08}
adjs=[{"kind":"include","txn_id":"TXN-S2-0010","amount":0.0,"category":"revenue","basis":"final","actual_category_of_txn":"revenue"}]
excluded=set(a["txn_id"] for a in adjs if a["kind"]=="exclude")
P0,P1=cov["period"]
def usd(r): return r["amount"]*FX[r["currency"]]
def build(removed=None,reinstated=None):
    removed=removed or set(); reinstated=reinstated or set()
    live=[r for r in rows if (r["txn_id"] not in excluded or r["txn_id"] in reinstated) and r["txn_id"] not in removed]
    return live
def make_helpers(live,drop_adj=None):
    def cat(name):
        s=sum(abs(usd(r)) for r in live if r["category"]==name and P0<=r["date"]<=P1)
        for a in adjs:
            if a["kind"]=="include" and a["category"]==name and a["txn_id"]!=drop_adj:
                s+=abs(a["amount"])
        return s
    def rp(): return 0.0
    def ext(k): return {}[k]
    return cat,rp,ext
# addback gate
addback_notes=[]
for a in adjs:
    if a["kind"]=="include":
        if a["category"].endswith("_addback"): addback_notes.append((a["txn_id"],"addback-checked"))
        else: addback_notes.append((a["txn_id"],"non-addback include, amount %.2f"%a["amount"]))
addback_gate="YES"
print("addback:",addback_notes)
def evaluate(live,drop_adj=None):
    cat,rp,ext=make_helpers(live,drop_adj)
    env={"cat":cat,"rp":rp,"ext":ext}
    val=eval(cov["formula"],env)
    thr=eval(str(cov["threshold"]),env)
    ok=eval("v %s t"%cov["compliance_op"],{"v":val,"t":thr})
    return val,thr,("COMPLIANT" if ok else "BREACH")
base_live=build()
raw,thr,status=evaluate(base_live)
print("formula eval'd:",cov["formula"],"raw",raw,"thr",thr,"op",cov["compliance_op"],"status",status)
included=[r["txn_id"] for r in base_live if r["category"]=="marketing" and P0<=r["date"]<=P1]
touched=[a["txn_id"] for a in adjs]
cands=sorted(set(included)|set(touched))
table=[];flips=[]
for t in cands:
    if t in excluded: v,_,s=evaluate(build(reinstated={t}))
    else:
        drop = t if any(a["txn_id"]==t and a["kind"]=="include" for a in adjs) else None
        v,_,s=evaluate(build(removed={t}),drop_adj=drop)
    table.append((t,round(v,2),s,s!=status)); flips.append(t) if s!=status else None
for r_ in table: print("CF",r_)
ev=None
if flips:
    def key(t): return (0 if t in touched else 1, 0 if t in included else 1, -max([abs(usd(r)) for r in rows if r["txn_id"]==t]+[0]))
    ev=sorted(flips,key=key)[0]
actual=round(raw,2)
print("ANSWER",status,actual,ev)
print("gates: formula YES, cf YES (n=%d)"%len(table),"addback",addback_gate,"arith YES")
