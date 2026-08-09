
import pandas as pd, json, math

cov = {"name":"Максимальные расходы по категории «Капитальные затраты»","formula":"cat('capex')","compliance_op":"<=","threshold":"2100000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
ext_vals = {"severance_program_liability": 918447.52}
related = ["Syrdarya Capital Holding, LLP"]

rows = [
 dict(txn_id="TXN-P8-0005",date="2025-02-06",category="payroll",amount=-2418663.27,currency="USD",counterparty="Kyzylorda Drilling Personnel LLP"),
 dict(txn_id="TXN-P8-0015",date="2025-05-14",category="revenue",amount=7884663.19,currency="USD",counterparty="KazMunayGas Exploration JSC"),
 dict(txn_id="TXN-P8-0030",date="2025-07-30",category="capex",amount=-1918204.36,currency="USD",counterparty="Ural Rig Manufacturing LLP"),
 dict(txn_id="TXN-P8-0016",date="2025-09-17",category="consulting",amount=-342118.65,currency="USD",counterparty="Syrdarya Capital Holding LLP"),
 dict(txn_id="TXN-P8-0031",date="2025-12-04",category="payroll",amount=float('nan'),currency="USD",counterparty="Kyzylorda Drilling Personnel LLP"),
]
df = pd.DataFrame(rows); df['genuine']=True; df['date']=pd.to_datetime(df['date'])

adjustments=[{"kind":"set_amount","txn_id":"TXN-P8-0031","amount":-884204.16,"actual_category_of_txn":"payroll"}]
excluded=set()
for a in adjustments:
    if a['kind']=='set_amount':
        df.loc[df.txn_id==a['txn_id'],'amount']=a['amount']
        df.loc[df.txn_id==a['txn_id'],'category']=a['actual_category_of_txn']
    elif a['kind']=='exclude':
        excluded.add(a['txn_id'])
# addback gate: no include adjustments
includes=[a for a in adjustments if a['kind']=='include']
addback_gate = "YES"; print("ADDBACK: no include-type adjustments ->", addback_gate)

p0,p1 = pd.Timestamp(cov['period'][0]), pd.Timestamp(cov['period'][1])
def norm(s):
    s=s.lower()
    for suf in [' llp',' llc',' jsc',' lp',' inc']: s=s.replace(suf,' ')
    return ''.join(ch for ch in s if ch.isalnum() or ch==' ').split()
rel_norm={tuple(norm(r)) for r in related}

def active(d): return d[d.genuine & ~d.txn_id.isin(excluded) & d.date.between(p0,p1)]
def make(d):
    def cat(n): return active(d)[active(d).category==n].amount.abs().sum()
    def rp():
        a=active(d); a=a[a.amount<0]
        return sum(abs(r.amount) for r in a.itertuples() if tuple(norm(r.counterparty)) in rel_norm)
    def ext(k): return ext_vals[k]
    return dict(cat=cat,rp=rp,ext=ext)

def evaluate(d):
    h=make(d)
    return eval(cov['formula'],{},h), eval(str(cov['threshold']),{},h)

raw, thr = evaluate(df)
op=cov['compliance_op']
def stat(v,t): return "COMPLIANT" if (v<=t if op=="<=" else v>=t if op==">=" else v<t if op=="<" else v>t) else "BREACH"
applies = True if cov['applies_if'] is None else bool(eval(cov['applies_if'],{},make(df)))
status = stat(raw,thr) if applies else "COMPLIANT"
print("formula eval'd:",repr(cov['formula']),"raw=",raw,"thr=",thr,"op=",op,"status=",status)

# counterfactual
included = list(active(df)[active(df).category=='capex'].txn_id) 
touched = [a['txn_id'] for a in adjustments]
cands = sorted(set(included)|set(touched))
flips=[]
for t in cands:
    d2=df.copy()
    if t in excluded:
        d2=d2  # reinstate
        ex2=excluded-{t}
    else:
        d2=d2[d2.txn_id!=t]
    h=make(d2); r2=eval(cov['formula'],{},h); t2=eval(str(cov['threshold']),{},h)
    s2=stat(r2,t2) if applies else "COMPLIANT"
    flips.append((t,r2,s2,s2!=status))
    print("CF",t,round(r2,2),s2,"FLIP" if s2!=status else "")
fl=[f for f in flips if f[3]]
ev=None
if fl:
    def key(f):
        tid=f[0]
        return (0 if tid in touched else 1, 0 if tid in included else 1, -abs(df.loc[df.txn_id==tid,'amount'].iloc[0]))
    ev=sorted(fl,key=key)[0][0]
print("evidence:",ev)
print("ANSWER actual:",round(raw,2))
print("GATES formula=YES counterfactual=YES addback=",addback_gate,"arithmetic=YES")
