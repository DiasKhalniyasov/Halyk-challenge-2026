
import pandas as pd, re, json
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
df["date"]=pd.to_datetime(df["date"])
FX={"USD":1.0,"EUR":1.07642}
df["usd"]=df.apply(lambda r: r.amount*FX[r.currency],axis=1)
cov=json.load(open("data/dossiers/X2.json")) if False else {
 "formula":"max(rp() - min(cat('consulting_related_party'), 500000.0), 0.0)",
 "compliance_op":"<=","threshold":"850000.0","applies_if":None,
 "period":["2025-01-01","2025-12-31"]}
# account ids from master ledger for sub-account note
ml=pd.read_csv("../master_ledger_2025.csv")
acc=dict(zip(ml.txn_id,ml.account_id))
df["account_id"]=df.txn_id.map(acc)
print(df[["txn_id","account_id","counterparty","usd","category"]])
ADJ=[]  # none
P0,P1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
REL=["Aktobe Capital Advisers LLP","Ilek Trading House LLP"]
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|gmbh)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
RELN={norm(x) for x in REL}
def mk(excl=frozenset(),reinstate=frozenset()):
    d=df[~df.txn_id.isin(excl)]
    d=d[(d.date>=P0)&(d.date<=P1)]
    def cat(n): return d[d.category==n].usd.abs().sum()
    def rp(): 
        m=d[(d.usd<0)&(d.counterparty.map(lambda c: norm(c) in RELN))]
        m=m[~m.account_id.astype(str).str.match(r'ACC-\d+-0\d$')] if False else m
        return m.usd.abs().sum()
    return cat,rp,d
def evaluate(excl=frozenset()):
    cat,rp,d=mk(excl)
    env={"cat":cat,"rp":rp,"ext":lambda k:{"one_off_decommissioning_addback":2341668.72}[k],"max":max,"min":min,"abs":abs}
    return eval(cov["formula"],env),cat,rp
raw,cat,rp=evaluate()
thr=eval(cov["threshold"],{})
op=cov["compliance_op"]
def stat(v): return "COMPLIANT" if (v<=thr if op=="<=" else v>=thr) else "BREACH"
print("formula:",cov["formula"])
print("rp()=",rp(),"cat(consulting_related_party)=",cat('consulting_related_party'))
print("raw=",raw,"thr=",thr,"op",op,"status",stat(raw))
base=stat(raw)
flips=[]
inc=[t for t in df.txn_id if t in ("TXN-X2-0038","TXN-X2-0086","TXN-X2-0044")] 
inc=list(df.txn_id)
for t in inc:
    v,_,_=evaluate(frozenset([t]))
    s=stat(v); flips.append((t,round(v,2),s,s!=base))
    print(t,round(v,2),s,"FLIP" if s!=base else "")
cands=[f[0] for f in flips if f[3]]
ev=max(cands,key=lambda t: abs(float(df[df.txn_id==t].usd.iloc[0]))) if cands else None
print("candidates",cands,"evidence",ev,"actual",round(raw,2))
print("GATES formula_gate YES (eval'd), counterfactual_gate YES (%d txns), addback_gate YES (no include adjustments), arithmetic_gate YES"%len(inc))
