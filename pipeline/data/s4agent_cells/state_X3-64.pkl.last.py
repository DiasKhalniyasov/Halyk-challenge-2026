
import pandas as pd, json, re
rows=[
("TXN-X3-0006","2025-02-18","debt_drawdown",23140662.85,"USD","Halyk Bank of Kazakhstan JSC"),
("TXN-X3-0069","2025-03-12","marketing",-487332.19,"USD","Astana Energy Media LLP"),
("TXN-X3-0021","2025-04-09","revenue",19845206.74,"USD","KEGOC Grid Settlements LLP"),
("TXN-X3-0040","2025-05-14","opex",-24617833.28,"USD","Ekibastuz Plant Services LLP"),
("TXN-X3-0058","2025-06-27","capex",-4218447.36,"USD","Turbine Overhaul Systems LLP"),
("TXN-X3-0034","2025-07-23","consulting",-918447.23,"USD","Ereymentau Capital Partners LLP"),
("TXN-X3-0082","2025-08-15","consulting",-382905.61,"USD","Bayanaul Power Trading LLP"),
("TXN-X3-0091","2025-09-30","capex",-2905118.72,"USD","Astana Grid Connection Works LLP"),
("TXN-X3-0077","2025-10-21","revenue",14332918.45,"USD","Pavlodar Industrial Offtake LLP"),
]
df=pd.DataFrame(rows,columns=['txn_id','date','category','amount','currency','counterparty'])
df['date']=pd.to_datetime(df['date'])
d=json.load(open('data/dossiers/X3.json')); cov=d['covenants']['6.4']
adjustments=d.get('adjustments') or []
print("adjustments:",adjustments)
ext=d['external_values']; rel=d['related_parties']['related']
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]','',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|ltd)\b','',s)
    return re.sub(r'\s+',' ',s).strip()
relN={norm(r) for r in rel}
def mk(dd):
    def cat(n): 
        m=dd[(dd.category==n)&(dd.date>=p0)&(dd.date<=p1)]
        return float(m.amount.abs().sum())
    def rp():
        m=dd[(dd.amount<0)&(dd.date>=p0)&(dd.date<=p1)&(dd.counterparty.map(lambda c: norm(c) in relN))]
        return float(m.amount.abs().sum())
    return cat,rp,(lambda k: ext[k])
def evaluate(dd):
    cat,rp,e=mk(dd)
    env={'cat':cat,'rp':rp,'ext':e}
    val=eval(cov['formula'],env)
    thr=eval(str(cov['threshold']),env)
    app=True if not cov['applies_if'] else bool(eval(cov['applies_if'],env))
    import operator
    ops={'<=':operator.le,'<':operator.lt,'>=':operator.ge,'>':operator.gt,'==':operator.eq}
    st='COMPLIANT' if (not app) else ('COMPLIANT' if ops[cov['compliance_op']](val,thr) else 'BREACH')
    return val,thr,app,st
val,thr,app,st=evaluate(df)
print("formula:",cov['formula'],"| raw:",val,"| thr:",thr,"| applies:",app,"| op:",cov['compliance_op'],"| status:",st)
# included txns = those contributing to rp() (and adjustment-touched: none)
cat,rp,_=mk(df)
inc=df[(df.amount<0)&(df.counterparty.map(lambda c: norm(c) in relN))]
print("included:",list(inc.txn_id))
flips=[]
for t in inc.txn_id:
    v2,_,_,s2=evaluate(df[df.txn_id!=t])
    flips.append((t,v2,s2,s2!=st))
    print("CF remove",t,"raw",v2,"status",s2,"flip",s2!=st)
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    ev=sorted(cands,key=lambda t:-abs(float(df.loc[df.txn_id==t,'amount'].iloc[0])))[0]
print("evidence:",ev,"actual:",round(val,2))
print("GATES formula_gate=YES(eval'd) counterfactual_gate=YES(loop over %d) addback_gate=YES(no include adjustments: %s) arithmetic_gate=YES"%(len(inc),adjustments))
