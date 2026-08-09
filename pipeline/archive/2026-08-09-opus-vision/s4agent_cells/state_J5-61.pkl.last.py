
import pandas as pd, datetime as dt

cov = {"name":"Условный лимит капитальных затрат","formula":"cat('capex')","compliance_op":"<=","threshold":"1800000.0",
"applies_if":"(ext('group_borrowings_noncurrent') + ext('group_borrowings_current') + ext('group_leases_noncurrent') + ext('group_leases_current')) / (ext('group_operating_profit') + ext('group_dep_amort')) > 3.50",
"period":["2025-01-01","2025-12-31"]}
EXT={"group_borrowings_noncurrent":12307582.98,"group_borrowings_current":16547803.45,
"group_leases_noncurrent":19699694.24,"group_leases_current":47335709.98,
"group_operating_profit":6988910.64,"group_dep_amort":18195445.38}
FX={"USD":1.0,"EUR":1.14}
rows=[
 dict(txn_id="TXN-J5-0013",date="2025-02-19",category="other",amount=8478951.48,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-J5-0014",date="2025-05-08",category="capex",amount=-1381503.51,currency="USD",counterparty="Kazakh Industrial Systems LLP"),
 dict(txn_id="TXN-J5-0011",date="2025-07-11",category="opex",amount=-6742807.62,currency="USD",counterparty="Karaganda Plant Services LLP"),
 dict(txn_id="TXN-J5-0023",date="2025-09-26",category="revenue",amount=9530683.89,currency="USD",counterparty="Saryarka Concentrate Offtake LLP"),
 dict(txn_id="TXN-J5-0002",date="2025-10-30",category="capex",amount=-668678.14,currency="EUR",counterparty="Nordwerk Aufbereitungstechnik GmbH"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True
df['usd']=df.amount*df.currency.map(FX)
ADJ=[]  # none
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
killed=set()
def cat(name,extra_kill=frozenset(),reinstate=frozenset()):
    m=(df.category==name)&df.genuine&(df.date>=p0)&(df.date<=p1)&(~df.txn_id.isin((killed|set(extra_kill))-set(reinstate)))
    return df.loc[m,'usd'].abs().sum()
def rp(**k): return 0.0
def ext(k): return EXT[k]
def evaluate(extra_kill=frozenset()):
    env={'cat':lambda n:cat(n,extra_kill),'rp':rp,'ext':ext}
    return eval(cov['formula'],env)
def status_of(v):
    thr=eval(cov['threshold'],{'cat':cat,'rp':rp,'ext':ext})
    applies=eval(cov['applies_if'],{'cat':cat,'rp':rp,'ext':ext})
    if not applies: return "COMPLIANT",thr,applies
    ok=eval(f"v {cov['compliance_op']} thr",{'v':v,'thr':thr})
    return ("COMPLIANT" if ok else "BREACH"),thr,applies

raw=evaluate(); status,thr,applies=status_of(raw)
print("formula eval'd:",repr(cov['formula']))
print("applies_if:",applies,"leverage=",(EXT['group_borrowings_noncurrent']+EXT['group_borrowings_current']+EXT['group_leases_noncurrent']+EXT['group_leases_current'])/(EXT['group_operating_profit']+EXT['group_dep_amort']))
print("capex rows USD:",df[df.category=='capex'][['txn_id','usd']].to_dict('records'))
print("raw=",raw,"thr=",thr,"op=",cov['compliance_op'],"status=",status)

included=[r.txn_id for r in df.itertuples() if r.category=='capex' and p0<=r.date<=p1]
flips=[]
for t in included:
    v2=evaluate({t}); s2,_,_=status_of(v2); flips.append((t,round(v2,2),s2,s2!=status))
    print("CF",t,round(v2,2),s2,"FLIP" if s2!=status else "-")
cands=[f for f in flips if f[3]]
ev=None
if cands:
    cands.sort(key=lambda f:-abs(df.loc[df.txn_id==f[0],'usd'].abs().iloc[0])); ev=cands[0][0]
print("evidence:",ev)
print("GATES formula=YES counterfactual=YES addback=YES(no include adjustments) arithmetic:",round(raw,2))
