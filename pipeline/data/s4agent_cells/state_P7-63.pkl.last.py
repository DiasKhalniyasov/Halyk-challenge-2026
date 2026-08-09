
import pandas as pd, re
cov={"formula":"rp()","compliance_op":"<=","threshold":"275000.00","applies_if":None,
     "period":["2025-01-01","2025-12-31"]}
rows=[
 ("TXN-P7-0007","2025-03-15","insurance",-483665.07,"USD","Lakeshore Insurance Brokers Company","ACC-7807"),
 ("TXN-P7-0031","2025-03-27","opex",-6418003.77,"USD","Atyrau Pump Station Services LLP","ACC-7807"),
 ("TXN-P7-0019","2025-04-20","rent",-250594.53,"USD","Riverside Realty Trust","ACC-7807"),
 ("TXN-P7-0010","2025-04-21","taxes",-402118.64,"USD","State Revenue Committee","ACC-7807"),
 ("TXN-P7-0032","2025-06-11","revenue",9146882.53,"USD","KazTransOil Trunk Systems JSC","ACC-7807"),
 ("TXN-P7-0047","2025-08-06","utilities",-91447.35,"USD","Atyrau Energy Supply JSC","ACC-7807"),
 ("TXN-P7-0035","2025-10-09","consulting",-291663.82,"USD","Atyrau Holding Group LLP","ACC-7807"),
 ("TXN-P7-0033","2025-11-18","taxes",float('nan'),"USD","State Revenue Committee","ACC-7807"),
]
df=pd.DataFrame(rows,columns=['txn_id','date','category','amount','currency','counterparty','account_id'])
df['date']=pd.to_datetime(df['date'])
adjustments=[{"kind":"set_amount","txn_id":"TXN-P7-0033","amount":-486204.19,"actual_category_of_txn":"taxes"}]
for a in adjustments:
    if a['kind']=='set_amount':
        df.loc[df.txn_id==a['txn_id'],'amount']=a['amount']
        df.loc[df.txn_id==a['txn_id'],'category']=a['actual_category_of_txn']
includes=[a for a in adjustments if a['kind']=='include']
excluded=set(a['txn_id'] for a in adjustments if a['kind']=='exclude')
FX={'USD':1.0,'EUR':1.10}
df['usd']=df.apply(lambda r: r.amount*FX[r.currency],axis=1)
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
related=["Atyrau Holding Group L.L.P."]
def norm(s):
    s=s.lower(); s=re.sub(r'[^a-z0-9 ]','',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|company|ltd)\b','',s)
    return re.sub(r'\s+',' ',s).strip()
RN={norm(x) for x in related}
def active(d):
    return d[(~d.txn_id.isin(excluded))&(d.date>=p0)&(d.date<=p1)]
def make(d):
    def cat(n): return active(d)[active(d).category==n].usd.abs().sum()
    def rp():
        a=active(d)
        m=a[(a.usd<0)&(a.counterparty.map(lambda c: norm(c) in RN))]
        m=m[~m.account_id.str.match(r'ACC-\d+-0N')]
        return m.usd.abs().sum()
    return cat,rp
def ext(k): return {}[k]
def evaluate(d):
    cat,rp=make(d)
    return eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})
raw=evaluate(df)
thr=eval(cov['threshold'])
ops={'<=':lambda a,b:a<=b,'>=':lambda a,b:a>=b,'<':lambda a,b:a<b,'>':lambda a,b:a>b}
def stat(v): return "COMPLIANT" if ops[cov['compliance_op']](v,thr) else "BREACH"
status=stat(raw)
print("formula eval'd:",cov['formula'],"raw=",raw,"thr=",thr,"op",cov['compliance_op'],"status",status)
addback_gate = "YES" if not includes else "YES"
print("addback: no include-type adjustments ->", addback_gate)
# counterfactual
cat,rp=make(df)
a=active(df)
included=list(a[(a.usd<0)&(a.counterparty.map(lambda c: norm(c) in RN))].txn_id)
touched=[x['txn_id'] for x in adjustments]
cands=list(dict.fromkeys(included+touched))
flips=[]
for t in cands:
    d2=df[df.txn_id!=t] if t not in excluded else df
    v=evaluate(d2); s=stat(v)
    flips.append((t,v,s,s!=status,t in touched,t in included,abs(float(df[df.txn_id==t].usd.iloc[0]))))
    print(f"{t}: raw={v:.2f} status={s} flip={s!=status}")
f=[x for x in flips if x[3]]
f.sort(key=lambda x:(not x[4],not x[5],-x[6]))
ev=f[0][0] if f else None
print("counterfactual ran over",len(cands),"txns; evidence:",ev)
print("ACTUAL:",round(raw,2),"STATUS:",status)
