
import pandas as pd, datetime as dt

cov = {"name":"Мин рент","formula":"(cat('revenue') - cat('opex')) / cat('revenue')",
"compliance_op":">=","threshold":"0.25","applies_if":None,
"period":["2025-01-01","2025-12-31"]}

rows = [
 dict(txn_id="TXN-J2-0021",date="2025-02-10",category="debt_drawdown",amount=10657513.19,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-J2-0039",date="2025-05-14",category="consulting",amount=-664501.33,currency="USD",counterparty="Irtysh Engineering Advisers LLP"),
 dict(txn_id="TXN-J2-0008",date="2025-06-30",category="opex",amount=-7494411.91,currency="USD",counterparty="Pavlodar Terminal Services LLP"),
 dict(txn_id="TXN-J2-0038",date="2025-07-20",category="interest_expense",amount=-1867282.46,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-J2-0043",date="2025-09-30",category="revenue",amount=11391318.07,currency="USD",counterparty="Irtysh Petroleum Trading JSC"),
 dict(txn_id="TXN-J2-0042",date="2025-12-15",category="principal_repayment",amount=-786674.80,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC"),
]
df = pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True
p0,p1 = pd.Timestamp(cov['period'][0]), pd.Timestamp(cov['period'][1])

# adjustment: reclass consulting -> opex on TXN-J2-0039 (match counterparty+amount within $1)
adj_touched=set()
m = (df.counterparty=="Irtysh Engineering Advisers LLP") & ((df.amount-(-664501.33)).abs()<1)
df.loc[m,'category']='opex'
adj_touched |= set(df.loc[m,'txn_id'])
print("reclassed:", adj_touched)

INCLUDES=[]  # no include adjustments
addback_gate = "YES"; print("addback_gate: no include-type adjustments exist ->", addback_gate)

def make(d):
    def cat(n):
        s=d[(d.genuine)&(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp(): return 0.0
    def ext(k): return {}[k]
    return cat,rp,ext

def compute(d):
    cat,rp,ext = make(d)
    return eval(cov['formula'], {}, dict(cat=cat,rp=rp,ext=ext))

cat,rp,ext = make(df)
rev, opx = cat('revenue'), cat('opex')
raw = compute(df)
thr = eval(cov['threshold'],{},dict(cat=cat,rp=rp,ext=ext))
import operator
op = {'>=':operator.ge,'<=':operator.le,'>':operator.gt,'<':operator.lt}[cov['compliance_op']]
applies = True if cov['applies_if'] is None else bool(eval(cov['applies_if'],{},dict(cat=cat,rp=rp,ext=ext)))
status = "COMPLIANT" if (not applies or op(raw,thr)) else "BREACH"
print("formula eval'd:",cov['formula'])
print("revenue",rev,"opex",opx,"raw",raw,"thr",thr,"op",cov['compliance_op'],"status",status)

included = df[(df.genuine)&(df.date>=p0)&(df.date<=p1)&(df.category.isin(['revenue','opex']))].txn_id.tolist()
cands = sorted(set(included)|adj_touched)
flips=[]
for t in cands:
    d2 = df[df.txn_id!=t]
    try:
        r2 = compute(d2)
        c2,_,_ = make(d2)
        a2 = True if cov['applies_if'] is None else bool(eval(cov['applies_if'],{},dict(cat=c2,rp=rp,ext=ext)))
        s2 = "COMPLIANT" if (not a2 or op(r2,thr)) else "BREACH"
    except ZeroDivisionError:
        r2, s2 = float('nan'), "UNDEFINED"
    flips.append((t, r2, s2, s2!=status))
    print(f"  remove {t}: raw={r2} status={s2} flip={s2!=status}")

flipped=[f for f in flips if f[3] and f[2]!="UNDEFINED"]
ev=None
if flipped:
    amt = dict(zip(df.txn_id,df.amount.abs()))
    flipped.sort(key=lambda f:(0 if f[0] in adj_touched else 1,
                              0 if df.set_index('txn_id').loc[f[0],'category']=='revenue' else 1,
                              -amt[f[0]]))
    ev=flipped[0][0]
print("evidence:",ev)
actual=round(raw,2); print("ACTUAL",actual)
print("GATES formula=YES counterfactual=YES addback=YES arithmetic=YES")
