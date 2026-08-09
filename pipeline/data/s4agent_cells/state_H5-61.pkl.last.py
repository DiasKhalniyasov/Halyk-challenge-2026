
import pandas as pd
rows=[
 dict(txn_id="TXN-H5-0064",date="2025-02-26",category="insurance",amount=-198663.44,currency="USD",counterparty="Kazakhinstrakh Factory Cover JSC"),
 dict(txn_id="TXN-H5-0055",date="2025-03-14",category="marketing",amount=-205440.18,currency="USD",counterparty="Semey Media Group LLP"),
 dict(txn_id="TXN-H5-0043",date="2025-04-03",category="rent",amount=-842116.29,currency="USD",counterparty="Semey Industrial Properties LLP"),
 dict(txn_id="TXN-H5-0042",date="2025-06-05",category="marketing",amount=-132880.47,currency="USD",counterparty="Tengri Brand Studio"),
 dict(txn_id="TXN-H5-0063",date="2025-06-20",category="opex",amount=-3214778.36,currency="USD",counterparty="Semey Plant Services LLP"),
 dict(txn_id="TXN-H5-0024",date="2025-07-02",category="marketing",amount=-258905.33,currency="USD",counterparty="Semey Capital Partners LLP"),
 dict(txn_id="TXN-H5-0050",date="2025-08-19",category="marketing",amount=-168215.55,currency="USD",counterparty="Irtysh Outdoor Media LLP"),
 dict(txn_id="TXN-H5-0061",date="2025-09-30",category="revenue",amount=6903551.24,currency="USD",counterparty="Magnum Cash & Carry JSC"),
 dict(txn_id="TXN-H5-0051",date="2025-11-12",category="utilities",amount=-523447.81,currency="USD",counterparty="Semey Regional Grid LLP"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov={"formula":"cat('marketing')","compliance_op":"<=","threshold":"400000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
# adjustments: both reclass to marketing; ledger already shows them as marketing -> no change
adj_touched={"TXN-H5-0042","TXN-H5-0024"}
includes=[]  # no include-type adjustments
def build(d):
    def cat(n): 
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp():
        rel={"semey capital partners"}
        import re
        def norm(x):
            x=re.sub(r'[^a-z0-9 ]','',x.lower())
            return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',x).strip()
        s=d[(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(lambda c:norm(c) in rel))]
        return float(s.amount.abs().sum())
    return cat,rp,(lambda k: {}[k])
cat,rp,ext=build(df)
raw=eval(cov['formula'],{"cat":cat,"rp":rp,"ext":ext})
thr=eval(cov['threshold'],{"cat":cat,"rp":rp,"ext":ext})
import operator
op={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}[cov['compliance_op']]
applies = True if cov['applies_if'] is None else bool(eval(cov['applies_if'],{"cat":cat,"rp":rp,"ext":ext}))
status = "COMPLIANT" if (not applies or op(raw,thr)) else "BREACH"
print("formula:",cov['formula'],"raw:",raw,"thr:",thr,"op:",cov['compliance_op'],"status:",status)

included=[r for r in rows if r['category']=='marketing']
flips=[]
for r in included:
    d2=df[df.txn_id!=r['txn_id']]
    c2,r2,e2=build(d2)
    v2=eval(cov['formula'],{"cat":c2,"rp":r2,"ext":e2})
    s2="COMPLIANT" if op(v2,thr) else "BREACH"
    flips.append((r['txn_id'],r['amount'],round(v2,2),s2,s2!=status))
    print(r['txn_id'],r['amount'],round(v2,2),s2,"FLIP" if s2!=status else "-")
cands=[f for f in flips if f[4]]
ev=None
if cands:
    cands.sort(key=lambda f:(0 if f[0] in adj_touched else 1, -abs(f[1])))
    ev=cands[0][0]
print("evidence:",ev,"actual:",round(raw,2))
print("addback_gate: no include-type adjustments -> YES")
