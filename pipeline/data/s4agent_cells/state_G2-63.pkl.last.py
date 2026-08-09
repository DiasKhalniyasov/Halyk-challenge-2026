
import re, json
rows=[
 dict(txn_id="TXN-G2-0007",date="2025-03-12",category="financing_inflows",amount=5264338.19,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-G2-0017",date="2025-04-17",category="asset_transfers_unrestricted",amount=-1180442.55,currency="USD",counterparty="Semey Logistics Assets LLP"),
 dict(txn_id="TXN-G2-0003",date="2025-06-11",category="other",amount=-268204.55,currency="USD",counterparty="Alatau Advisory Partners LLP"),
 dict(txn_id="TXN-G2-0030",date="2025-06-26",category="opex",amount=-3482116.73,currency="USD",counterparty="Semey Plant Services LLP"),
 dict(txn_id="TXN-G2-0024",date="2025-07-29",category="asset_transfers_unrestricted",amount=-2409317.86,currency="USD",counterparty="Irtysh Brand Holdings LLP"),
 dict(txn_id="TXN-G2-0046",date="2025-09-05",category="revenue",amount=7612884.41,currency="USD",counterparty="East Kazakhstan Trading JSC"),
]
cov={"formula":"rp()","compliance_op":"<=","threshold":"400000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
related=["Alatau Advisory Partners, LLP"]
adjustments=[]
def norm(n):
    n=n.lower()
    n=re.sub(r'[^a-z0-9 ]',' ',n)
    toks=[t for t in n.split() if t not in {'llp','llc','jsc','lp','inc','ltd'}]
    return ' '.join(toks)
rel_norm={norm(r) for r in related}
P0,P1=cov['period']
def inper(r): return P0<=r['date']<=P1
def mk(rs):
    def cat(name): return sum(abs(r['amount']) for r in rs if r['category']==name and inper(r))
    def rp(): return sum(abs(r['amount']) for r in rs if r['amount']<0 and inper(r) and norm(r['counterparty']) in rel_norm)
    def ext(k): return {}[k]
    return cat,rp,ext
def evaluate(rs):
    cat,rp,ext=mk(rs)
    return eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})
def status_of(v):
    thr=eval(cov['threshold'],{'cat':mk(rows)[0],'rp':mk(rows)[1],'ext':mk(rows)[2]})
    return ("COMPLIANT" if eval(f"{v!r} {cov['compliance_op']} {thr!r}") else "BREACH"), thr
raw=evaluate(rows); status,thr=status_of(raw)
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op:",cov['compliance_op'],"status:",status)
included=[r for r in rows if r['amount']<0 and inper(r) and norm(r['counterparty']) in rel_norm]
print("included in rp():",[(r['txn_id'],r['amount']) for r in included])
flips=[]
for r in included:
    rs=[x for x in rows if x is not r]
    v=evaluate(rs); s,_=status_of(v)
    print("remove",r['txn_id'],"raw",v,"status",s,"flip",s!=status)
    if s!=status: flips.append(r)
ev=None
if flips:
    flips.sort(key=lambda r:-abs(r['amount'])); ev=flips[0]['txn_id']
print("addback: no include adjustments ->",len(adjustments)==0)
print("ANSWER",json.dumps({"status":status,"actual":round(raw,2),"evidence_txn_id":ev}))
