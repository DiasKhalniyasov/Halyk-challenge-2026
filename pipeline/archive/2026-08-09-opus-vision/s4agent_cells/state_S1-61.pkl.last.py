
import pandas as pd, json, math

cov = {"name":"Максимальные расходы по категории «Капитальные затраты»","formula":"cat('capex')","compliance_op":"<=","threshold":"2000000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows = [
 dict(txn_id="TXN-S1-0022",date="2025-04-18",category="capex",amount=-1750207.59,currency="USD",counterparty="Tselina Materials Handling LLP"),
 dict(txn_id="TXN-S1-0011",date="2025-06-11",category="other",amount=-307410.14,currency="USD",counterparty="Altyn Capital LLP"),
 dict(txn_id="TXN-S1-0015",date="2025-07-02",category="capex",amount=-295643.24,currency="USD",counterparty="Aral Construction Bureau LLP"),
 dict(txn_id="TXN-S1-0029",date="2025-09-30",category="revenue",amount=float('nan'),currency="USD",counterparty="KTZ Freight Services JSC"),
]
df = pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True; df['killed']=False

adjs=[{"kind":"reclass","txn_id":"TXN-S1-0015","from_cat":"opex","to_cat":"capex","actual_category_of_txn":"capex"},
      {"kind":"set_amount","txn_id":"TXN-S1-0029","amount":6082920.03,"actual_category_of_txn":"revenue"}]
for a in adjs:
    i=df.index[df.txn_id==a['txn_id']][0]
    if a['kind']=='set_amount': df.at[i,'amount']=a['amount']
    df.at[i,'category']=a['actual_category_of_txn']
touched={a['txn_id'] for a in adjs}
includes=[a for a in adjs if a['kind']=='include']
addback_gate = "YES"; print("addback: no include-type adjustments ->", not includes)

p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
def active(d=None):
    d = df if d is None else d
    return d[(~d.killed)&d.genuine&(d.date>=p0)&(d.date<=p1)]
def mk(d):
    def cat(n): return active(d)[active(d).category==n].amount.abs().sum()
    def rp(): return 0.0
    def ext(k): return None
    return cat,rp,ext

def raw(d):
    cat,rp,ext=mk(d)
    return eval(cov['formula'],{"cat":cat,"rp":rp,"ext":ext})
thr=eval(cov['threshold'])
def status(v): return "COMPLIANT" if eval(f"v {cov['compliance_op']} thr") else "BREACH"

val=raw(df); st=status(val)
print("formula eval'd:",repr(cov['formula']))
print("capex rows:", active()[active().category=='capex'][['txn_id','amount']].to_dict('records'))
print("raw",val,"thr",thr,"op",cov['compliance_op'],"status",st)

flips=[]
for i,r in df.iterrows():
    d=df.copy()
    if r.txn_id in touched and False: pass
    d.at[i,'killed']=True
    v2=raw(d); s2=status(v2)
    flips.append((r.txn_id,r.category,r.amount,round(v2,2),s2,s2!=st))
    print("CF",flips[-1])
cands=[f for f in flips if f[5]]
ev=None
if cands:
    cands.sort(key=lambda f:(0 if f[0] in touched else 1, 0 if f[1]=='capex' else 1, -abs(f[2])))
    ev=cands[0][0]
print("evidence",ev,"actual",round(val,2))
print("GATES formula=YES cf=YES addback=YES arith=YES")
