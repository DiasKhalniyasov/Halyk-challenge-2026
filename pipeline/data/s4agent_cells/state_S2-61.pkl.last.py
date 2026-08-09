
import pandas as pd, datetime as dt

cov = {"name":"Максимальные капитальные затраты","formula":"cat('capex')","compliance_op":"<=",
 "threshold":"3000000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}

rows = [
 dict(txn_id="TXN-S2-0021",date="2025-03-14",category="capex",amount=-2440629.82,currency="USD",counterparty="Sary-Arka Plant Engineering LLP"),
 dict(txn_id="TXN-S2-0013",date="2025-04-03",category="other",amount=271142.92,currency="USD",counterparty="Cascade Water Utility JSC"),
 dict(txn_id="TXN-S2-0032",date="2025-05-09",category="marketing",amount=-254812.36,currency="USD",counterparty="Almaty Media Partners LLP"),
 dict(txn_id="TXN-S2-0009",date="2025-08-21",category="capex",amount=-553014.49,currency="EUR",counterparty="Rheinkalk Maschinen GmbH"),
 dict(txn_id="TXN-S2-0037",date="2025-11-20",category="revenue",amount=4598755.85,currency="USD",counterparty="Astana Infrastructure Holding JSC"),
 dict(txn_id="TXN-S2-0010",date="2026-01-05",category="revenue",amount=617743.11,currency="USD",counterparty="Caspian Ports Authority JSC"),
]
FX={"USD":1.0,"EUR":1.08}
for r in rows:
    r["usd"]=r["amount"]*FX[r["currency"]]
    r["date"]=dt.date.fromisoformat(r["date"])
    r["in_period"]=dt.date(2025,1,1)<=r["date"]<=dt.date(2025,12,31)
    r["killed"]=False

adjustments=[{"kind":"include","txn_id":"TXN-S2-0010","amount":0.0,"category":"revenue","basis":"final","actual_category_of_txn":"revenue"}]
# include of TXN-S2-0010 pulls it into 2025 covenant period
for a in adjustments:
    if a["kind"]=="include":
        for r in rows:
            if r["txn_id"]==a["txn_id"]:
                r["in_period"]=True; r["category"]=a["actual_category_of_txn"]

# ADD-BACK GUARD: no *_addback categories in formula
addback_checks=[(a["txn_id"], a["category"], "not an *_addback category -> no guard needed") for a in adjustments if a["kind"]=="include"]
addback_gate = all("addback" not in c for _,c,_ in addback_checks)

def make_helpers(rws):
    def cat(name):
        return sum(abs(r["usd"]) for r in rws if not r["killed"] and r["category"]==name and r["in_period"])
    def rp():
        return 0.0  # related list empty
    def ext(k):
        return {}[k]
    return cat,rp,ext

def evaluate(rws):
    cat,rp,ext=make_helpers(rws)
    env={"cat":cat,"rp":rp,"ext":ext}
    val=eval(cov["formula"],env)
    thr=eval(str(cov["threshold"]),env)
    ap=True if cov["applies_if"] in (None,"") else bool(eval(cov["applies_if"],env))
    ops={"<=":lambda a,b:a<=b,">=":lambda a,b:a>=b,"<":lambda a,b:a<b,">":lambda a,b:a>b}
    st="COMPLIANT" if (not ap or ops[cov["compliance_op"]](val,thr)) else "BREACH"
    return val,thr,st

raw,thr,status=evaluate(rows)
print("formula eval'd:",repr(cov["formula"]))
print("capex rows:",[(r['txn_id'],r['usd']) for r in rows if r['category']=='capex' and r['in_period']])
print("raw=",raw,"thr=",thr,"op=",cov["compliance_op"],"status=",status)

# counterfactual
import copy
included=[r["txn_id"] for r in rows if r["in_period"] and (r["category"]=="capex" or r["txn_id"] in [a["txn_id"] for a in adjustments])]
flips=[]
for tid in included:
    rws=copy.deepcopy(rows)
    for r in rws:
        if r["txn_id"]==tid: r["killed"]=True
    v,_,s=evaluate(rws)
    flips.append((tid,v,s,s!=status))
    print("CF remove",tid,"-> raw",round(v,2),s,"FLIP" if s!=status else "no flip")

cands=[f for f in flips if f[3]]
adj_ids={a["txn_id"] for a in adjustments}
def key(f):
    r=next(x for x in rows if x["txn_id"]==f[0])
    return (0 if f[0] in adj_ids else 1, 0 if r["category"]=="capex" else 1, -abs(r["usd"]))
evid=sorted(cands,key=key)[0][0] if cands else None
actual=round(raw,2)
print("ADDBACK:",addback_checks,"gate",addback_gate)
print("ANSWER",status,actual,evid)
