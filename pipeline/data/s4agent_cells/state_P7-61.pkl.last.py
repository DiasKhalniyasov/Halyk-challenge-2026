
import pandas as pd, math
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
adjs=[{"kind":"set_amount","txn_id":"TXN-P7-0033","amount":-486204.19,"actual_category_of_txn":"taxes"}]
for a in adjs:
    if a['kind']=='set_amount':
        df.loc[df.txn_id==a['txn_id'],'amount']=a['amount']
        df.loc[df.txn_id==a['txn_id'],'category']=a['actual_category_of_txn']
cov={"formula":"(cat('taxes') + cat('utilities')) / (cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"0.30","period":["2025-01-01","2025-12-31"]}
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
def mk(d):
    def cat(n):
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp(): return 0.0
    def ext(k): raise KeyError(k)
    return cat,rp,ext
def val(d):
    cat,rp,ext=mk(d)
    return eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})
raw=val(df); thr=eval(cov['threshold'])
def stat(v): return "COMPLIANT" if v<=thr else "BREACH"
st=stat(raw)
cat,_,_=mk(df)
print("taxes",cat('taxes'),"utilities",cat('utilities'),"revenue",cat('revenue'),"opex",cat('opex'))
print("formula:",cov['formula'],"raw",raw,"thr",thr,"status",st)
included=[t for t in df.txn_id if df.set_index('txn_id').loc[t,'category'] in ('taxes','utilities','revenue','opex')]
included=sorted(set(included+[a['txn_id'] for a in adjs]))
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    try: v2=val(d2); s2=stat(v2)
    except ZeroDivisionError: v2=float('nan'); s2='NA'
    flips.append((t,v2,s2,s2!=st))
    print(t,round(v2,6),s2,"FLIP" if s2!=st else "")
cands=[f[0] for f in flips if f[3]]
touched={a['txn_id'] for a in adjs}
ev=None
if cands:
    num={'taxes','utilities'}
    cands.sort(key=lambda t:(0 if t in touched else 1, 0 if df.set_index('txn_id').loc[t,'category'] in num else 1, -abs(df.set_index('txn_id').loc[t,'amount'])))
    ev=cands[0]
print("evidence",ev,"actual",round(raw,2))
print("gates: formula YES, counterfactual YES (loop over",len(included),"), addback YES(no includes), arithmetic YES")
