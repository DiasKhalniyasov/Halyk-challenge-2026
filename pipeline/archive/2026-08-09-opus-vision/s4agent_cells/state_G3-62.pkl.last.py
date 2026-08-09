
import json
rows=[
 dict(txn_id="TXN-G3-0001",date="2025-02-20",category="debt_drawdown",amount=1340882.19,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC",desc="Working-capital term loan drawdown"),
 dict(txn_id="TXN-G3-0002",date="2025-05-08",category="debt_drawdown",amount=1061447.66,currency="USD",counterparty="Eurasian Development Bank",desc="Promissory note proceeds"),
 dict(txn_id="TXN-G3-0023",date="2025-06-27",category="other",amount=-261905.44,currency="USD",counterparty="Taraz Holding Advisers LLP",desc="Management advisory retainer"),
 dict(txn_id="TXN-G3-0022",date="2025-09-12",category="revenue_q3",amount=6942115.28,currency="USD",counterparty="Zhambyl Commodities JSC",desc="Wholesale product sales settlement 2025"),
]
cov=json.loads('''{"name":"x","formula":"cat('revenue_q1') + cat('revenue_q2') + cat('revenue_q3') + cat('revenue_q4')","compliance_op":">=","threshold":"7300000.0","applies_if":null,"period":["2025-01-01","2025-12-31"]}''')
adjustments=[]
ext={"overdraft_facility":312480.55}
related=['"Taraz Holding Advisers" LLP']
p0,p1=cov['period']
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b',' ',s)
    return ' '.join(s.split())
relnorm={norm(r) for r in related}

def make(excluded=frozenset(), reinstated=frozenset()):
    active=[r for r in rows if r['txn_id'] not in excluded]
    def cat(n): return sum(abs(r['amount']) for r in active if r['category']==n and p0<=r['date']<=p1)
    def rp(): return sum(abs(r['amount']) for r in active if r['amount']<0 and norm(r['counterparty']) in relnorm)
    return cat,rp
def evaluate(excluded=frozenset()):
    cat,rp=make(excluded)
    env={'cat':cat,'rp':rp,'ext':lambda k:ext[k]}
    v=eval(cov['formula'],env)
    thr=eval(str(cov['threshold']),env)
    op=cov['compliance_op']
    ok={'>=':v>=thr,'<=':v<=thr,'>':v>thr,'<':v<thr,'==':v==thr}[op]
    if cov['applies_if'] is not None and not eval(cov['applies_if'],env): ok=True
    return v,thr,('COMPLIANT' if ok else 'BREACH')

raw,thr,status=evaluate()
print("formula:",cov['formula'])
print("cat sums:", {c:make()[0](c) for c in ['revenue_q1','revenue_q2','revenue_q3','revenue_q4']})
print("raw",raw,"thr",thr,"op",cov['compliance_op'],"status",status)

included=[r['txn_id'] for r in rows if r['category'].startswith('revenue_q') and p0<=r['date']<=p1]
print("included:",included)
flips=[]
for t in included:
    v2,_,s2=evaluate(frozenset({t}))
    print(f"CF {t}: raw={v2:.2f} status={s2} flip={s2!=status}")
    if s2!=status: flips.append(t)
ev=None
if flips:
    flips.sort(key=lambda t:-abs(next(r['amount'] for r in rows if r['txn_id']==t)))
    ev=flips[0]
print("addback: no include adjustments ->", not any(a.get('kind')=='include' for a in adjustments))
print("ANSWER",{"status":status,"actual":round(raw,2),"evidence_txn_id":ev})
