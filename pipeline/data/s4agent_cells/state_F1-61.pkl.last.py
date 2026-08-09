
import pandas as pd
rows=[
 dict(txn_id="TXN-F1-0051",date="2025-02-20",category="debt_drawdown",amount=10862502.05,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-F1-0056",date="2025-03-24",category="taxes",amount=-742113.66,currency="USD",counterparty="State Revenue Committee Pavlodar Office"),
 dict(txn_id="TXN-F1-0016",date="2025-04-12",category="capex",amount=-1568051.22,currency="USD",counterparty="Ural Process Engineering LLP"),
 dict(txn_id="TXN-F1-0062",date="2025-06-30",category="opex",amount=-4901377.85,currency="USD",counterparty="Pavlodar Plant Services LLP"),
 dict(txn_id="TXN-F1-0063",date="2025-07-08",category="consulting",amount=-291228.21,currency="USD",counterparty="Irtysh Capital LLP"),
 dict(txn_id="TXN-F1-0044",date="2025-08-15",category="interest_paid",amount=-913447.28,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-F1-0003",date="2025-08-18",category="capex",amount=-410297.69,currency="EUR",counterparty="Rheinkatalyse Anlagen GmbH"),
 dict(txn_id="TXN-F1-0032",date="2025-09-30",category="revenue",amount=7870278.72,currency="USD",counterparty="Kazphosphate Trading JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
RATE=82638.45/76384.20
df['usd']=[a*(RATE if c=="EUR" else 1.0) for a,c in zip(df.amount,df.currency)]
print("EUR/USD rate from example:",RATE)
cov={"formula":"cat('capex')","compliance_op":"<=","threshold":"2000000.0",
 "applies_if":"(cat('debt_drawdown') / (cat('revenue') - cat('opex'))) > 3.50",
 "period":["2025-01-01","2025-12-31"]}
P0,P1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
ADJ=[]  # none
killed=set()
def sub(d): return d[(d.date>=P0)&(d.date<=P1)]
def mk(d):
    def cat(n): return sub(d[d.category==n]).usd.abs().sum()
    def rp():
        import re
        def norm(s):
            s=re.sub(r'[^a-z ]','',s.lower())
            for suf in [' llp',' llc',' jsc',' lp',' inc']: s=s.replace(suf,'')
            return s.strip()
        rel=[norm('"Irtysh Capital" LLP')]
        dd=sub(d[(d.usd<0)&(d.counterparty.map(norm).isin(rel))])
        return dd.usd.abs().sum()
    def ext(k): return {}[k]
    return cat,rp,ext
def compute(d):
    cat,rp,ext=mk(d)
    env=dict(cat=cat,rp=rp,ext=ext)
    val=eval(cov['formula'],env); thr=eval(str(cov['threshold']),env)
    ap=eval(cov['applies_if'],env) if cov['applies_if'] else True
    import operator
    op={'<=':operator.le,'>=':operator.ge,'<':operator.lt,'>':operator.gt,'==':operator.eq}[cov['compliance_op']]
    st="COMPLIANT" if (not ap or op(val,thr)) else "BREACH"
    return val,thr,ap,st
val,thr,ap,st=compute(df)
cat,rp,ext=mk(df)
print("formula eval'd:",cov['formula'])
print("capex",cat('capex'),"debt",cat('debt_drawdown'),"rev",cat('revenue'),"opex",cat('opex'))
print("leverage",cat('debt_drawdown')/(cat('revenue')-cat('opex')),"applies_if",ap)
print("raw",val,"thr",thr,"op",cov['compliance_op'],"status",st)
included=[r.txn_id for r in df.itertuples() if r.category in ('capex','debt_drawdown','revenue','opex')]
flips=[]
for t in included:
    d2=df[df.txn_id!=t]
    v2,_,a2,s2=compute(d2)
    flips.append((t,round(v2,2),a2,s2,s2!=st))
    print("CF",t,round(v2,2),a2,s2,"FLIP" if s2!=st else "-")
cands=[f for f in flips if f[4]]
ev=None
if cands:
    num=[f for f in cands if df.set_index('txn_id').loc[f[0],'category']=='capex']
    pool=num or cands
    ev=max(pool,key=lambda f: abs(df.set_index('txn_id').loc[f[0],'usd']))[0]
print("ADDBACK: no include adjustments -> gate YES (vacuous)")
print("ANSWER",st,round(val,2),ev)
