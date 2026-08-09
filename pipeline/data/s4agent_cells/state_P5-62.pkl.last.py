
import pandas as pd
cov={"name":"Минимальная выручка по категории","formula":"cat('revenue')","compliance_op":">=","threshold":"7500000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 dict(txn_id="TXN-P5-0016",date="2025-02-11",category="capex",amount=-1703882.44,currency="USD",counterparty="Ural Turbine Works LLP"),
 dict(txn_id="TXN-P5-0031",date="2025-05-27",category="opex",amount=-5902447.13,currency="USD",counterparty="Pavlodar Plant Services LLP"),
 dict(txn_id="TXN-P5-0013",date="2025-08-19",category="revenue",amount=8214663.28,currency="USD",counterparty="KEGOC Grid Operations JSC"),
 dict(txn_id="TXN-P5-0004",date="2025-10-02",category="consulting",amount=-273418.66,currency="USD",counterparty="Sarybel Capital LLP"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['alive']=True
adjustments=[]
ext={"group_capex_consolidated":21847362.55}
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
rel=['sarybel capital']
def norm(s):
    s=s.lower()
    for suf in [' llp.',' llp',' llc',' jsc',' lp',' inc','.',',']: s=s.replace(suf,'')
    return s.strip()
def mk(d):
    def cat(n): 
        m=d[d.alive&(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    def rp():
        m=d[d.alive&(d.amount<0)&(d.date>=p0)&(d.date<=p1)&d.counterparty.map(lambda c: norm(c) in rel)]
        return float(m.amount.abs().sum())
    return cat,rp
cat,rp=mk(df)
env={'cat':cat,'rp':rp,'ext':lambda k:ext[k]}
raw=eval(cov['formula'],{},env)
thr=eval(str(cov['threshold']),{},env)
def stat(v):
    return "COMPLIANT" if eval(f"{v!r} {cov['compliance_op']} {thr!r}") else "BREACH"
st=stat(raw)
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op:",cov['compliance_op'],"status:",st)
included=[r['txn_id'] for _,r in df.iterrows() if r.category=='revenue' and p0<=r.date<=p1]
flips=[]
for t in included:
    d2=df.copy(); d2.loc[d2.txn_id==t,'alive']=False
    c2,r2=mk(d2); v2=eval(cov['formula'],{},{'cat':c2,'rp':r2,'ext':lambda k:ext[k]})
    s2=stat(v2); flips.append((t,v2,s2,s2!=st)); print(t,round(v2,2),s2,"FLIP" if s2!=st else "no")
ev=None
cand=[f for f in flips if f[3]]
if cand:
    ev=sorted(cand,key=lambda f:-abs(float(df.loc[df.txn_id==f[0],'amount'].iloc[0])))[0][0]
print("addback: no include adjustments ->", "N/A pass")
print("ANSWER actual:",round(raw,2),"evidence:",ev)
