
import json,re
cov={"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=","threshold":"400000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
EURUSD=83690.23/72146.75
rows=[
 dict(txn_id="TXN-P3-0002",date="2025-03-18",category="financing_inflows",amount=5442118.93,currency="USD",cp="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-P3-0024",date="2025-05-07",category="opex",amount=-612884.25,currency="EUR",cp="Rheinland Katalyse Service GmbH"),
 dict(txn_id="TXN-P3-0028",date="2025-06-24",category="opex",amount=-4218006.51,currency="USD",cp="Shymkent Plant Services LLP"),
 dict(txn_id="TXN-P3-0001",date="2025-08-05",category="consulting",amount=-264117.82,currency="USD",cp="Turan Capital LLP"),
 dict(txn_id="TXN-P3-0010",date="2025-09-11",category="revenue",amount=8104772.36,currency="USD",cp="KazMunayGas Refining JSC"),
 dict(txn_id="TXN-P3-0012",date="2025-09-27",category="insurance",amount=-211861.67,currency="USD",cp="Sentinel Insurance Group"),
]
adjustments=[]
related=['"Turan Capital" LLP']
def usd(r): return r['amount']*(EURUSD if r['currency']=='EUR' else 1.0)
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    toks=[t for t in s.split() if t not in ('llp','llc','jsc','lp','inc','ltd','gmbh')]
    return ' '.join(toks)
RELN={norm(x) for x in related}
p0,p1=cov['period']
def inper(r): return p0<=r['date']<=p1
def mk(active):
    def cat(name): return sum(abs(usd(r)) for r in active if r['category']==name and inper(r))
    def rp(): return sum(abs(usd(r)) for r in active if inper(r) and usd(r)<0 and norm(r['cp']) in RELN)
    def ext(k): return {}[k]
    return cat,rp,ext
def compute(active):
    cat,rp,ext=mk(active)
    return eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})
raw=compute(rows)
thr=eval(cov['threshold'])
def stat(v): return "COMPLIANT" if (v<=thr if cov['compliance_op']=='<=' else v>=thr) else "BREACH"
base=stat(raw)
print("formula eval'd:",repr(cov['formula']),"raw=",raw,"thr=",thr,"op",cov['compliance_op'],"status",base)
print("rp members:",[(r['txn_id'],r['cp'],usd(r)) for r in rows if inper(r) and usd(r)<0 and norm(r['cp']) in RELN])
included=[r['txn_id'] for r in rows if inper(r) and usd(r)<0 and norm(r['cp']) in RELN]
flips=[]
for r in rows:
    v=compute([x for x in rows if x is not r]); s=stat(v)
    flips.append((r['txn_id'],r['txn_id'] in included,round(v,2),s,s!=base))
    print("CF",flips[-1])
cands=[f for f in flips if f[4] and f[1]]
ev=None
if cands: ev=sorted(cands,key=lambda f:-abs(next(usd(r) for r in rows if r['txn_id']==f[0])))[0][0]
cf_gate="YES"; add_gate="YES (no include adjustments)"
print("actual",round(raw,2),"evidence",ev,"addback:",add_gate)
