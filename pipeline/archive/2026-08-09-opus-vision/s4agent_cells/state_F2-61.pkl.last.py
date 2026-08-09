
import json
rows = [
 dict(txn_id="TXN-F2-0023", date="2025-02-14", category="marketing_q1", amount=-205149.63, currency="USD", cp="Almaty Media Partners LLP"),
 dict(txn_id="TXN-F2-0069", date="2025-04-30", category="rent", amount=-1046332.77, currency="USD", cp="Esentai Property Management LLP"),
 dict(txn_id="TXN-F2-0043", date="2025-05-20", category="marketing_q2", amount=-245468.71, currency="USD", cp="Astana Outdoor Media LLP"),
 dict(txn_id="TXN-F2-0009", date="2025-07-02", category="other", amount=-295835.06, currency="USD", cp="Alatau Holdings L.L.P."),
 dict(txn_id="TXN-F2-0044", date="2025-08-11", category="marketing_q3", amount=-195346.07, currency="USD", cp="Almaty Media Partners LLP"),
 dict(txn_id="TXN-F2-0026", date="2025-09-05", category="consulting", amount=-146448.46, currency="USD", cp="Tengri Brand Studio"),
 dict(txn_id="TXN-F2-0059", date="2025-10-31", category="revenue", amount=7119343.69, currency="USD", cp="Magnum Cash & Carry JSC"),
 dict(txn_id="TXN-F2-0007", date="2025-11-24", category="marketing_q4", amount=-194944.53, currency="USD", cp="Astana Outdoor Media LLP"),
 dict(txn_id="TXN-F2-0027", date="2025-12-18", category="payroll", amount=-1908442.37, currency="USD", cp="Almaty Retail Staffing LLP"),
]
cov = {"formula":"max(cat('marketing_q1'), cat('marketing_q2'), cat('marketing_q3'), cat('marketing_q4'))",
 "compliance_op":"<=","threshold":"300000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjustments=[{"kind":"reclass","match":{"counterparty":"Tengri Brand Studio","amount":146448.46},
  "from_cat":"consulting","to_cat":"marketing","basis":"final"}]

def qcat(d):
    m=int(d[5:7]); return "marketing_q%d"%((m-1)//3+1)

# apply reclass: consulting -> marketing (quarter-split per category defs)
for r in rows:
    for a in adjustments:
        if a["kind"]=="reclass" and r["cp"]==a["match"]["counterparty"] and abs(abs(r["amount"])-a["match"]["amount"])<1:
            r["category"]=qcat(r["date"]); r["adj"]=True
print("after reclass TXN-F2-0026 ->", [r for r in rows if r["txn_id"]=="TXN-F2-0026"])

P0,P1=cov["period"]
def build(excl=frozenset()):
    def cat(n): return sum(abs(r["amount"]) for r in rows if r["txn_id"] not in excl and r["category"]==n and P0<=r["date"]<=P1)
    def rp():
        rel={"alatau holdings"}
        def norm(s):
            s=s.lower().replace(".","").replace(",","")
            for suf in ["llp","llc","jsc","lp","inc"]:
                s=" ".join(w for w in s.split() if w!=suf)
            return s.strip()
        return sum(abs(r["amount"]) for r in rows if r["txn_id"] not in excl and r["amount"]<0 and norm(r["cp"]) in rel)
    return dict(cat=cat, rp=rp, ext=lambda k:{}[k], max=max, min=min, abs=abs)

env=build()
raw=eval(cov["formula"], env)
thr=eval(str(cov["threshold"]), env)
op=cov["compliance_op"]
def stat(v): return "COMPLIANT" if eval(f"v {op} thr",{"v":v,"thr":thr}) else "BREACH"
st=stat(raw)
for q in ["marketing_q1","marketing_q2","marketing_q3","marketing_q4"]:
    print(q, env["cat"](q))
print("FORMULA:",cov["formula"],"RAW:",raw,"THR:",thr,"OP:",op,"STATUS:",st)

included=[r["txn_id"] for r in rows if r["category"].startswith("marketing_q")]
flips=[]
for t in included:
    r2=eval(cov["formula"], build(frozenset([t])))
    s2=stat(r2); flips.append((t,r2,s2,s2!=st))
    print("CF",t,round(r2,2),s2,"FLIP" if s2!=st else "-")
cands=[f for f in flips if f[3]]
def key(f):
    r=[x for x in rows if x["txn_id"]==f[0]][0]
    return (0 if r.get("adj") else 1, 0, -abs(r["amount"]))
ev=sorted(cands,key=key)[0][0] if cands else None
addback_gate="YES"  # no include-type adjustments
print("includes present:", [a for a in adjustments if a["kind"]=="include"], "-> addback_gate", addback_gate)
print("EVIDENCE:",ev,"ACTUAL:",round(raw,2))
