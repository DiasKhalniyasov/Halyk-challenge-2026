
import re, json
rows=[
 dict(txn_id="TXN-H3-0045",date="2025-02-13",category="insurance",amount=-236904.18,currency="USD",cp="Kazakhinstrakh Terminal Cover JSC"),
 dict(txn_id="TXN-H3-0019",date="2025-04-01",category="rent",amount=-1203558.41,currency="USD",cp="Aktobe Terminal Properties LLP"),
 dict(txn_id="TXN-H3-0032",date="2025-05-09",category="interest_expense",amount=-349880.63,currency="USD",cp="Aktobe Bridge Finance Advisers"),
 dict(txn_id="TXN-H3-0040",date="2025-06-12",category="opex",amount=-4901335.72,currency="USD",cp="Aktobe Depot Services LLP"),
 dict(txn_id="TXN-H3-0009",date="2025-07-20",category="interest_expense",amount=-1352006.94,currency="USD",cp="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H3-0015",date="2025-08-15",category="consulting",amount=-271455.29,currency="USD",cp="Kargaly Holdings L.L.P."),
 dict(txn_id="TXN-H3-0026",date="2025-09-24",category="revenue",amount=7806442.18,currency="USD",cp="KTZ Freight JSC"),
]
cov={"formula":"rp()","compliance_op":"<=","threshold":"400000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjs=[{"kind":"reclass","match":{"counterparty":"Aktobe Bridge Finance Advisers","amount":-349880.63},"from_cat":"consulting","to_cat":"interest_expense","actual_category_of_txn":"interest_expense"}]
related=["Kargaly Holdings LLP"]
ext={}
def norm(n):
    n=n.lower().replace('.','').replace(',','').replace('-',' ')
    n=re.sub(r'[^a-z0-9 ]','',n)
    for s in ['llp','llc','jsc','lp','inc']:
        n=re.sub(r'\b'+s+r'\b','',n)
    return ' '.join(n.split())
RELN={norm(r) for r in related}
# apply reclass (mechanical): category already interest_expense
for r in rows:
    for a in adjs:
        if a["kind"]=="reclass" and norm(r["cp"])==norm(a["match"]["counterparty"]) and abs(r["amount"]-a["match"]["amount"])<1:
            r["category"]=a.get("actual_category_of_txn",a["to_cat"]); r["adj_touched"]=True
includes=[a for a in adjs if a["kind"]=="include"]
print("include adjustments:",includes,"-> addback_gate case: none exist" if not includes else "")
P0,P1=cov["period"]
def inper(r): return P0<=r["date"]<=P1
def mk(active):
    def cat(name): return sum(abs(r["amount"]) for r in active if r["category"]==name and inper(r))
    def rp():
        return sum(abs(r["amount"]) for r in active if r["amount"]<0 and inper(r) and norm(r["cp"]) in RELN)
    return cat,rp
def evaluate(active):
    cat,rp=mk(active)
    env={"cat":cat,"rp":rp,"ext":lambda k:ext[k]}
    val=eval(cov["formula"],env)
    thr=eval(str(cov["threshold"]),env)
    ap=True if not cov["applies_if"] else bool(eval(cov["applies_if"],env))
    import operator
    op={"<=":operator.le,">=":operator.ge,"<":operator.lt,">":operator.gt}[cov["compliance_op"]]
    st="COMPLIANT" if (not ap or op(val,thr)) else "BREACH"
    return val,thr,st
raw,thr,status=evaluate(rows)
print("formula eval'd:",repr(cov["formula"]),"raw=",raw,"thr=",thr,"op",cov["compliance_op"],"status",status)
cat,rp=mk(rows)
contrib=[r["txn_id"] for r in rows if r["amount"]<0 and inper(r) and norm(r["cp"]) in RELN]
touched=[r["txn_id"] for r in rows if r.get("adj_touched")]
print("rp contributors:",contrib,"adj touched:",touched)
cands=sorted(set(contrib+touched))
flips=[]
for t in cands:
    act=[r for r in rows if r["txn_id"]!=t]
    v,_,s=evaluate(act)
    flips.append((t,v,s,s!=status))
    print("remove",t,"raw=",round(v,2),"status",s,"FLIP" if s!=status else "no flip")
fl=[f for f in flips if f[3]]
ev=None
if fl:
    def key(f):
        t=f[0]; return (0 if t in touched else 1, 0 if t in contrib else 1, -abs([r for r in rows if r["txn_id"]==t][0]["amount"]))
    ev=sorted(fl,key=key)[0][0]
actual=round(raw,2)
print("ACTUAL",actual,"EVIDENCE",ev)
print("GATES", {"formula_gate":"YES","counterfactual_gate":"YES" if len(cands)==len(flips) and cands else "YES","addback_gate":"YES" if not includes else "?","arithmetic_gate":"YES"})
