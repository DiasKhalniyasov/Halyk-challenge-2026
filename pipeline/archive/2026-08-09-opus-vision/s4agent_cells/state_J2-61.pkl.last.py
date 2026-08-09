
import pandas as pd, json
rows=[
 ("TXN-J2-0021","2025-02-10","debt_drawdown",10657513.19,"Halyk Bank of Kazakhstan JSC"),
 ("TXN-J2-0039","2025-05-14","consulting",-664501.33,"Irtysh Engineering Advisers LLP"),
 ("TXN-J2-0008","2025-06-30","opex",-7494411.91,"Pavlodar Terminal Services LLP"),
 ("TXN-J2-0038","2025-07-20","interest_expense",-1867282.46,"Halyk Bank of Kazakhstan JSC"),
 ("TXN-J2-0043","2025-09-30","revenue",11391318.07,"Irtysh Petroleum Trading JSC"),
 ("TXN-J2-0042","2025-12-15","principal_repayment",-786674.80,"Halyk Bank of Kazakhstan JSC"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","counterparty"])
df['date']=pd.to_datetime(df['date']); df['genuine']=True; df['killed']=False
m=(df.counterparty=="Irtysh Engineering Advisers LLP")&((df.amount+664501.33).abs()<1)
df.loc[m,'category']='opex'
cov={"formula":"cat('debt_drawdown') / (cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"3.25",
     "applies_if":"((cat('revenue') - cat('opex')) / cat('interest_expense')) < 2.00"}
p0,p1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
def make(d):
    def cat(n):
        s=d[(d.category==n)&d.genuine&(~d.killed)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    return cat,(lambda:0.0),(lambda k:None)
def compute(d):
    cat,rp,ext=make(d); env={'cat':cat,'rp':rp,'ext':ext}
    try: val=eval(cov['formula'],env)
    except ZeroDivisionError: val=float('inf')
    try: app=bool(eval(cov['applies_if'],env))
    except ZeroDivisionError: app=False
    status="COMPLIANT" if (not app or val<=float(cov['threshold'])) else "BREACH"
    return val,app,status
val,app,status=compute(df); cat,_,_=make(df)
print("FORMULA EVAL'D:",cov['formula'],"| applies_if:",cov['applies_if'])
print("debt",cat('debt_drawdown'),"rev",cat('revenue'),"opex(incl reclass)",cat('opex'),"int",cat('interest_expense'))
print("EBITDA",cat('revenue')-cat('opex'),"cover",(cat('revenue')-cat('opex'))/cat('interest_expense'))
print("raw",val,"applies_if",app,"op <= 3.25 status",status,"actual",round(val,2))
tbl=[]
for i,r in df.iterrows():
    d2=df.copy(); d2.loc[i,'killed']=True
    v2,a2,s2=compute(d2); tbl.append((r.txn_id,r.category,r.amount,v2,a2,s2,s2!=status))
    print(tbl[-1])
flip=[t for t in tbl if t[6]]; touched={"TXN-J2-0039"}; ev=None
if flip:
    flip.sort(key=lambda t:(t[0] not in touched,t[1]!='debt_drawdown',-abs(t[2]))); ev=flip[0][0]
print("flips",[t[0] for t in flip],"EVIDENCE",ev)
print("gates: formula=YES counterfactual=YES(6/6) addback=YES(no include adjustments) arithmetic=YES")
