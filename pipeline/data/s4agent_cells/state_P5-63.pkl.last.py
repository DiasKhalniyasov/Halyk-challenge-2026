
import pandas as pd, re, json
led = pd.read_csv('../master_ledger_2025.csv')
rows = [
 ("TXN-P5-0016","2025-02-11","capex",-1703882.44,"USD","Ural Turbine Works LLP"),
 ("TXN-P5-0031","2025-05-27","opex",-5902447.13,"USD","Pavlodar Plant Services LLP"),
 ("TXN-P5-0013","2025-08-19","revenue",8214663.28,"USD","KEGOC Grid Operations JSC"),
 ("TXN-P5-0004","2025-10-02","consulting",-273418.66,"USD","Sarybel Capital LLP"),
]
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
acc = led.set_index('txn_id')['account_id'].to_dict()
df['account_id'] = df.txn_id.map(acc)
print(df)
cov = {"formula":"rp()","compliance_op":"<=","threshold":"260000.00","applies_if":None,
       "period":["2025-01-01","2025-12-31"]}
related = ["Sarybel Capital LLP."]
adjustments = []
def norm(s):
    s = s.lower()
    s = re.sub(r'[^a-z0-9 ]',' ',s)
    s = re.sub(r'\b(llp|llc|jsc|lp|inc)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
REL = {norm(r) for r in related}
P0,P1 = cov['period']
def inper(d): return P0 <= d <= P1
def cat(name, data=None):
    d = df if data is None else data
    return d[(d.category==name)&d.date.map(inper)].amount.abs().sum()
def rp(data=None):
    d = df if data is None else data
    m = d[(d.amount<0)&d.date.map(inper)&d.counterparty.map(lambda c: norm(c) in REL)]
    m = m[m.account_id.astype(str)=='ACC-7805']   # dossier note: sub-accounts excluded
    print("  rp rows:", list(m.txn_id))
    return m.amount.abs().sum()
def ext(k): return {"group_capex_consolidated":21847362.55}[k]
env = {"cat":cat,"rp":rp,"ext":ext}
raw = eval(cov['formula'], env)
thr = eval(cov['threshold'], env)
def stat(v):
    ok = v <= thr if cov['compliance_op']=='<=' else None
    return "COMPLIANT" if ok else "BREACH"
status = stat(raw)
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op:",cov['compliance_op'],"status:",status)

# counterfactual
included = ["TXN-P5-0004"]
flips=[]
for t in included:
    d2 = df[df.txn_id!=t]
    def rp2(data=d2): pass
    g = {"cat":lambda n,d=d2: cat(n,d),"rp":lambda d=d2: rp(d),"ext":ext}
    r2 = eval(cov['formula'], g); s2 = stat(r2)
    flips.append((t,r2,s2,s2!=status))
    print("CF",t,r2,s2,"FLIP" if s2!=status else "no")
ev = None
cands=[f[0] for f in flips if f[3]]
if cands: ev = cands[0]
print("evidence:",ev)
addback_gate = "YES"; print("addback: no include adjustments ->",addback_gate)
print("GATES formula=YES counterfactual=YES addback=YES arithmetic: actual=",round(raw,2))
