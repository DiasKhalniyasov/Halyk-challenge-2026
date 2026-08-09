
import pandas as pd, json
rows=[
 dict(txn_id="TXN-H4-0016",date="2025-02-27",category="debt_drawdown",amount=6308442.71,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H4-0021",date="2025-05-06",category="debt_drawdown",amount=float('nan'),currency="USD",counterparty="Eurasian Development Bank"),
 dict(txn_id="TXN-H4-0026",date="2025-06-27",category="opex",amount=-4102336.19,currency="USD",counterparty="Taldykorgan Plant Services LLP"),
 dict(txn_id="TXN-H4-0028",date="2025-08-11",category="other",amount=-264770.42,currency="USD",counterparty="Zhetysu Capital L.L.P."),
 dict(txn_id="TXN-H4-0030",date="2025-09-18",category="revenue",amount=7204918.55,currency="USD",counterparty="KEGOC National Grid JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['killed']=False
cov={"formula":"cat('debt_drawdown') / (cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"3.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjs=[{"kind":"set_amount","txn_id":"TXN-H4-0021","amount":3406215.88,"actual_category_of_txn":"debt_drawdown"}]
for a in adjs:
    if a['kind']=='set_amount': df.loc[df.txn_id==a['txn_id'],'amount']=a['amount']
addback_gate = all(a['kind']!='include' for a in adjs)  # no includes -> vacuous YES
print("includes present:", not addback_gate, "-> addback case: none exist")
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
def mk(d):
    def cat(n):
        m=(d.category==n)&(~d.killed)&(d.date>=p0)&(d.date<=p1)
        return float(d.loc[m,'amount'].abs().sum())
    def rp():
        rel={'zhetysu capital'}
        import re
        def norm(s):
            s=re.sub(r'[^a-z ]','',s.lower()); s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s); return ' '.join(s.split())
        m=(~d.killed)&(d.amount<0)&(d.date>=p0)&(d.date<=p1)&d.counterparty.map(lambda c: norm(c) in rel)
        return float(d.loc[m,'amount'].abs().sum())
    return cat,rp
def ext(k): return {}[k]
def raw(d):
    cat,rp=mk(d); return eval(cov['formula'],{'cat':cat,'rp':rp,'ext':ext})
import operator
ops={'<=':operator.le,'<':operator.lt,'>=':operator.ge,'>':operator.gt}
thr=eval(cov['threshold'],{'cat':mk(df)[0],'rp':mk(df)[1],'ext':ext})
v=raw(df); st="COMPLIANT" if ops[cov['compliance_op']](v,thr) else "BREACH"
cat,rp=mk(df)
print("formula eval'd:",cov['formula'])
print("debt_drawdown",cat('debt_drawdown'),"revenue",cat('revenue'),"opex",cat('opex'))
print("raw",v,"thr",thr,"op",cov['compliance_op'],"status",st,"actual",round(v,2))
inc=[t for t in df.txn_id if df.set_index('txn_id').loc[t,'category'] in ('debt_drawdown','revenue','opex')]
inc=sorted(set(inc+[a['txn_id'] for a in adjs]))
flips=[]
for t in inc:
    d=df.copy(); d.loc[d.txn_id==t,'killed']=True
    try: v2=raw(d); s2="COMPLIANT" if ops[cov['compliance_op']](v2,thr) else "BREACH"
    except ZeroDivisionError: v2=float('inf'); s2="BREACH"
    flips.append((t,v2,s2,s2!=st)); print("CF",t,round(v2,4),s2,"FLIP" if s2!=st else "-")
cands=[f[0] for f in flips if f[3]]
touched={a['txn_id'] for a in adjs}
num=set(df[df.category=='debt_drawdown'].txn_id)
ev=None
if cands:
    ev=sorted(cands,key=lambda t:(0 if t in touched else 1,0 if t in num else 1,-abs(df.set_index('txn_id').loc[t,'amount'])))[0]
print("candidates",cands,"evidence",ev)
print("GATES formula YES counterfactual",len(flips)==len(inc),"addback",addback_gate,"arith YES")
