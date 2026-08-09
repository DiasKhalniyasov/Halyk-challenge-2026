
import pandas as pd, json, math

rows = [
 dict(txn_id="TXN-G1-0038", date="2025-03-03", category="debt_drawdown", amount=9617432.88, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-G1-0014", date="2025-05-14", category="opex", amount=-4500060.59, currency="USD", counterparty="Kokshetau Facility Services LLP"),
 dict(txn_id="TXN-G1-0048", date="2025-06-19", category="other", amount=-312904.17, currency="USD", counterparty="Astana Capital Advisers LLP"),
 dict(txn_id="TXN-G1-0020", date="2025-08-07", category="opex", amount=-690314.22, currency="USD", counterparty="Meridian Restructuring Advisers"),
 dict(txn_id="TXN-G1-0036", date="2025-08-26", category="other", amount=-384617.53, currency="USD", counterparty="Tengiz Industrial Insurance JSC"),
 dict(txn_id="TXN-G1-0037", date="2025-09-22", category="revenue", amount=8240517.36, currency="USD", counterparty="AgromashHolding KZ JSC"),
]
df = pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov = {"formula":"cat('debt_drawdown') / ((cat('revenue') - cat('opex')) + min(ext('one_off_addback_restructuring'), 0.05 * cat('revenue')))",
 "compliance_op":"<=","threshold":"3.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
ext_vals={"one_off_addback_restructuring":690314.22}
adjustments=[]
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
related=["Astana Capital Advisers L.L.P."]
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]','',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return ' '.join(s.split())
rel_norm={norm(x) for x in related}

def make(killed=()):
    d=df[~df.txn_id.isin(killed)]
    def cat(n): 
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp():
        s=d[(d.amount<0)&(d.counterparty.map(norm).isin(rel_norm))&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def ext(k): return ext_vals[k]
    return cat,rp,ext

def evaluate(killed=()):
    cat,rp,ext=make(killed)
    return eval(cov['formula'],{"cat":cat,"rp":rp,"ext":ext,"min":min,"max":max,"abs":abs})

def status_of(v):
    thr=float(eval(cov['threshold']))
    ok = v<=thr if cov['compliance_op']=='<=' else None
    return "COMPLIANT" if ok else "BREACH"

raw=evaluate()
st=status_of(raw)
cat,rp,ext=make()
print("formula:",cov['formula'])
print("revenue",cat('revenue'),"opex",cat('opex'),"debt",cat('debt_drawdown'),"addback",min(ext('one_off_addback_restructuring'),0.05*cat('revenue')))
print("raw",raw,"thr",cov['threshold'],"op",cov['compliance_op'],"status",st)

included=[t for t in df.txn_id if df.set_index('txn_id').loc[t,'category'] in ('revenue','opex','debt_drawdown')]
flips=[]
for t in included:
    v2=evaluate({t}); s2=status_of(v2)
    flips.append((t,round(v2,4),s2,s2!=st))
    print("CF",t,round(v2,4),s2,"FLIP" if s2!=st else "-")
fl=[f for f in flips if f[3]]
ev=None
if fl:
    fl.sort(key=lambda f:-abs(float(df.set_index('txn_id').loc[f[0],'amount'])))
    num=[f for f in fl if df.set_index('txn_id').loc[f[0],'category']=='debt_drawdown']
    ev=(num or fl)[0][0]
print("evidence",ev,"actual",round(raw,2))
print("addback_gate: no include-type adjustments existed -> YES")
