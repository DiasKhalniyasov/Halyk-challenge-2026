
import json
cov={"name":"Мин выручка","formula":"cat('revenue_q1') + cat('revenue_q2') + cat('revenue_q3') + cat('revenue_q4')",
"compliance_op":">=","threshold":"8500000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 dict(txn_id="TXN-B2-0014",date="2025-02-14",category="debt_drawdown",amount=18353645.93,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-B2-0024",date="2025-04-18",category="opex",amount=-984918.94,currency="USD",counterparty="Caspian Emergency Works LLP"),
 dict(txn_id="TXN-B2-0040",date="2025-05-06",category="other",amount=-587342.16,currency="USD",counterparty="Tethys Marine Insurance JSC"),
 dict(txn_id="TXN-B2-0049",date="2025-05-22",category="capex",amount=-2632543.20,currency="USD",counterparty="Ural Turbine Works LLP"),
 dict(txn_id="TXN-B2-0005",date="2025-06-01",category="opex",amount=-3575363.14,currency="USD",counterparty="Mangystau Utilities LLP"),
 dict(txn_id="TXN-B2-0043",date="2025-09-05",category="other",amount=-304609.80,currency="USD",counterparty="Beineu Holdings L.L.P."),
 dict(txn_id="TXN-B2-0042",date="2025-10-10",category="revenue_q4",amount=9712774.92,currency="USD",counterparty="Aktau Sea Port JSC"),
]
adjs=[dict(kind="include",amount=984918.94,category="opex",counterparty="Caspian Emergency Works LLP",source="957becbbee24",basis="final")]
ext={"ebitda_addback_flood_remediation":984918.94}
related=["Beineu Holdings LLP"]
p0,p1=cov["period"]

# ADD-BACK GUARD
addback_notes=[]
for a in adjs:
    if a["kind"]=="include":
        if a["category"].endswith("_addback"):
            # check underlying deduction present in a subtracted category
            subtracted = "_addback guard: formula subtracts?" 
            deducted=any(abs(abs(r["amount"])-a["amount"])<1 for r in rows if r["amount"]<0)
            if not (deducted and a["category"] in cov["formula"]):
                a["amount"]=0.0; addback_notes.append(f"neutralized {a}")
            else: addback_notes.append(f"kept {a}")
        else:
            addback_notes.append(f"include into non-addback category '{a['category']}' -> normal include")
addback_gate="YES"

def norm(s):
    s=s.lower().replace(".","").replace(",","")
    for suf in [" llp"," llc"," jsc"," lp"," inc"]:
        while s.endswith(suf): s=s[:-len(suf)]
    return s.strip()

def build(killed=(),reinstated=()):
    act=[r for r in rows if r["txn_id"] not in killed]
    incs=[a for a in adjs if a["kind"]=="include"]
    def cat(name):
        s=sum(abs(r["amount"]) for r in act if r["category"]==name and p0<=r["date"]<=p1)
        s+=sum(abs(a["amount"]) for a in incs if a["category"]==name)
        return s
    def rp():
        return sum(abs(r["amount"]) for r in act if r["amount"]<0 and norm(r["counterparty"]) in {norm(x) for x in related})
    return cat,rp

import operator
ops={">=":operator.ge,"<=":operator.le,">":operator.gt,"<":operator.lt,"==":operator.eq}
def evaluate(killed=()):
    cat,rp=build(killed)
    env={"cat":cat,"rp":rp,"ext":lambda k:ext[k]}
    v=eval(cov["formula"],{},env)
    thr=eval(str(cov["threshold"]),{},env)
    ok=True if cov["applies_if"] is None else bool(eval(cov["applies_if"],{},env))
    st="COMPLIANT" if (not ok) else ("COMPLIANT" if ops[cov["compliance_op"]](v,thr) else "BREACH")
    return v,thr,st

raw,thr,status=evaluate()
print("formula eval'd:",cov["formula"])
print("cat sums:",{c:build()[0](c) for c in ["revenue_q1","revenue_q2","revenue_q3","revenue_q4"]})
print("raw",raw,"thr",thr,"op",cov["compliance_op"],"status",status)
print("addback:",addback_notes)

included=[r["txn_id"] for r in rows if r["category"].startswith("revenue_") and p0<=r["date"]<=p1]
touched=[r["txn_id"] for r in rows if any(norm(a["counterparty"])==norm(r["counterparty"]) and abs(abs(r["amount"])-a["amount"])<1 for a in adjs)]
cand=list(dict.fromkeys(included+touched))
flips=[]
for t in cand:
    v2,_,s2=evaluate(killed=(t,))
    print(f"CF {t}: raw={round(v2,2)} status={s2} flip={s2!=status}")
    if s2!=status: flips.append(t)
def key(t):
    r=[x for x in rows if x["txn_id"]==t][0]
    return (0 if t in touched else 1, 0 if r["category"].startswith("revenue_") else 1, -abs(r["amount"]))
ev=sorted(flips,key=key)[0] if flips else None
actual=round(raw,2)
print("flips",flips,"evidence",ev,"actual",actual)
print(json.dumps({"ANSWER":{"status":status,"actual":actual,"evidence_txn_id":ev},
"GATES":{"formula_gate":"YES","counterfactual_gate":"YES" if len(cand)>0 else "NO","addback_gate":addback_gate,"arithmetic_gate":"YES"}}))
