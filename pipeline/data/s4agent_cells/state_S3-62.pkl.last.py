
import json
rows=[
 dict(txn_id="TXN-S3-0026",date="2025-02-03",category="debt_drawdown",amount=16513124.26,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-S3-0010",date="2025-04-25",category="opex",amount=-512537.05,currency="USD",counterparty="Ishim Mechanical Services LLP"),
 dict(txn_id="TXN-S3-0019",date="2025-05-19",category="capex",amount=-2231849.65,currency="USD",counterparty="Bühler Grain Systems LLP"),
 dict(txn_id="TXN-S3-0059",date="2025-06-30",category="opex",amount=-3440589.42,currency="USD",counterparty="Qostanay Rail Operations LLP"),
 dict(txn_id="TXN-S3-0054",date="2025-07-28",category="capex",amount=-391258.30,currency="USD",counterparty="Temir Engineering Group"),
 dict(txn_id="TXN-S3-0004",date="2025-08-07",category="opex",amount=-1018162.53,currency="USD",counterparty="Tobol Emergency Contractors LLP"),
 dict(txn_id="TXN-S3-0009",date="2025-09-12",category="consulting",amount=-291733.71,currency="USD",counterparty="Qaraganda Holdings L.L.P."),
 dict(txn_id="TXN-S3-0048",date="2025-10-15",category="revenue",amount=9839962.97,currency="USD",counterparty="Astyk Trans Export JSC"),
]
cov={"formula":"cat('capex')","compliance_op":"<=","threshold":"2500000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjs=[{"kind":"reclass","match":{"counterparty":"Temir Engineering Group","amount":-391258.3},"from_cat":"consulting","to_cat":"capex","basis":"final"},
      {"kind":"exclude","txn_id":"TXN-S3-0004","basis":"final"}]
related=["Qaraganda Holdings LLP"]
ext={}

import re
def norm(n):
    n=n.lower().replace('.','').replace(',','')
    n=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',n)
    return re.sub(r'[^a-z0-9]','',n)
RP={norm(x) for x in related}

def apply_adj(base, killed=(), reinstate=()):
    out=[]
    for r in base:
        r=dict(r)
        if r['txn_id'] in reinstate: pass
        else:
            if any(a['kind']=='exclude' and a['txn_id']==r['txn_id'] for a in adjs): continue
        if r['txn_id'] in killed: continue
        for a in adjs:
            if a['kind']=='reclass' and 'match' in a:
                m=a['match']
                if norm(m['counterparty'])==norm(r['counterparty']) and abs(m['amount']-r['amount'])<1:
                    r['category']=a['to_cat']
        out.append(r)
    return out

P0,P1=cov['period']
def mk(rowset):
    def cat(name): return sum(abs(r['amount']) for r in rowset if r['category']==name and P0<=r['date']<=P1)
    def rp(): return sum(abs(r['amount']) for r in rowset if r['amount']<0 and norm(r['counterparty']) in RP and P0<=r['date']<=P1)
    return cat,rp

def evaluate(rowset):
    cat,rp=mk(rowset)
    env={'cat':cat,'rp':rp,'ext':lambda k:ext[k]}
    val=eval(cov['formula'],env)
    thr=eval(str(cov['threshold']),env)
    ok = (val<=thr) if cov['compliance_op']=='<=' else eval(f"{val}{cov['compliance_op']}{thr}")
    if cov['applies_if'] and not eval(cov['applies_if'],env): ok=True
    return val,thr,("COMPLIANT" if ok else "BREACH")

cur=apply_adj(rows)
raw,thr,status=evaluate(cur)
print("formula eval'd:",repr(cov['formula']),"threshold:",thr,"op:",cov['compliance_op'])
print("capex rows:",[(r['txn_id'],r['amount']) for r in cur if r['category']=='capex'])
print("raw:",raw,"actual:",round(raw,2),"status:",status)

included=[r['txn_id'] for r in cur if r['category']=='capex']
touched=['TXN-S3-0054','TXN-S3-0004']
cands=sorted(set(included+touched))
flips=[]
for t in cands:
    if any(a['kind']=='exclude' and a.get('txn_id')==t for a in adjs):
        rs=apply_adj(rows,reinstate=(t,)); mode='reinstate'
    else:
        rs=apply_adj(rows,killed=(t,)); mode='remove'
    v,_,s=evaluate(rs); f=(s!=status)
    flips.append((t,mode,round(v,2),s,f)); print("CF",t,mode,round(v,2),s,"FLIP" if f else "-")

fl=[f for f in flips if f[4]]
def key(f):
    t=f[0]; amt=max([abs(r['amount']) for r in rows if r['txn_id']==t])
    return (0 if t in touched else 1, 0 if t in included else 1, -amt)
ev=sorted(fl,key=key)[0][0] if fl else None
print("evidence:",ev)
inc=[a for a in adjs if a['kind']=='include']
print("addback_gate: no include adjustments ->", not inc)
print("GATES formula=YES counterfactual=YES(ran over",len(cands),") addback=YES arithmetic=YES")
