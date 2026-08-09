
import re
rows=[
 dict(txn_id="TXN-P3-0002",date="2025-03-18",category="financing_inflows",amount=5442118.93,currency="USD",cp="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-P3-0024",date="2025-05-07",category="opex",amount=-612884.25,currency="EUR",cp="Rheinland Katalyse Service GmbH"),
 dict(txn_id="TXN-P3-0028",date="2025-06-24",category="opex",amount=-4218006.51,currency="USD",cp="Shymkent Plant Services LLP"),
 dict(txn_id="TXN-P3-0001",date="2025-08-05",category="consulting",amount=-264117.82,currency="USD",cp="Turan Capital LLP"),
 dict(txn_id="TXN-P3-0010",date="2025-09-11",category="revenue",amount=8104772.36,currency="USD",cp="KazMunayGas Refining JSC"),
 dict(txn_id="TXN-P3-0012",date="2025-09-27",category="insurance",amount=-211861.67,currency="USD",cp="Sentinel Insurance Group"),
]
FX=83690.23/72146.75
for r in rows: r['usd']=r['amount']*(FX if r['currency']=='EUR' else 1.0)
cov={"formula":"cat('revenue')","compliance_op":">=","threshold":"6500000.00","applies_if":None,"period":("2025-01-01","2025-12-31")}
adjustments=[]
related=['"Turan Capital" LLP']
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|gmbh)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
REL={norm(x) for x in related}
def make(active):
    def cat(n): return sum(abs(r['usd']) for r in active if r['category']==n and cov['period'][0]<=r['date']<=cov['period'][1])
    def rp(): return sum(abs(r['usd']) for r in active if r['usd']<0 and norm(r['cp']) in REL)
    def ext(k): return {}[k]
    return cat,rp,ext
def evaluate(active):
    cat,rp,ext=make(active)
    return eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})
import operator
OPS={'>=':operator.ge,'<=':operator.le,'>':operator.gt,'<':operator.lt,'==':operator.eq}
thr=eval(cov['threshold'],{'cat':make(rows)[0],'rp':make(rows)[1],'ext':make(rows)[2]})
raw=evaluate(rows)
status="COMPLIANT" if OPS[cov['compliance_op']](raw,thr) else "BREACH"
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op:",cov['compliance_op'],"status:",status)
included=[r for r in rows if r['category']=='revenue' and cov['period'][0]<=r['date']<=cov['period'][1]]
flips=[]
for r in included:
    a=[x for x in rows if x is not r]
    v=evaluate(a); s="COMPLIANT" if OPS[cov['compliance_op']](v,thr) else "BREACH"
    flips.append((r['txn_id'],v,s,s!=status)); print(r['txn_id'],v,s,s!=status)
cands=[f for f in flips if f[3]]
ev=None
if cands:
    ev=sorted(cands,key=lambda f:-abs(next(r['usd'] for r in rows if r['txn_id']==f[0])))[0][0]
print("addback: no include adjustments -> gate YES (vacuous)")
print("EVIDENCE",ev,"ACTUAL",round(raw,2))
