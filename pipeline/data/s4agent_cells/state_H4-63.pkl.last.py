
import re, json, pandas as pd
cov={"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=","threshold":"200000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 dict(txn_id="TXN-H4-0016",date="2025-02-27",category="debt_drawdown",amount=6308442.71,currency="USD",counterparty="Development Bank of Kazakhstan JSC",account_id="ACC-7504-2025"),
 dict(txn_id="TXN-H4-0021",date="2025-05-06",category="debt_drawdown",amount=None,currency="USD",counterparty="Eurasian Development Bank",account_id="ACC-7504-2025"),
 dict(txn_id="TXN-H4-0026",date="2025-06-27",category="opex",amount=-4102336.19,currency="USD",counterparty="Taldykorgan Plant Services LLP",account_id="ACC-7504-2025"),
 dict(txn_id="TXN-H4-0028",date="2025-08-11",category="other",amount=-264770.42,currency="USD",counterparty="Zhetysu Capital L.L.P.",account_id="ACC-7504-2025"),
 dict(txn_id="TXN-H4-0030",date="2025-09-18",category="revenue",amount=7204918.55,currency="USD",counterparty="KEGOC National Grid JSC",account_id="ACC-7504-2025"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True
adjs=[{"kind":"set_amount","txn_id":"TXN-H4-0021","amount":3406215.88,"actual_category_of_txn":"debt_drawdown"}]
for a in adjs:
    if a['kind']=='set_amount': df.loc[df.txn_id==a['txn_id'],'amount']=a['amount']
excluded=set(a['txn_id'] for a in adjs if a['kind']=='exclude')
includes=[a for a in adjs if a['kind']=='include']
addback_gate = "YES"; print("addback: no include-type adjustments ->", includes)
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
related=["Zhetysu Capital LLP"]
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]','',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return ' '.join(s.split())
rel_norm={norm(r) for r in related}
def usd(r): return r['amount']  # all USD
def mk(dropped=None, reinstate=None):
    d=df[~df.txn_id.isin(excluded-set(reinstate or []))]
    d=d[d.genuine & (d.date>=p0)&(d.date<=p1)]
    if dropped: d=d[d.txn_id!=dropped]
    def cat(n): return sum(abs(usd(r)) for _,r in d.iterrows() if r['category']==n)
    def rp():
        tot=0; ids=[]
        for _,r in d.iterrows():
            if usd(r)<0 and norm(r['counterparty']) in rel_norm:
                tot+=abs(usd(r)); ids.append(r['txn_id'])
        mk.rp_ids=ids
        return tot
    def ext(k): return {}[k]
    return cat,rp,ext,d
cat,rp,ext,d=mk()
raw=eval(cov['formula'],{"cat":cat,"rp":rp,"ext":ext})
thr=eval(cov['threshold'],{"cat":cat,"rp":rp,"ext":ext})
import operator
ops={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
def stat(v): return "COMPLIANT" if ops[cov['compliance_op']](v,thr) else "BREACH"
status=stat(raw)
print("formula eval'd:",repr(cov['formula']),"raw=",raw,"thr=",thr,"op",cov['compliance_op'],"status",status)
print("rp contributing ids:",mk.rp_ids)
included=set(mk.rp_ids)|{a['txn_id'] for a in adjs}
flips=[]
for t in sorted(included):
    if t in excluded:
        c2,r2,e2,_=mk(reinstate=[t])
    else:
        c2,r2,e2,_=mk(dropped=t)
    v=eval(cov['formula'],{"cat":c2,"rp":r2,"ext":e2}); s=stat(v)
    flips.append((t,v,s,s!=status)); print("CF",t,v,s,"FLIP" if s!=status else "-")
cands=[f[0] for f in flips if f[3]]
adj_ids={a['txn_id'] for a in adjs}
def key(t): return (0 if t in adj_ids else 1, 0 if t in mk.rp_ids else 1, -abs(df.loc[df.txn_id==t,'amount'].iloc[0]))
ev=sorted(cands,key=key)[0] if cands else None
actual=round(raw,2)
print("ANSWER",status,actual,ev,"gates: formula YES, cf YES over",sorted(included),"addback",addback_gate,"arith: raw",raw)
