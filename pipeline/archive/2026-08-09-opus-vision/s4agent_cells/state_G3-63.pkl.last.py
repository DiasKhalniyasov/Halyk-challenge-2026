
import re, json
rows=[
 dict(txn_id="TXN-G3-0001",date="2025-02-20",category="debt_drawdown",amount=1340882.19,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC",account_id="ACC-7403"),
 dict(txn_id="TXN-G3-0002",date="2025-05-08",category="debt_drawdown",amount=1061447.66,currency="USD",counterparty="Eurasian Development Bank",account_id="ACC-7403"),
 dict(txn_id="TXN-G3-0023",date="2025-06-27",category="other",amount=-261905.44,currency="USD",counterparty="Taraz Holding Advisers LLP",account_id="ACC-7403"),
 dict(txn_id="TXN-G3-0022",date="2025-09-12",category="revenue_q3",amount=6942115.28,currency="USD",counterparty="Zhambyl Commodities JSC",account_id="ACC-7403"),
]
cov={"formula":"rp()","compliance_op":"<=","threshold":"255000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
related=['"Taraz Holding Advisers" LLP']
ext_vals={"overdraft_facility":312480.55}
adjustments=[]

def norm(n):
    n=n.lower().replace('"','').replace('.','').replace(',','')
    n=re.sub(r'[^a-z0-9 ]',' ',n)
    toks=[t for t in n.split() if t not in ('llp','llc','jsc','lp','inc')]
    return ' '.join(toks)
REL={norm(r) for r in related}
p0,p1=cov['period']
def inper(r): return p0<=r['date']<=p1
def amt(r): return r['amount']  # all USD

def make(active):
    def cat(name): return sum(abs(amt(r)) for r in active if r['category']==name and inper(r))
    def rp():
        s=0
        for r in active:
            if amt(r)<0 and inper(r) and norm(r['counterparty']) in REL:
                if re.match(r'^ACC-\d+-\d+$', r['account_id']): continue
                s+=abs(amt(r))
        return s
    def ext(k): return ext_vals[k]
    return dict(cat=cat,rp=rp,ext=ext)

def evaluate(active):
    env=make(active)
    v=eval(cov['formula'],{},env)
    ap=True if cov['applies_if'] is None else bool(eval(cov['applies_if'],{},env))
    op=cov['compliance_op']
    ok = (v<=float(eval(cov['threshold'],{},env))) if op=='<=' else None
    if op=='>=': ok = v>=float(eval(cov['threshold'],{},env))
    st = "COMPLIANT" if (not ap or ok) else "BREACH"
    return v,st,ap

raw,status,ap=evaluate(rows)
thr=float(cov['threshold'])
print("formula eval'd:",cov['formula'],"| raw",raw,"| thr",thr,cov['compliance_op'],"| status",status)

# included txns in metric
inc=[r for r in rows if amt(r)<0 and inper(r) and norm(r['counterparty']) in REL]
print("included:",[r['txn_id'] for r in inc])
flips=[]
for r in inc:
    v2,s2,_=evaluate([x for x in rows if x is not r])
    print("remove",r['txn_id'],"raw",v2,"status",s2,"flip",s2!=status)
    if s2!=status: flips.append(r)
ev = None
if flips:
    flips.sort(key=lambda r:-abs(amt(r)))
    ev=flips[0]['txn_id']
addback_gate="YES"  # no include adjustments
print("adjustments:",adjustments,"-> addback case: none exist")
print("actual",round(raw,2),"evidence",ev)
