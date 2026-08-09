
import pandas as pd
rows=[
 dict(txn_id="TXN-P5-0016",date="2025-02-11",category="capex",amount=-1703882.44,currency="USD",counterparty="Ural Turbine Works LLP"),
 dict(txn_id="TXN-P5-0031",date="2025-05-27",category="opex",amount=-5902447.13,currency="USD",counterparty="Pavlodar Plant Services LLP"),
 dict(txn_id="TXN-P5-0013",date="2025-08-19",category="revenue",amount=8214663.28,currency="USD",counterparty="KEGOC Grid Operations JSC"),
 dict(txn_id="TXN-P5-0004",date="2025-10-02",category="consulting",amount=-273418.66,currency="USD",counterparty="Sarybel Capital LLP"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov={"formula":"ext('group_capex_consolidated') / abs(cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"9.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
EXT={"group_capex_consolidated":21847362.55}
adjustments=[]
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
def mk(d):
    def cat(n): 
        m=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    def rp():
        rel={"sarybel capital"}
        def norm(s):
            s=s.lower().replace('.','').replace(',','')
            for suf in [' llp',' llc',' jsc',' lp',' inc']:
                if s.endswith(suf): s=s[:-len(suf)]
            return s.strip()
        m=d[(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(lambda c:norm(c) in rel))]
        return float(m.amount.abs().sum())
    return cat,rp
def ext(k): return EXT[k]
def evaluate(d):
    cat,rp=mk(d)
    return eval(cov['formula'],{"cat":cat,"rp":rp,"ext":ext,"abs":abs})
def status_of(v):
    thr=float(eval(cov['threshold']))
    return "COMPLIANT" if eval(f"v {cov['compliance_op']} thr",{"v":v,"thr":thr}) else "BREACH"
raw=evaluate(df); st=status_of(raw)
cat,rp=mk(df)
print("revenue",cat('revenue'),"opex",cat('opex'),"ext",ext('group_capex_consolidated'))
print("formula:",cov['formula'],"raw",raw,"thr",cov['threshold'],"op",cov['compliance_op'],"status",st)
included=[t for t in df.txn_id if t in ("TXN-P5-0013","TXN-P5-0031")]
flips=[]
for t in df.txn_id:
    d2=df[df.txn_id!=t]
    try: v2=evaluate(d2); s2=status_of(v2)
    except ZeroDivisionError: v2=float('inf'); s2="BREACH"
    fl=(s2!=st)
    flips.append((t,t in included,round(v2,4) if v2!=float('inf') else 'inf',s2,fl))
    print(t,"in_metric",t in included,"raw'",v2,"status'",s2,"FLIP" if fl else "")
cands=[f for f in flips if f[4] and f[1]]
allf=[f for f in flips if f[4]]
print("flips:",allf)
ev=None
if allf:
    pool=[f for f in allf if f[1]] or allf
    pool.sort(key=lambda f:-abs(float(df[df.txn_id==f[0]].amount.iloc[0])))
    ev=pool[0][0]
print("evidence",ev,"actual",round(raw,2))
print("gates: formula YES(eval'd), cf YES(all txns), addback:",("no includes -> YES"),"arith YES")
