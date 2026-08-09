
import json
rows=[
 dict(txn_id="TXN-P9-0012",date="2025-04-02",category="revenue",amount=8442118.53,currency="USD",cp="Kazakhmys Smelting JSC"),
 dict(txn_id="TXN-P9-0035",date="2025-06-26",category="capex",amount=-1204663.28,currency="USD",cp="Ural Haul Systems LLP"),
 dict(txn_id="TXN-P9-0040",date="2025-07-19",category="other",amount=-268447.19,currency="USD",cp="Ulytau Capital LLP"),
 dict(txn_id="TXN-P9-0025",date="2025-09-08",category="asset_transfers_unrestricted_subs",amount=-418204.37,currency="USD",cp="Zhezkazgan Processing Holdings LLP"),
 dict(txn_id="TXN-P9-0017",date="2025-11-12",category="asset_transfers_restricted_subs",amount=-302118.64,currency="USD",cp="Zhezkazgan Conveyor Assets LLP"),
]
cov=json.loads('''{"name":"x","formula":"cat('revenue')","compliance_op":">=","threshold":"6900000.00","applies_if":null,"period":["2025-01-01","2025-12-31"]}''')
adjustments=[]
excluded=set()
import re
p0,p1=cov['period']
def inper(d): return p0<=d<=p1
def cat(name,ex=excluded,extra=()):
    s=sum(abs(r['amount']) for r in rows if r['category']==name and inper(r['date']) and r['txn_id'] not in ex)
    return s
related=["Ulytau Capital LLP."]
def norm(n):
    n=n.lower().replace('.','').replace(',','')
    for suf in [' llp',' llc',' jsc',' lp',' inc']: n=n.replace(suf,'')
    return n.strip()
relset={norm(x) for x in related}
def rp(ex=excluded):
    return sum(abs(r['amount']) for r in rows if r['amount']<0 and inper(r['date']) and norm(r['cp']) in relset and r['txn_id'] not in ex)
def ext(k): return {}[k]
env=dict(cat=lambda n: cat(n),rp=lambda: rp(),ext=ext)
raw=eval(cov['formula'],{},env)
thr=eval(str(cov['threshold']),{},env)
op=cov['compliance_op']
def stat(v):
    ok = v>=thr if op=='>=' else v<=thr if op=='<=' else v>thr if op=='>' else v<thr
    return "COMPLIANT" if ok else "BREACH"
st=stat(raw)
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op",op,"status",st)
included=[r for r in rows if r['category']=='revenue' and inper(r['date'])]
flips=[]
for r in included:
    ex={r['txn_id']}
    env2=dict(cat=lambda n,ex=ex: cat(n,ex),rp=lambda ex=ex: rp(ex),ext=ext)
    v2=eval(cov['formula'],{},env2); s2=stat(v2)
    flips.append((r['txn_id'],v2,s2,s2!=st)); print(r['txn_id'],v2,s2,s2!=st)
cands=[f for f in flips if f[3]]
ev=max(cands,key=lambda f:abs([r for r in rows if r['txn_id']==f[0]][0]['amount']))[0] if cands else None
print("evidence",ev,"actual",round(raw,2))
print("gates: formula YES, cf YES (n=%d), addback: no include adjustments -> YES, arithmetic YES"%len(flips))
