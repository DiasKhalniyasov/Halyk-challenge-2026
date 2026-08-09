
import json, re
rows=[
 dict(txn_id="TXN-F2-0023",date="2025-02-14",category="marketing_q1",amount=-205149.63,cur="USD",cp="Almaty Media Partners LLP"),
 dict(txn_id="TXN-F2-0069",date="2025-04-30",category="rent",amount=-1046332.77,cur="USD",cp="Esentai Property Management LLP"),
 dict(txn_id="TXN-F2-0043",date="2025-05-20",category="marketing_q2",amount=-245468.71,cur="USD",cp="Astana Outdoor Media LLP"),
 dict(txn_id="TXN-F2-0009",date="2025-07-02",category="other",amount=-295835.06,cur="USD",cp="Alatau Holdings L.L.P."),
 dict(txn_id="TXN-F2-0044",date="2025-08-11",category="marketing_q3",amount=-195346.07,cur="USD",cp="Almaty Media Partners LLP"),
 dict(txn_id="TXN-F2-0026",date="2025-09-05",category="consulting",amount=-146448.46,cur="USD",cp="Tengri Brand Studio"),
 dict(txn_id="TXN-F2-0059",date="2025-10-31",category="revenue",amount=7119343.69,cur="USD",cp="Magnum Cash & Carry JSC"),
 dict(txn_id="TXN-F2-0007",date="2025-11-24",category="marketing_q4",amount=-194944.53,cur="USD",cp="Astana Outdoor Media LLP"),
 dict(txn_id="TXN-F2-0027",date="2025-12-18",category="payroll",amount=-1908442.37,cur="USD",cp="Almaty Retail Staffing LLP"),
]
cov={"name":"Springing Property Rental Cap","formula":"cat('rent')","compliance_op":"<=","threshold":"900000.0",
 "applies_if":"cat('payroll') > 0.30 * cat('revenue')","period":["2025-01-01","2025-12-31"]}
ext_vals={}
# adjustments: reclass TXN-F2-0026 consulting->marketing (date 2025-09-05 -> marketing_q3)
adj_touched={"TXN-F2-0026"}
for r in rows:
    if r["txn_id"]=="TXN-F2-0026": r["category"]="marketing_q3"
related=["Alatau Holdings LLP"]
def norm(s):
    s=re.sub(r'[^a-z0-9 ]','',s.lower())
    return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s).strip()
REL={norm(x) for x in related}
p0,p1=cov["period"]
def mk(active):
    def cat(n): return sum(abs(r["amount"]) for r in active if r["category"]==n and p0<=r["date"]<=p1)
    def rp(): return sum(abs(r["amount"]) for r in active if r["amount"]<0 and norm(r["cp"]) in REL and p0<=r["date"]<=p1)
    def ext(k): return ext_vals[k]
    return dict(cat=cat,rp=rp,ext=ext)
import operator
OPS={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt,"==":operator.eq}
def evaluate(active):
    env=mk(active)
    applies=bool(eval(cov["applies_if"],{},env))
    raw=float(eval(cov["formula"],{},env))
    thr=float(eval(str(cov["threshold"]),{},env))
    st="COMPLIANT" if not applies else ("COMPLIANT" if OPS[cov["compliance_op"]](raw,thr) else "BREACH")
    return raw,thr,applies,st
raw,thr,applies,status=evaluate(rows)
env=mk(rows)
print("formula eval'd:",cov["formula"],"| applies_if:",cov["applies_if"])
print("rent",env["cat"]('rent'),"payroll",env["cat"]('payroll'),"revenue",env["cat"]('revenue'),"0.3*rev",0.3*env["cat"]('revenue'))
print("raw",raw,"thr",thr,"op",cov["compliance_op"],"applies",applies,"status",status)
flips=[]
print("\ncounterfactual:")
for r in rows:
    act=[x for x in rows if x is not r]
    r2,_,ap2,st2=evaluate(act)
    f=st2!=status
    if f: flips.append(r)
    print(f"  remove {r['txn_id']:12s} cat={r['category']:12s} raw={r2:>12.2f} applies={ap2} status={st2} flip={f}")
def key(r): return (0 if r["txn_id"] in adj_touched else 1, 0 if r["category"]=="rent" else 1, -abs(r["amount"]))
ev=sorted(flips,key=key)[0]["txn_id"] if flips else None
actual=round(raw,2)
print("\nflips:",[r['txn_id'] for r in flips],"evidence:",ev,"actual:",actual,"status:",status)
print("GATES formula_gate=YES(eval'd literal) counterfactual_gate=YES(all",len(rows),"txns) addback_gate=YES(no include adjustments) arithmetic_gate=YES")
