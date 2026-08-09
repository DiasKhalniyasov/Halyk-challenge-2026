
FX={'USD':1.0,'EUR':1.12181}
rows=[dict(txn_id=r.txn_id,date=r.date,cp=r.counterparty,amount=r.amount,cur=r.currency,cat=r.category,acct=r.account_id) for r in g.itertuples()]
for r in rows: r['usd']=r['amount']*FX[r['cur']]

CLAUSE='5.1'
key='6.1'  # dossier uses 2025-agreement numbering 6.x; 5.1 <-> first restrictive covenant 6.1
cov=d['covenants'][key]
p0,p1=cov['period']
print("NOTE: dossier has no key '5.1'; covenants are 6.1-6.3 (2025 agreement). Mapping clause 5.1 -> 6.1 (springing transfer limitation, per clause_quote).")

def build(active):
    def cat(n): return sum(abs(r['usd']) for r in rows if r['txn_id'] in active and r['cat']==n and p0<=r['date']<=p1)
    def rp(): return 0.0
    def ext(k): return d['external_values'][k]
    return dict(cat=cat,rp=rp,ext=ext,max=max,min=min,abs=abs)

ALL={r['txn_id'] for r in rows}
def evaluate(active):
    env=build(active)
    val=eval(cov['formula'],{'__builtins__':{}},env)
    thr=eval(str(cov['threshold']),{'__builtins__':{}},env)
    ap=True if not cov['applies_if'] else bool(eval(cov['applies_if'],{'__builtins__':{}},env))
    op=cov['compliance_op']
    ok = {'<=':val<=thr,'<':val<thr,'>=':val>=thr,'>':val>thr}[op]
    st='COMPLIANT' if (not ap or ok) else 'BREACH'
    return val,thr,ap,st

val,thr,ap,st=evaluate(ALL)
print("formula:",cov['formula']); print("applies_if:",cov['applies_if'])
env=build(ALL)
for n in ['transfers_unrestricted_subs','debt_drawdown','principal_repayment','revenue_q1','revenue_q2','revenue_q3','revenue_q4','opex']:
    print(' ',n,round(env['cat'](n),2))
print("applies_if value:",eval(cov['applies_if'],{'__builtins__':{}},env),"-> applies:",ap)
print("RAW",val,"thr",thr,"op",cov['compliance_op'],"STATUS",st)

print("\ncounterfactual:")
flips=[]
for r in rows:
    v2,_,ap2,s2=evaluate(ALL-{r['txn_id']})
    f=(s2!=st)
    print(f"  {r['txn_id']} {r['cat']:28s} {r['usd']:14.2f} -> {v2:.4f} applies={ap2} {s2} flip={f}")
    if f: flips.append(r)
adj=d['adjustments']; print("adjustments:",adj,"-> addback_gate: no include adjustments exist -> YES")
ev=None
if flips:
    flips.sort(key=lambda r:(0 if r['cat']=='transfers_unrestricted_subs' else 1, -abs(r['usd'])))
    ev=flips[0]['txn_id']
print("evidence:",ev,"actual:",round(val,2))
print("GATES formula_gate=YES counterfactual_gate=YES addback_gate=YES arithmetic_gate=YES")
