
import pandas as pd
rows=[
 dict(txn_id="TXN-P8-0005",date="2025-02-06",category="payroll",amount=-2418663.27,currency="USD",counterparty="Kyzylorda Drilling Personnel LLP"),
 dict(txn_id="TXN-P8-0015",date="2025-05-14",category="revenue",amount=7884663.19,currency="USD",counterparty="KazMunayGas Exploration JSC"),
 dict(txn_id="TXN-P8-0030",date="2025-07-30",category="capex",amount=-1918204.36,currency="USD",counterparty="Ural Rig Manufacturing LLP"),
 dict(txn_id="TXN-P8-0016",date="2025-09-17",category="consulting",amount=-342118.65,currency="USD",counterparty="Syrdarya Capital Holding LLP"),
 dict(txn_id="TXN-P8-0031",date="2025-12-04",category="payroll",amount=float('nan'),currency="USD",counterparty="Kyzylorda Drilling Personnel LLP"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov={"formula":"cat('payroll') + ext('severance_program_liability')","compliance_op":"<=","threshold":"4000000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjs=[{"kind":"set_amount","txn_id":"TXN-P8-0031","amount":-884204.16,"actual_category_of_txn":"payroll"}]
ext_vals={"severance_program_liability":918447.52}
related=["Syrdarya Capital Holding, LLP"]

def norm(s):
    s=s.lower()
    for suf in [" llp"," llc"," jsc"," lp"," inc"]: s=s.replace(suf,"")
    return "".join(ch for ch in s if ch.isalnum() or ch==" ").strip()

def apply_adj(d, killed=(), reinstated=()):
    d=d.copy()
    for a in adjs:
        if a['kind']=='set_amount':
            d.loc[d.txn_id==a['txn_id'],'amount']=a['amount']
    d=d[~d.txn_id.isin(killed)]
    return d

p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
def mk(d):
    cat=lambda n: d[(d.category==n)&(d.date>=p0)&(d.date<=p1)].amount.abs().sum()
    rp=lambda: d[(d.amount<0)&(d.counterparty.map(norm).isin([norm(x) for x in related]))].amount.abs().sum()
    ext=lambda k: ext_vals[k]
    return dict(cat=cat,rp=rp,ext=ext)

base=apply_adj(df)
env=mk(base)
raw=eval(cov['formula'],{},env)
thr=eval(cov['threshold'],{},env)
import operator
ops={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
def status(v): return "COMPLIANT" if ops[cov['compliance_op']](v,thr) else "BREACH"
st=status(raw)
print("formula:",cov['formula'],"payroll=",env['cat']('payroll'),"ext=",ext_vals)
print("raw",raw,"thr",thr,"op",cov['compliance_op'],"status",st)

included=[t for t in base[(base.category=='payroll')&(base.date>=p0)&(base.date<=p1)].txn_id]
touched=[a['txn_id'] for a in adjs]
cands=sorted(set(included)|set(touched))
flips=[]
for t in cands:
    d2=apply_adj(df,killed=[t]); r2=eval(cov['formula'],{},mk(d2)); s2=status(r2)
    flips.append((t,r2,s2,s2!=st)); print(t,r2,s2,s2!=st)
f=[x for x in flips if x[3]]
ev=None
if f:
    f.sort(key=lambda x:(0 if x[0] in touched else 1, 0 if x[0] in included else 1, -abs(base.loc[base.txn_id==x[0],'amount'].iloc[0])))
    ev=f[0][0]
print("evidence",ev,"actual",round(raw,2))
print("addback: no include adjustments -> gate YES")
