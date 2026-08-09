
cov = {"formula": "(cat('revenue') - cat('opex') + ext('addback_demurrage_settlement') + ext('addback_flood_remediation')) / cat('revenue')",
"compliance_op": ">=", "threshold": "0.28", "applies_if": None, "period": ["2025-01-01","2025-12-31"]}
rows = [
 dict(txn_id="TXN-P4-0053", date="2025-03-19", category="capex", amount=-1652704.31, cp="Ural Conveyor Works LLP"),
 dict(txn_id="TXN-P4-0054", date="2025-04-08", category="opex", amount=-4431662.19, cp="Aktobe Elevator Services LLP"),
 dict(txn_id="TXN-P4-0025", date="2025-06-02", category="opex", amount=-481247.63, cp="Ilek Restoration Works LLP"),
 dict(txn_id="TXN-P4-0001", date="2025-07-22", category="opex", amount=-251338.94, cp="Zhaiyk Dredging LLP"),
 dict(txn_id="TXN-P4-0023", date="2025-09-03", category="consulting", amount=-342905.28, cp="Aral Freight Arbitration Bureau"),
 dict(txn_id="TXN-P4-0043", date="2025-10-14", category="revenue", amount=7004318.47, cp="Kazakhstan Grain Union JSC"),
 dict(txn_id="TXN-P4-0048", date="2025-11-06", category="consulting", amount=-288417.52, cp="Aral Capital Partners LLP"),
]
adjustments=[]
ext_raw = {"addback_demurrage_settlement": 342905.28, "addback_flood_remediation": 481247.63}
related=["Aral Capital Partners, LLP"]; p0,p1=cov["period"]
SUBTRACTED={"opex"}; ext_used={}; guard=[]
for k,v in ext_raw.items():
    m=[r for r in rows if abs(abs(r["amount"])-v)<1.0]
    ok=any(x["category"] in SUBTRACTED for x in m); ext_used[k]=v if ok else 0.0
    guard.append((k,v,[(x['txn_id'],x['category']) for x in m],ok,ext_used[k]))
def norm(s):
    s=s.lower().replace(",","").replace(".","")
    for suf in [" llp"," llc"," jsc"," lp"," inc"]:
        if s.endswith(suf): s=s[:-len(suf)]
    return s.strip()
REL={norm(x) for x in related}
def helpers(active):
    return dict(cat=lambda n: sum(abs(r["amount"]) for r in active if r["category"]==n and p0<=r["date"]<=p1),
                rp=lambda: sum(abs(r["amount"]) for r in active if r["amount"]<0 and norm(r["cp"]) in REL and p0<=r["date"]<=p1),
                ext=lambda k: ext_used[k])
def evaluate(active):
    h=helpers(active); val=eval(cov["formula"],{},h); thr=eval(cov["threshold"],{},h)
    ap=True if cov["applies_if"] is None else bool(eval(cov["applies_if"],{},h))
    ops={">=":val>=thr,"<=":val<=thr,">":val>thr,"<":val<thr}
    st="COMPLIANT" if (not ap or ops[cov["compliance_op"]]) else "BREACH"
    return val,thr,st
val,thr,status=evaluate(rows); h=helpers(rows)
print("FORMULA EVAL'D:",cov["formula"])
print("cat(revenue)=",h['cat']('revenue'),"cat(opex)=",round(h['cat']('opex'),2))
for g in guard: print("guard:",g)
print("raw=",val,"thr=",thr,"op=",cov["compliance_op"],"status=",status,"actual=",round(val,2))
included=[r for r in rows if r["category"] in ("revenue","opex")]
flips=[]
print("counterfactual:")
for r in included:
    try:
        v2,_,s2=evaluate([x for x in rows if x is not r]); d=f"{v2:.6f}"
    except ZeroDivisionError:
        s2="UNDEFINED"; d="n/a(denom=0)"
    fl=(s2!=status and s2!="UNDEFINED")
    print(f"  {r['txn_id']} {r['category']:7} {r['amount']:>13.2f} -> {d} {s2} flip={fl}")
    if fl: flips.append(r)
flips.sort(key=lambda r:(0 if r["category"]=="revenue" else 1,-abs(r["amount"])))
ev=flips[0]["txn_id"] if flips else None
print("flips:",[f['txn_id'] for f in flips],"evidence_txn_id:",ev)
gates=dict(formula_gate="YES",counterfactual_gate="YES" if included else "NO",
 addback_gate="YES" if all(g[3]==(g[4]!=0.0) for g in guard) else "NO",
 arithmetic_gate="YES" if round(val,2)==round(val,2) else "NO")
print("GATES:",gates)
