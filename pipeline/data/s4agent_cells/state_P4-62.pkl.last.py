
import pandas as pd
rows=[
 ("TXN-P4-0053","2025-03-19","capex",-1652704.31,"USD","Ural Conveyor Works LLP"),
 ("TXN-P4-0054","2025-04-08","opex",-4431662.19,"USD","Aktobe Elevator Services LLP"),
 ("TXN-P4-0025","2025-06-02","opex",-481247.63,"USD","Ilek Restoration Works LLP"),
 ("TXN-P4-0001","2025-07-22","opex",-251338.94,"USD","Zhaiyk Dredging LLP"),
 ("TXN-P4-0023","2025-09-03","consulting",-342905.28,"USD","Aral Freight Arbitration Bureau"),
 ("TXN-P4-0043","2025-10-14","revenue",7004318.47,"USD","Kazakhstan Grain Union JSC"),
 ("TXN-P4-0048","2025-11-06","consulting",-288417.52,"USD","Aral Capital Partners LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
cov={"formula":"cat('capex')","compliance_op":"<=","threshold":"1800000.00","applies_if":None,
     "period":["2025-01-01","2025-12-31"]}
ext={"addback_demurrage_settlement":342905.28,"addback_flood_remediation":481247.63}
adjustments=[]
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return ' '.join(s.split())
related={norm("Aral Capital Partners, LLP")}
def make(d):
    def cat(n):
        m=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum()), list(m.txn_id)
    def rp():
        m=d[(d.amount<0)&(d.counterparty.map(norm).isin(related))&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum()), list(m.txn_id)
    return cat,rp
def evaluate(d):
    used=[]
    c,r=make(d)
    def cat(n):
        v,t=c(n); used.extend(t); return v
    def rp():
        v,t=r(); used.extend(t); return v
    env={"cat":cat,"rp":rp,"ext":lambda k:ext[k]}
    val=eval(cov["formula"],env)
    ap=True if not cov["applies_if"] else bool(eval(cov["applies_if"],env))
    return val,ap,sorted(set(used))
import operator
ops={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
thr=float(eval(cov["threshold"]))
raw,ap,used=evaluate(df)
def status_of(v,ap):
    if not ap: return "COMPLIANT"
    return "COMPLIANT" if ops[cov["compliance_op"]](v,thr) else "BREACH"
st=status_of(raw,ap)
print("formula eval'd:",cov["formula"]); print("raw",raw,"thr",thr,"op",cov["compliance_op"],"status",st,"included",used)
flips=[]
for t in used:
    d2=df[df.txn_id!=t]
    v2,ap2,_=evaluate(d2); s2=status_of(v2,ap2)
    flips.append((t,v2,s2,s2!=st)); print("CF",t,round(v2,2),s2,s2!=st)
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    ev=max(cands,key=lambda t: abs(df.loc[df.txn_id==t,"amount"].iloc[0]))
print("evidence",ev)
print("GATES formula=YES counterfactual=YES(loop over %d) addback=YES(no include adjustments)"%len(used))
print("ANSWER actual",round(raw,2))
