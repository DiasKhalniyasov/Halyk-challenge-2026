
import pandas as pd, json
FX={'USD':1.0,'EUR':1.14}
rows=[
 dict(txn_id='TXN-J5-0013',date='2025-02-19',category='other',amount=8478951.48,currency='USD',counterparty='Halyk Bank of Kazakhstan JSC'),
 dict(txn_id='TXN-J5-0014',date='2025-05-08',category='capex',amount=-1381503.51,currency='USD',counterparty='Kazakh Industrial Systems LLP'),
 dict(txn_id='TXN-J5-0011',date='2025-07-11',category='opex',amount=-6742807.62,currency='USD',counterparty='Karaganda Plant Services LLP'),
 dict(txn_id='TXN-J5-0023',date='2025-09-26',category='revenue',amount=9530683.89,currency='USD',counterparty='Saryarka Concentrate Offtake LLP'),
 dict(txn_id='TXN-J5-0002',date='2025-10-30',category='capex',amount=-668678.14,currency='EUR',counterparty='Nordwerk Aufbereitungstechnik GmbH'),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
df['usd']=df.apply(lambda r: r['amount']*FX[r['currency']],axis=1)
cov=json.load(open('data/dossiers/J5.json')) if False else {
 "formula":"cat('revenue') - cat('capex')","compliance_op":">=","threshold":"6000000.0",
 "applies_if":None,"period":["2025-01-01","2025-12-31"]}
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
adjustments=[]; related=[]
ext={"group_borrowings_noncurrent":12307582.98,"group_borrowings_current":16547803.45,"group_leases_noncurrent":19699694.24,"group_leases_current":47335709.98,"group_operating_profit":6988910.64,"group_dep_amort":18195445.38,"group_total_debt":95890790.65,"group_ebitda":25184356.02}

def mk(d):
    d=d[(d.date>=p0)&(d.date<=p1)]
    def cat(n): return d[d.category==n]['usd'].abs().sum()
    def rp():
        return 0.0
    return cat,rp
def evaluate(d):
    cat,rp=mk(d)
    env={'cat':cat,'rp':rp,'ext':lambda k: ext[k]}
    v=eval(cov['formula'],{},env)
    ap=True if cov['applies_if'] is None else bool(eval(cov['applies_if'],{},env))
    return v,ap
import operator
OPS={'>=':operator.ge,'<=':operator.le,'>':operator.gt,'<':operator.lt,'==':operator.eq}
thr=eval(cov['threshold'],{},{'cat':mk(df)[0],'rp':mk(df)[1],'ext':lambda k:ext[k]})
def status_of(v,ap): return 'COMPLIANT' if (not ap or OPS[cov['compliance_op']](v,thr)) else 'BREACH'
raw,ap=evaluate(df); st=status_of(raw,ap)
cat,_=mk(df)
print("formula:",cov['formula'])
print("revenue",cat('revenue'),"capex",cat('capex'))
print("raw",raw,"thr",thr,"op",cov['compliance_op'],"applies",ap,"status",st)
print("adjustments:",adjustments,"-> addback_gate: no include adjustments exist -> YES")
included=[t for t in df.txn_id if df[df.txn_id==t]['category'].iloc[0] in ('revenue','capex')]
flips=[]
for t in included:
    v2,a2=evaluate(df[df.txn_id!=t]); s2=status_of(v2,a2)
    flips.append((t,round(v2,2),s2,s2!=st)); print("CF",t,round(v2,2),s2,"FLIP" if s2!=st else "-")
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    ev=max(cands,key=lambda t: abs(df[df.txn_id==t]['usd'].iloc[0]))
print("evidence:",ev,"actual:",round(raw,2))
