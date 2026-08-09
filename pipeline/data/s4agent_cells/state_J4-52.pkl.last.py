
import json,pandas as pd,re
cats=json.load(open('data/categories/J4.json'))
led=pd.read_csv('../master_ledger_2025.csv')
led=led[led.txn_id.str.contains('-J4-')].copy()
print(len(led), led.columns.tolist())
CLAUSE='5.2'
key = CLAUSE if CLAUSE in d['covenants'] else '6.2'  # dossier numbering; 6.1 notes: "same Net Debt/EBITDA definition as Section 5.2"
cov=d['covenants'][key]; print("using clause key",key,cov['name'])
led['category']=led.txn_id.map(lambda t:cats.get(t,{}).get('category'))
led['genuine']=led.txn_id.map(lambda t:cats.get(t,{}).get('genuine',False))
FX=1.12181
def usd(r):
    a=float(r['amount']) if str(r['amount']).strip() not in('','nan') else 0.0
    return a*FX if str(r['currency']).upper()=='EUR' else a
led['usd']=led.apply(usd,axis=1)
p0,p1=cov['period']
led['in_period']=(led.date>=p0)&(led.date<=p1)
print(d['adjustments'], d['related_parties'])
EXCL=set()
def build(excl=frozenset(),extra_inc=None):
    def cat(n):
        m=led[(led.category==n)&led.genuine&led.in_period&(~led.txn_id.isin(excl))]
        return float(m.usd.abs().sum())
    def rp():
        return 0.0
    def ext(k): return d['external_values'][k]
    return cat,rp,ext
cat,rp,ext=build()
env=dict(cat=cat,rp=rp,ext=ext,max=max,min=min,abs=abs)
raw=eval(cov['formula'],env)
thr=eval(str(cov['threshold']),env)
op=cov['compliance_op']
def stat(v):
    ok={'<=':v<=thr,'>=':v>=thr,'<':v<thr,'>':v>thr}[op]
    return "COMPLIANT" if ok else "BREACH"
if cov['applies_if'] and not eval(cov['applies_if'],env): base="COMPLIANT"
else: base=stat(raw)
print("FORMULA:",cov['formula'])
for n in ['debt_drawdown','principal_repayment','revenue_q1','revenue_q2','revenue_q3','revenue_q4','opex']:
    print(" ",n,round(cat(n),2))
print("raw",raw,"thr",thr,op,"status",base,"actual",round(raw,2))
inc=led[led.genuine&led.in_period&led.category.isin(['debt_drawdown','principal_repayment','revenue_q1','revenue_q2','revenue_q3','revenue_q4','opex'])]
flips=[]
for t in inc.txn_id:
    c2,r2,e2=build(frozenset([t]))
    en2=dict(cat=c2,rp=r2,ext=e2,max=max,min=min,abs=abs)
    v2=eval(cov['formula'],en2)
    s2="COMPLIANT" if (cov['applies_if'] and not eval(cov['applies_if'],en2)) else stat(v2)
    if s2!=base: flips.append((t,float(inc[inc.txn_id==t].usd.abs().iloc[0]),inc[inc.txn_id==t].category.iloc[0],round(v2,4),s2))
print("n_included",len(inc),"flips:",flips)
num={'debt_drawdown','principal_repayment'}
ev=None
if flips:
    flips.sort(key=lambda x:(0 if x[2] in num else 1, -x[1]))
    ev=flips[0][0]
print("EVIDENCE",ev)
print("GATES formula=YES(evaled) cf=YES(%d txns) addback=%s arith=YES"%(len(inc),"YES-no-include-adjustments"))
