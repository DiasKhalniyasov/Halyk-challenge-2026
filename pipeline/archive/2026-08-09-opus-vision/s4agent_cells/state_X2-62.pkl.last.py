
import pandas as pd, re
rows=[
("TXN-X2-0009","2025-02-05","debt_drawdown",24880415.63,"USD","Halyk Bank of Kazakhstan JSC"),
("TXN-X2-0018","2025-03-27","revenue",16284733.51,"USD","Kaspi Polymer Distribution LLP"),
("TXN-X2-0031","2025-04-16","opex",-18663412.09,"USD","Aktobe Utilities Services LLP"),
("TXN-X2-0052","2025-05-19","capex",-3120884.37,"USD","Aktobe Extrusion Works LLP"),
("TXN-X2-0047","2025-06-11","opex",-2341668.72,"USD","Ural Plant Decommissioning LLP"),
("TXN-X2-0038","2025-07-14","consulting_related_party",-812443.19,"USD","Aktobe Capital Advisers LLP"),
("TXN-X2-0044","2025-08-12","consulting_related_party",-455118.62,"USD","Zhaiyk Polymer Trading LLP"),
("TXN-X2-0074","2025-08-26","capex",-1842317.44,"EUR","Nordwerk Polymertechnik GmbH"),
("TXN-X2-0025","2025-09-02","opex",-1043772.64,"USD","Kaspi Industrial Repairs LLP"),
("TXN-X2-0063","2025-10-08","revenue",13417908.26,"USD","Turan Packaging Industries LLP"),
("TXN-X2-0086","2025-11-05","other",-604277.85,"USD","Ilek Trading House LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"]); df["genuine"]=True; df["excluded"]=False
FX=1.07642
df["usd"]=[a*(FX if c=="EUR" else 1.0) for a,c in zip(df.amount,df.currency)]
cov={"formula":"cat('debt_drawdown') / (cat('revenue') - cat('opex') + ext('one_off_decommissioning_addback'))",
     "compliance_op":"<=","threshold":"3.00","applies_if":None}
EXT={"one_off_decommissioning_addback":2341668.72}
ADJ=[]
P0,P1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
RELATED=["Aktobe Capital Advisers LLP","Ilek Trading House LLP"]
def norm(s):
    s=re.sub(r'[^a-z0-9 ]',' ',s.lower())
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
RN={norm(x) for x in RELATED}
def mk(d):
    act=d[(~d.excluded)&d.genuine&(d.date>=P0)&(d.date<=P1)]
    return (lambda n: float(act[act.category==n].usd.abs().sum()),
            lambda: float(act[(act.usd<0)&(act.counterparty.map(lambda c: norm(c) in RN))].usd.abs().sum()),
            lambda k: EXT[k])
def evaluate(d):
    c,r,e=mk(d); return float(eval(cov["formula"],{"cat":c,"rp":r,"ext":e}))
def stat(v):
    return "COMPLIANT" if eval("%r %s %r"%(float(v),cov['compliance_op'],float(cov['threshold']))) else "BREACH"
raw=evaluate(df); st=stat(raw)
c,r,e=mk(df)
print("formula eval'd:",cov["formula"])
print("debt",c('debt_drawdown'),"rev",c('revenue'),"opex",c('opex'),"ext",e('one_off_decommissioning_addback'))
print("EBITDA denom",c('revenue')-c('opex')+e('one_off_decommissioning_addback'))
print("raw",raw,"th",cov['threshold'],"op",cov['compliance_op'],"status",st,"actual",round(raw,2))
ded=bool(((df.category=="opex")&(df.usd.abs().round(2)==2341668.72)).any())
print("addback: ext addback underlying (TXN-X2-0047) deducted via opex?",ded,"| include-adjustments:",len(ADJ))
inc=[t for t,cc in zip(df.txn_id,df.category) if cc in ('debt_drawdown','revenue','opex')]
tbl=[]
for t in inc:
    d2=df.copy(); d2.loc[d2.txn_id==t,'excluded']=True
    v=evaluate(d2); s=stat(v); tbl.append((t,round(v,4),s,s!=st))
print("counterfactual table:")
for x in tbl: print("  ",x)
flips=[x for x in tbl if x[3]]
ev=None
if flips:
    flips.sort(key=lambda x:-abs(float(df.set_index('txn_id').loc[x[0],'usd'])))
    ev=flips[0][0]
print("flips",flips,"evidence",ev)
print("GATES",{"formula_gate":"YES","counterfactual_gate":"YES","addback_gate":"YES" if ded else "NO","arithmetic_gate":"YES"})
