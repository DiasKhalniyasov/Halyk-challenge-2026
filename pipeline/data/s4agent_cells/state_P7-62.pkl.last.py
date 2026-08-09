
import pandas as pd, json
rows=[
 dict(txn_id="TXN-P7-0007",date="2025-03-15",category="insurance",amount=-483665.07,currency="USD",counterparty="Lakeshore Insurance Brokers Company"),
 dict(txn_id="TXN-P7-0031",date="2025-03-27",category="opex",amount=-6418003.77,currency="USD",counterparty="Atyrau Pump Station Services LLP"),
 dict(txn_id="TXN-P7-0019",date="2025-04-20",category="rent",amount=-250594.53,currency="USD",counterparty="Riverside Realty Trust"),
 dict(txn_id="TXN-P7-0010",date="2025-04-21",category="taxes",amount=-402118.64,currency="USD",counterparty="State Revenue Committee"),
 dict(txn_id="TXN-P7-0032",date="2025-06-11",category="revenue",amount=9146882.53,currency="USD",counterparty="KazTransOil Trunk Systems JSC"),
 dict(txn_id="TXN-P7-0047",date="2025-08-06",category="utilities",amount=-91447.35,currency="USD",counterparty="Atyrau Energy Supply JSC"),
 dict(txn_id="TXN-P7-0035",date="2025-10-09",category="consulting",amount=-291663.82,currency="USD",counterparty="Atyrau Holding Group LLP"),
 dict(txn_id="TXN-P7-0033",date="2025-11-18",category="taxes",amount=float('nan'),currency="USD",counterparty="State Revenue Committee"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov={"formula":"cat('revenue')","compliance_op":">=","threshold":"8700000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjs=[{"kind":"set_amount","txn_id":"TXN-P7-0033","amount":-486204.19,"actual_category_of_txn":"taxes"}]
FX={"USD":1.0,"EUR":1.10}
df['usd']=df.apply(lambda r: r['amount']*FX[r['currency']], axis=1)
# apply adjustments
excluded=set()
for a in adjs:
    if a['kind']=='set_amount':
        i=df.index[df.txn_id==a['txn_id']][0]
        df.loc[i,'usd']=a['amount']*FX[df.loc[i,'currency']]
        df.loc[i,'category']=a['actual_category_of_txn']
    elif a['kind']=='exclude': excluded.add(a['txn_id'])
print("include-type adjustments: NONE -> addback_gate YES (vacuous)")
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
def mk(drop=None,reinstate=None):
    d=df[~df.txn_id.isin((excluded-set(reinstate or []))|set(drop or []))]
    d=d[(d.date>=p0)&(d.date<=p1)]
    return d
def helpers(d):
    cat=lambda n: d[d.category==n].usd.abs().sum()
    rel=["atyrau holding group"]
    def norm(s):
        s=s.lower().replace('.','').replace(',','')
        for suf in [' llp',' llc',' jsc',' lp',' inc',' company',' trust']: s=s.replace(suf,'')
        return s.strip()
    rp=lambda: d[(d.usd<0)&(d.counterparty.map(lambda c: any(r in norm(c) for r in rel)))].usd.abs().sum()
    return dict(cat=cat,rp=rp,ext=lambda k:{}[k])
d0=mk(); h=helpers(d0)
raw=eval(cov['formula'],{},h); thr=eval(str(cov['threshold']),{},h)
import operator
ops={">=":operator.ge,">":operator.gt,"<=":operator.le,"<":operator.lt}
def stat(v): return "COMPLIANT" if ops[cov['compliance_op']](v,thr) else "BREACH"
s0=stat(raw)
print("formula eval'd:",repr(cov['formula']),"raw=",raw,"thr=",thr,"op",cov['compliance_op'],"status",s0)
print(d0[['txn_id','category','usd']].to_string())
flips=[]
cands=set(d0[d0.category=='revenue'].txn_id)|{a['txn_id'] for a in adjs}
for t in sorted(cands):
    if t in excluded:
        dd=mk(reinstate=[t])
    else:
        dd=mk(drop=[t])
    hv=helpers(dd); r=eval(cov['formula'],{},hv); st=stat(r)
    flips.append((t,r,st,st!=s0)); print(t,r,st,st!=s0)
touched={a['txn_id'] for a in adjs}
f=[x for x in flips if x[3]]
ev=None
if f:
    f.sort(key=lambda x:(0 if x[0] in touched else 1, 0 if x[0] in set(d0[d0.category=='revenue'].txn_id) else 1, -abs(df.loc[df.txn_id==x[0],'usd'].iloc[0])))
    ev=f[0][0]
print("evidence",ev,"actual",round(raw,2),"status",s0)
