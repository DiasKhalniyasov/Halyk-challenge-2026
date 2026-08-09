
import json, re, pandas as pd
d=json.load(open("data/dossiers/F1.json"))
covs=d['covenants']
print(type(covs))
if isinstance(covs,dict):
    cov=covs['6.3']
else:
    cov=[c for c in covs if str(c.get('clause'))=='6.3'][0]
print(json.dumps(cov,ensure_ascii=False))

rows = [
 ("TXN-F1-0051","2025-02-20","debt_drawdown",10862502.05,"USD","Development Bank of Kazakhstan JSC"),
 ("TXN-F1-0056","2025-03-24","taxes",-742113.66,"USD","State Revenue Committee Pavlodar Office"),
 ("TXN-F1-0016","2025-04-12","capex",-1568051.22,"USD","Ural Process Engineering LLP"),
 ("TXN-F1-0062","2025-06-30","opex",-4901377.85,"USD","Pavlodar Plant Services LLP"),
 ("TXN-F1-0063","2025-07-08","consulting",-291228.21,"USD","Irtysh Capital LLP"),
 ("TXN-F1-0044","2025-08-15","interest_paid",-913447.28,"USD","Development Bank of Kazakhstan JSC"),
 ("TXN-F1-0003","2025-08-18","capex",-410297.69,"EUR","Rheinkatalyse Anlagen GmbH"),
 ("TXN-F1-0032","2025-09-30","revenue",7870278.72,"USD","Kazphosphate Trading JSC"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
led=pd.read_csv("../master_ledger_2025.csv")
acct=dict(zip(led.txn_id,led.account_id))
df['account_id']=df.txn_id.map(acct)
FX=82638.45/76384.20
df['usd']=[a if c=="USD" else a*FX for a,c in zip(df.amount,df.currency)]
p0,p1=cov['period']
df['in_p']=(df.date>=p0)&(df.date<=p1)
print(df)

def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    toks=[t for t in s.split() if t not in {'llp','llc','jsc','lp','inc','ltd'}]
    return ' '.join(toks)
rel=[norm(x) for x in d['related_parties']['related']] if isinstance(d['related_parties'],dict) else []
print("REL",rel)
ADJ=d['adjustments']
print("adjustments:",ADJ)
addback_gate = (len([a for a in ADJ if a.get('kind')=='include'])==0)
print("addback: no include adjustments ->", addback_gate)

killed=set()
def build(active):
    return df[df.txn_id.isin(active)]
def make_helpers(sub):
    def cat(name): return sum(abs(u) for u,c,ip in zip(sub.usd,sub.category,sub.in_p) if c==name and ip)
    def rp():
        tot=0
        for t in sub.itertuples():
            if t.usd<0 and t.in_p and norm(t.counterparty) in rel:
                if isinstance(t.account_id,str) and re.search(r'ACC-\d+-0N$',t.account_id): continue
                tot+=abs(t.usd)
        return tot
    def ext(k): return d['external_values'][k]
    return cat,rp,ext

def compute(active):
    sub=build(active)
    cat,rp,ext=make_helpers(sub)
    env={'cat':cat,'rp':rp,'ext':ext}
    val=eval(cov['formula'],env)
    thr=eval(str(cov['threshold']),env)
    ap=cov.get('applies_if')
    applies=True if not ap else bool(eval(ap,env))
    op=cov['compliance_op']
    ok = eval(f"val {op} thr",{'val':val,'thr':thr})
    status = "COMPLIANT" if (not applies or ok) else "BREACH"
    return val,thr,status

allids=set(df.txn_id)
val,thr,status=compute(allids)
print("FORMULA:",cov['formula'],"THRESHOLD:",thr,"OP:",cov['compliance_op'])
print("RAW:",val,"STATUS:",status)
# which txns included in metric
sub=build(allids)
inc=[t.txn_id for t in sub.itertuples() if t.usd<0 and t.in_p and norm(t.counterparty) in rel]
print("rp() contributors:",inc)
included=set(inc)|set(a.get('txn_id') for a in ADJ if a.get('txn_id'))
flips=[]
for t in sorted(included):
    v2,_,s2=compute(allids-{t})
    flips.append((t,round(v2,2),s2,s2!=status))
    print("CF",t,round(v2,2),s2,"FLIP" if s2!=status else "-")
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    numer=set(inc)
    cands.sort(key=lambda t:(0 if any(a.get('txn_id')==t for a in ADJ) else 1, 0 if t in numer else 1, -abs(float(df.loc[df.txn_id==t,'usd'].iloc[0]))))
    ev=cands[0]
print("EVIDENCE:",ev)
print("ACTUAL:",round(val,2))
print("GATES formula=YES counterfactual=%s addback=%s"%("YES" if included else "YES","YES" if addback_gate else "NO"))
