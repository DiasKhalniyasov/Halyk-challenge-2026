
import pandas as pd, re, json
rows = [
 dict(txn_id="TXN-G2-0007", date="2025-03-12", category="financing_inflows", amount=5264338.19, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-G2-0017", date="2025-04-17", category="asset_transfers_unrestricted", amount=-1180442.55, currency="USD", counterparty="Semey Logistics Assets LLP"),
 dict(txn_id="TXN-G2-0003", date="2025-06-11", category="other", amount=-268204.55, currency="USD", counterparty="Alatau Advisory Partners LLP"),
 dict(txn_id="TXN-G2-0030", date="2025-06-26", category="opex", amount=-3482116.73, currency="USD", counterparty="Semey Plant Services LLP"),
 dict(txn_id="TXN-G2-0024", date="2025-07-29", category="asset_transfers_unrestricted", amount=-2409317.86, currency="USD", counterparty="Irtysh Brand Holdings LLP"),
 dict(txn_id="TXN-G2-0046", date="2025-09-05", category="revenue", amount=7612884.41, currency="USD", counterparty="East Kazakhstan Trading JSC"),
]
df = pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True; df['killed']=False
cov = {"formula":"(cat('revenue') - cat('opex')) + cat('financing_inflows')","compliance_op":">=","threshold":"8000000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjustments=[]; ext={}
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=' '.join(w for w in s.split() if w not in {'llp','llc','jsc','lp','inc'})
    return s
related=[norm(x) for x in ["Alatau Advisory Partners, LLP"]]
def live(d=None):
    d = df if d is None else d
    return d[(~d.killed)&d.genuine&(d.date>=p0)&(d.date<=p1)]
def make(d):
    def cat(n): return live(d)[live(d).category==n].amount.abs().sum()
    def rp():
        l=live(d); l=l[l.amount<0]
        return l[l.counterparty.map(lambda c: norm(c) in related)].amount.abs().sum()
    return cat, rp, (lambda k: ext[k])
def compute(d):
    cat,rp,extf = make(d)
    return eval(cov['formula'], {'cat':cat,'rp':rp,'ext':extf})
def status_of(v):
    thr=eval(cov['threshold'],{'cat':make(df)[0],'rp':make(df)[1],'ext':lambda k:ext[k]})
    ok = v>=thr if cov['compliance_op']=='>=' else eval(f"v{cov['compliance_op']}thr",{'v':v,'thr':thr})
    return ("COMPLIANT" if ok else "BREACH"), thr
raw=compute(df); st,thr=status_of(raw)
print("formula eval'd:",cov['formula'])
c,_ ,_= make(df)
print("revenue",c('revenue'),"opex",c('opex'),"fin",c('financing_inflows'))
print("raw",raw,"thr",thr,"op",cov['compliance_op'],"status",st)
print("adjustments:",adjustments,"-> addback_gate: no include adjustments exist -> YES")
included=[r.txn_id for r in df.itertuples() if r.category in ('revenue','opex','financing_inflows') and p0<=r.date<=p1]
flip=[]
for t in included:
    d2=df.copy(); d2.loc[d2.txn_id==t,'killed']=True
    v2=compute(d2); s2,_=status_of(v2); flip.append((t,round(v2,2),s2,s2!=st))
    print("remove",t,"raw",round(v2,2),"status",s2,"FLIP" if s2!=st else "")
flips=[f for f in flip if f[3]]
ev=None
if flips:
    ev=sorted(flips,key=lambda f:-abs(float(df[df.txn_id==f[0]].amount.iloc[0])))[0][0]
print("evidence",ev,"actual",round(raw,2))
