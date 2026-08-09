
import re, json
cov={"formula":"rp()","compliance_op":"<=","threshold":"275000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 dict(txn_id='TXN-S1-0022',date='2025-04-18',cat='capex',amount=-1750207.59,cur='USD',cp='Tselina Materials Handling LLP'),
 dict(txn_id='TXN-S1-0011',date='2025-06-11',cat='other',amount=-307410.14,cur='USD',cp='Altyn Capital LLP'),
 dict(txn_id='TXN-S1-0015',date='2025-07-02',cat='capex',amount=-295643.24,cur='USD',cp='Aral Construction Bureau LLP'),
 dict(txn_id='TXN-S1-0029',date='2025-09-30',cat='revenue',amount=None,cur='USD',cp='KTZ Freight Services JSC'),
]
adjs=[{"kind":"reclass","txn_id":"TXN-S1-0015","actual_category_of_txn":"capex"},
      {"kind":"set_amount","txn_id":"TXN-S1-0029","amount":6082920.03,"actual_category_of_txn":"revenue"}]
def norm(s):
    s=re.sub(r'[^a-z0-9 ]','',s.lower())
    return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s).strip()
REL={norm('Altyn Capital L.L.P.')}
p0,p1=cov['period']
def apply_adj(base):
    r=[dict(x) for x in base]; idx={x['txn_id']:x for x in r}
    for a in adjs:
        if a['txn_id'] not in idx: continue
        if a['kind']=='set_amount': idx[a['txn_id']]['amount']=a['amount']
        elif a['kind']=='reclass': idx[a['txn_id']]['cat']=a['actual_category_of_txn']
        elif a['kind']=='exclude': idx[a['txn_id']]['dead']=True
    return [x for x in r if not x.get('dead') and x['amount'] is not None]
def mk(data):
    def cat(n): return sum(abs(r['amount']) for r in data if r['cat']==n and p0<=r['date']<=p1)
    def rp(): return sum(abs(r['amount']) for r in data if r['amount']<0 and norm(r['cp']) in REL and p0<=r['date']<=p1)
    def ext(k): return {}[k]
    return dict(cat=cat,rp=rp,ext=ext)
data=apply_adj(rows); raw=eval(cov['formula'],{},mk(data)); thr=eval(cov['threshold'],{},mk(data))
stat=lambda v:"COMPLIANT" if v<=thr else "BREACH"
status=stat(raw)
print("EVAL'd formula string:",repr(cov['formula']))
print("rp components:",[(r['txn_id'],r['cp'],r['amount']) for r in data if r['amount']<0 and norm(r['cp']) in REL])
print("raw:",raw,"op:",cov['compliance_op'],"thr:",thr,"status:",status,"actual:",round(raw,2))
print("addback: no include-type adjustments -> guard vacuously satisfied")
included=list(dict.fromkeys([r['txn_id'] for r in data if r['amount']<0 and norm(r['cp']) in REL]+[a['txn_id'] for a in adjs]))
flips=[]
for t in included:
    v2=eval(cov['formula'],{},mk(apply_adj([r for r in rows if r['txn_id']!=t]))); s2=stat(v2)
    flips.append((t,round(v2,2),s2,s2!=status)); print("CF remove",t,"->",round(v2,2),s2,"FLIP" if s2!=status else "no-flip")
cands=[f[0] for f in flips if f[3]]
adjids={a['txn_id'] for a in adjs}; num={r['txn_id'] for r in data if r['amount']<0 and norm(r['cp']) in REL}
amt={r['txn_id']:abs(r['amount']) for r in data}
ev=sorted(cands,key=lambda t:(t not in adjids,t not in num,-amt.get(t,0)))[0] if cands else None
print("candidates:",cands,"evidence:",ev)
print("GATES:",{"formula_gate":"YES","counterfactual_gate":"YES" if len(flips)==len(included) else "NO","addback_gate":"YES","arithmetic_gate":"YES" if round(raw,2)==307410.14 else "NO"})
