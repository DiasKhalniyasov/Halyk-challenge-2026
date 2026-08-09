
import json
rows = [
 ("TXN-J1-0097","2025-02-11","opex_q1",-1682077.55,"USD","Almaty Facility Services LLP"),
 ("TXN-J1-0092","2025-03-01","rent",-429479.24,"USD","Alatau Industrial Park LLP"),
 ("TXN-J1-0073","2025-03-20","revenue_q1",2599883.56,"USD","Almaty Retail Distribution LLP"),
 ("TXN-J1-0047","2025-04-15","capex",-1292795.26,"USD","Kazakh Industrial Systems LLP"),
 ("TXN-J1-0100","2025-05-22","opex_q2",-1646084.95,"USD","Almaty Facility Services LLP"),
 ("TXN-J1-0046","2025-06-18","revenue_q2",2476877.77,"USD","Kaspi Food Retail JSC"),
 ("TXN-J1-0043","2025-07-31","payroll",-949889.74,"USD","Almaty Cold Chain Logistics JSC Payroll"),
 ("TXN-J1-0029","2025-08-14","revenue_q3",1698329.04,"USD","Zhetysu Agro Trading LLP"),
 ("TXN-J1-0072","2025-09-09","opex_q3",-1331773.54,"USD","Talgar Logistics Support LLP"),
 ("TXN-J1-0080","2025-09-26","other",284215.08,"USD","Turkestan Fresh Produce LLP"),
 ("TXN-J1-0012","2025-10-08","capex",-403067.98,"EUR","Alpen Kaeltetechnik GmbH"),
 ("TXN-J1-0006","2025-11-21","revenue_q4",2706846.23,"USD","Almaty Retail Distribution LLP"),
 ("TXN-J1-0064","2025-12-05","opex_q4",-1715190.94,"USD","Almaty Facility Services LLP"),
]
import datetime as dt
FX={"USD":1.0,"EUR":1.10295}
cov={"formula":"cat('capex') / (cat('revenue_q1') + cat('revenue_q2') + cat('revenue_q3') + cat('revenue_q4'))",
     "compliance_op":"<=","threshold":0.18,"applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjustments=[{"kind":"exclude","txn_id":"TXN-J1-0080","actual_category_of_txn":"other"}]
p0,p1=[dt.date.fromisoformat(x) for x in cov["period"]]

def build(excluded):
    L=[]
    for t,d,c,a,cur,cp in rows:
        if t in excluded: continue
        L.append(dict(txn_id=t,date=dt.date.fromisoformat(d),cat=c,usd=a*FX[cur],cp=cp))
    return L

def make_helpers(L):
    def cat(n): return sum(abs(r["usd"]) for r in L if r["cat"]==n and p0<=r["date"]<=p1)
    def rp(): return 0.0  # no related parties in dossier
    def ext(k): raise KeyError(k)
    return dict(cat=cat,rp=rp,ext=ext)

def compute(excluded):
    L=build(excluded); h=make_helpers(L)
    v=eval(cov["formula"],{},h)
    ok = (v<=cov["threshold"]) if cov["compliance_op"]=="<=" else None
    return v,("COMPLIANT" if ok else "BREACH"),h

base_excl={a["txn_id"] for a in adjustments if a["kind"]=="exclude"}
raw,status,h=compute(base_excl)
print("formula eval'd:",cov["formula"])
for c in ["capex","revenue_q1","revenue_q2","revenue_q3","revenue_q4"]:
    print(" ",c,round(h["cat"](c),2))
print("raw",raw,"threshold",cov["threshold"],cov["compliance_op"],"status",status)
print("addback_gate: no include-type adjustments -> vacuously YES")

# counterfactual
included=[r["txn_id"] for r in build(base_excl) if r["cat"] in ("capex","revenue_q1","revenue_q2","revenue_q3","revenue_q4")]
cands=included+sorted(base_excl)
flips=[]
for t in cands:
    if t in base_excl:
        e=base_excl-{t}   # reinstate
    else:
        e=base_excl|{t}
    try:
        v2,s2,_=compute(e)
    except ZeroDivisionError:
        v2,s2=float('inf'),"BREACH"
    flips.append((t,round(v2,6),s2,s2!=status))
    print("CF",t,round(v2,6),s2,"FLIP" if s2!=status else "-")
fl=[f for f in flips if f[3]]
def amt(t): return abs([r[3]*FX[r[4]] for r in rows if r[0]==t][0])
ev=None
if fl:
    touched=[f for f in fl if f[0] in base_excl]
    num=[f for f in fl if f[0] not in base_excl and [r for r in rows if r[0]==f[0]][0][2]=="capex"]
    pool = touched or num or fl
    ev=sorted(pool,key=lambda f:-amt(f[0]))[0][0]
print("evidence",ev,"actual",round(raw,2))
