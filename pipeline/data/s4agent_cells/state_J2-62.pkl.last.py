
import pandas as pd
rows=[
 dict(txn_id="TXN-J2-0021",date="2025-02-10",category="debt_drawdown",amount=10657513.19,currency="USD",cp="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-J2-0039",date="2025-05-14",category="consulting",amount=-664501.33,currency="USD",cp="Irtysh Engineering Advisers LLP"),
 dict(txn_id="TXN-J2-0008",date="2025-06-30",category="opex",amount=-7494411.91,currency="USD",cp="Pavlodar Terminal Services LLP"),
 dict(txn_id="TXN-J2-0038",date="2025-07-20",category="interest_expense",amount=-1867282.46,currency="USD",cp="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-J2-0043",date="2025-09-30",category="revenue",amount=11391318.07,currency="USD",cp="Irtysh Petroleum Trading JSC"),
 dict(txn_id="TXN-J2-0042",date="2025-12-15",category="principal_repayment",amount=-786674.80,currency="USD",cp="Halyk Bank of Kazakhstan JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
# adjustment: reclass consulting->opex for Irtysh Engineering Advisers LLP -664501.33
m=(df.cp=="Irtysh Engineering Advisers LLP")&((df.amount-(-664501.33)).abs()<1)
df.loc[m,'category']='opex'
touched=set(df.loc[m,'txn_id'])
P0,P1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
cov={"formula":"(cat('revenue') - cat('opex')) / (cat('interest_expense') + cat('principal_repayment'))",
 "op":">=","threshold":"1.30 if (cat('debt_drawdown') / (cat('revenue') - cat('opex'))) <= 3.00 else 1e18"}
def mk(d):
    def cat(n): 
        s=d[(d.category==n)&(d.date>=P0)&(d.date<=P1)]
        return float(s.amount.abs().sum())
    return {'cat':cat,'rp':lambda:0.0,'ext':lambda k:None}
def run(d):
    env=mk(d)
    v=eval(cov['formula'],{},env); t=eval(cov['threshold'],{},env)
    st="COMPLIANT" if v>=t else "BREACH"
    return v,t,st
env=mk(df)
for c in ['revenue','opex','interest_expense','principal_repayment','debt_drawdown']:
    print(c,env['cat'](c))
v,t,st=run(df)
print("formula:",cov['formula']); print("raw",v,"threshold",t,"op >=","status",st)
included=[r.txn_id for r in df.itertuples() if r.category in ('revenue','opex','interest_expense','principal_repayment','debt_drawdown')]
flips=[]
for tid in included:
    d2=df[df.txn_id!=tid]
    try: v2,t2,s2=run(d2)
    except ZeroDivisionError: v2,t2,s2=float('inf'),None,"COMPLIANT"
    flips.append((tid,round(v2,4) if v2==v2 else v2,t2,s2,s2!=st))
    print(tid,v2,t2,s2,"FLIP" if s2!=st else "")
cands=[f[0] for f in flips if f[4]]
def key(tid):
    r=df[df.txn_id==tid].iloc[0]
    return (0 if tid in touched else 1, 0 if r.category in('revenue','opex') else 1, -abs(r.amount))
ev=sorted(cands,key=key)[0] if cands else None
print("candidates",cands,"evidence",ev,"actual",round(v,2))
print("addback: no include-type adjustments -> gate YES")
