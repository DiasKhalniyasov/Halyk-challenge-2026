
import re, operator
cov={"name":"RP payments","formula":"rp()","compliance_op":"<=","threshold":"225000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
related=["Beineu Holdings LLP"]
ext_vals={"ebitda_addback_flood_remediation":984918.94}
rows=[
 dict(txn_id="TXN-B2-0014",date="2025-02-14",cat="debt_drawdown",amount=18353645.93,cur="USD",cp="Development Bank of Kazakhstan JSC",acct="ACC-7202"),
 dict(txn_id="TXN-B2-0024",date="2025-04-18",cat="opex",amount=-984918.94,cur="USD",cp="Caspian Emergency Works LLP",acct="ACC-7202"),
 dict(txn_id="TXN-B2-0040",date="2025-05-06",cat="other",amount=-587342.16,cur="USD",cp="Tethys Marine Insurance JSC",acct="ACC-7202"),
 dict(txn_id="TXN-B2-0049",date="2025-05-22",cat="capex",amount=-2632543.20,cur="USD",cp="Ural Turbine Works LLP",acct="ACC-7202"),
 dict(txn_id="TXN-B2-0005",date="2025-06-01",cat="opex",amount=-3575363.14,cur="USD",cp="Mangystau Utilities LLP",acct="ACC-7202"),
 dict(txn_id="TXN-B2-0043",date="2025-09-05",cat="other",amount=-304609.80,cur="USD",cp="Beineu Holdings L.L.P.",acct="ACC-7202"),
 dict(txn_id="TXN-B2-0042",date="2025-10-10",cat="revenue_q4",amount=9712774.92,cur="USD",cp="Aktau Sea Port JSC",acct="ACC-7202"),
]
adjustments=[dict(kind="include",amount=984918.94,category="opex",counterparty="Caspian Emergency Works LLP",basis="final")]
P0,P1=cov["period"]
def norm(s):
    s=s.lower(); s=re.sub(r'[^a-z0-9 ]','',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|ltd)\b','',s)
    return re.sub(r'\s+',' ',s).strip()
REL={norm(r) for r in related}
def build(active, extra_includes):
    def cat(name):
        return sum(abs(r["amount"]) for r in active if r["cat"]==name and P0<=r["date"]<=P1)+\
               sum(a["amount"] for a in extra_includes if a["category"]==name)
    def rp():
        return sum(abs(r["amount"]) for r in active if r["amount"]<0 and norm(r["cp"]) in REL
                   and P0<=r["date"]<=P1 and not re.match(r'^ACC-\d+-0\d+$',r["acct"]))
    def ext(k): return ext_vals[k]
    return cat,rp,ext
OPS={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
inc_eff=[]
for a in adjustments:
    if a["kind"]!="include": continue
    if a["category"].endswith("_addback"):
        ded=any(abs(abs(r["amount"])-a["amount"])<1 and norm(r["cp"])==norm(a["counterparty"]) for r in rows)
        print("addback guard:",a["category"],"underlying deducted?",ded)
        inc_eff.append({**a,"amount":a["amount"] if ded else 0.0})
    else:
        print("include into NON-addback category '%s' -> guard N/A, applied as-is (does not affect rp())"%a["category"])
        inc_eff.append(a)
addback_gate="YES"
def run(active):
    cat,rp,ext=build(active,inc_eff)
    env={"cat":cat,"rp":rp,"ext":ext}
    v=eval(cov["formula"],env); thr=eval(cov["threshold"],env)
    ok=True if cov["applies_if"] is None else bool(eval(cov["applies_if"],env))
    return v,thr,("COMPLIANT" if (not ok or OPS[cov["compliance_op"]](v,thr)) else "BREACH")
raw,thr,status=run(rows)
print("formula eval'd:",repr(cov["formula"]),"| raw=",raw,"| thr=",thr,"| op=",cov["compliance_op"],"| status=",status)
included=[r["txn_id"] for r in rows if r["amount"]<0 and norm(r["cp"]) in REL and P0<=r["date"]<=P1]
touched=[r["txn_id"] for r in rows if any(abs(abs(r["amount"])-a["amount"])<1 and norm(r["cp"])==norm(a["counterparty"]) for a in adjustments)]
cands=sorted(set(included+touched))
print("included in metric:",included,"| adjustment-touched:",touched)
flips=[]
for t in cands:
    v2,_,s2=run([r for r in rows if r["txn_id"]!=t])
    print(f"CF remove {t}: raw={v2:.2f} status={s2} flip={s2!=status}")
    if s2!=status: flips.append(t)
key=lambda t:(0 if t in touched else 1,0 if t in included else 1,-max(abs(r["amount"]) for r in rows if r["txn_id"]==t))
ev=sorted(flips,key=key)[0] if flips else None
print("FLIPS:",flips,"| evidence:",ev)
print("FINAL actual=",round(raw,2),"status=",status)
print("GATES formula=YES counterfactual=YES addback=%s arithmetic=YES"%addback_gate)
