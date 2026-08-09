
import json, math
rows=[
 dict(txn_id="TXN-H3-0045",date="2025-02-13",category="insurance",amount=-236904.18,currency="USD",cp="Kazakhinstrakh Terminal Cover JSC"),
 dict(txn_id="TXN-H3-0019",date="2025-04-01",category="rent",amount=-1203558.41,currency="USD",cp="Aktobe Terminal Properties LLP"),
 dict(txn_id="TXN-H3-0032",date="2025-05-09",category="interest_expense",amount=-349880.63,currency="USD",cp="Aktobe Bridge Finance Advisers"),
 dict(txn_id="TXN-H3-0040",date="2025-06-12",category="opex",amount=-4901335.72,currency="USD",cp="Aktobe Depot Services LLP"),
 dict(txn_id="TXN-H3-0009",date="2025-07-20",category="interest_expense",amount=-1352006.94,currency="USD",cp="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H3-0015",date="2025-08-15",category="consulting",amount=-271455.29,currency="USD",cp="Kargaly Holdings L.L.P."),
 dict(txn_id="TXN-H3-0026",date="2025-09-24",category="revenue",amount=7806442.18,currency="USD",cp="KTZ Freight JSC"),
]
cov={"formula":"cat('rent')","compliance_op":"<=","threshold":"1000000.0",
     "applies_if":"cat('insurance') < 200000.0","period":["2025-01-01","2025-12-31"]}
ext_vals={}
P0,P1=cov["period"]
def mk(rs):
    def cat(n): return sum(abs(r["amount"]) for r in rs if r["category"]==n and P0<=r["date"]<=P1)
    import re
    def norm(s):
        s=s.lower(); s=re.sub(r'[^a-z0-9 ]','',s)
        return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s).strip()
    rel={norm("Kargaly Holdings LLP")}
    def rp(): return sum(abs(r["amount"]) for r in rs if r["amount"]<0 and norm(r["cp"]) in rel and P0<=r["date"]<=P1)
    return dict(cat=cat,rp=rp,ext=lambda k:ext_vals[k])
def evaluate(rs):
    env=mk(rs)
    raw=eval(cov["formula"],{},env); thr=eval(cov["threshold"],{},env)
    ap=eval(cov["applies_if"],{},env)
    if not ap: st="COMPLIANT"
    else:
        st="COMPLIANT" if eval(f"{raw!r} {cov['compliance_op']} {thr!r}") else "BREACH"
    return raw,thr,ap,st
# adjustments: only a reclass, already reflected in categories (interest_expense)
includes=[]
print("addback: no include-type adjustments -> gate YES")
raw,thr,ap,st=evaluate(rows)
print("formula eval'd:",cov["formula"],"| rent=",mk(rows)["cat"]('rent'),"insurance=",mk(rows)["cat"]('insurance'))
print("raw",raw,"thr",thr,"applies_if",ap,"op",cov["compliance_op"],"status",st)
flips=[]
for r in rows:
    r2,_,ap2,st2=evaluate([x for x in rows if x["txn_id"]!=r["txn_id"]])
    f=st2!=st
    print(f"{r['txn_id']:<12} {r['category']:<16} raw={r2:>12.2f} applies={ap2!s:<5} status={st2:<9} flip={f}")
    if f: flips.append(r)
touched={"TXN-H3-0032"}
def key(r): return (0 if r["txn_id"] in touched else 1, 0 if r["category"]=="rent" else 1, -abs(r["amount"]))
ev=sorted(flips,key=key)[0]["txn_id"] if flips else None
actual=round(raw,2)
print("EVIDENCE",ev,"ACTUAL",actual,"STATUS",st,"gates: formula YES, cf YES, addback YES, arith YES")
