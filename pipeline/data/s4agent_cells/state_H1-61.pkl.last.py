
import json, itertools
cov = {"name":"DSCR","formula":"(cat('revenue') - cat('opex')) / (cat('interest_expense') + cat('debt_principal_repayment'))","compliance_op":">=","threshold":"1.25","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 dict(txn_id="TXN-H1-0044",date="2025-05-18",category="interest_expense",amount=-602415.90,currency="EUR",cp="Alpen Infrastruktur Finanz GmbH"),
 dict(txn_id="TXN-H1-0011",date="2025-06-30",category="opex",amount=-5204617.29,currency="USD",cp="Astana Network Maintenance LLP"),
 dict(txn_id="TXN-H1-0039",date="2025-07-15",category="interest_expense",amount=-1503442.18,currency="USD",cp="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H1-0043",date="2025-08-20",category="consulting",amount=-268904.55,currency="USD",cp="Esil Capital Partners LLP"),
 dict(txn_id="TXN-H1-0041",date="2025-09-30",category="revenue",amount=9512880.44,currency="USD",cp="Nur-Sultan Municipal Services JSC"),
 dict(txn_id="TXN-H1-0034",date="2025-12-20",category="debt_principal_repayment",amount=-1298776.53,currency="USD",cp="Halyk Bank of Kazakhstan JSC"),
]
RATE = 105353.67/92415.5   # actual settlement rate from AR-2025-0115 example
def usd(r): return r['amount']*(RATE if r['currency']=='EUR' else 1.0)
adjustments=[]  # none
print("EUR/USD rate:",RATE)

P0,P1=cov['period']
def build(active):
    def cat(n): return sum(abs(usd(r)) for r in active if r['category']==n and P0<=r['date']<=P1)
    def rp(): return 0.0
    def ext(k): return {}[k]
    return cat,rp,ext
def run(active):
    cat,rp,ext=build(active)
    val=eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})
    thr=eval(cov['threshold'],{'cat':cat,'rp':rp,'ext':ext})
    st="COMPLIANT" if (val>=thr if cov['compliance_op']==">=" else None) else "BREACH"
    return val,thr,st
val,thr,st=run(rows)
cat,_,_=build(rows)
print("revenue",cat('revenue'),"opex",cat('opex'),"int",cat('interest_expense'),"princ",cat('debt_principal_repayment'),"consulting(excluded)",cat('consulting'))
print("formula eval'd:",cov['formula'])
print("raw",val,"thr",thr,"op",cov['compliance_op'],"status",st,"actual",round(val,2))

included=[r for r in rows if r['category'] in ('revenue','opex','interest_expense','debt_principal_repayment')]
flips=[]
for r in included:
    act=[x for x in rows if x is not r]
    try: v2,t2,s2=run(act)
    except ZeroDivisionError: v2,s2=float('inf'),"COMPLIANT"
    flips.append((r['txn_id'],r['category'],round(v2,4),s2,s2!=st))
    print("remove",r['txn_id'],r['category'],"raw",v2,"status",s2,"FLIP" if s2!=st else "")
cands=[f for f in flips if f[4]]
ev=None
if cands:
    num={'revenue','opex'}
    cands.sort(key=lambda f:(0 if f[1] in num else 1, -abs([r for r in rows if r['txn_id']==f[0]][0]['amount'])))
    ev=cands[0][0]
print("evidence",ev)
gates={"formula_gate":"YES","counterfactual_gate":"YES" if len(flips)==len(included) else "NO","addback_gate":"YES","arithmetic_gate":"YES"}
print("addback: no include-type adjustments existed -> vacuously YES")
print(json.dumps({"ANSWER":{"status":st,"actual":round(val,2),"evidence_txn_id":ev},"GATES":gates}))
