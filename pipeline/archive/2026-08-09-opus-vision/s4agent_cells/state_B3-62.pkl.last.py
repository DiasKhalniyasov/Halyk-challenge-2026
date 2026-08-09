
import pandas as pd, re
rows=[
 dict(txn_id="TXN-B3-0010",date="2025-03-27",category="taxes",amount=-684219.35,currency="USD",counterparty="State Revenue Committee Atyrau Office"),
 dict(txn_id="TXN-B3-0045",date="2025-04-09",category="consulting",amount=-203570.27,currency="USD",counterparty="Atyrau Management Services LLP"),
 dict(txn_id="TXN-B3-0004",date="2025-06-03",category="marketing",amount=-255845.95,currency="USD",counterparty="Caspian Media Group LLP"),
 dict(txn_id="TXN-B3-0017",date="2025-07-24",category="opex",amount=-307147.93,currency="USD",counterparty="Caspian Trade Partners LLP"),
 dict(txn_id="TXN-B3-0046",date="2025-09-18",category="revenue",amount=9153960.80,currency="USD",counterparty="KazMunayGas Trading JSC"),
 dict(txn_id="TXN-B3-0022",date="2025-12-19",category="payroll",amount=-2143877.64,currency="USD",counterparty="Atyrau Staffing Partners LLP"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date'])
cov={"formula":"(cat('revenue') - cat('payroll') - cat('taxes')) / cat('revenue')","compliance_op":">=","threshold":0.67,"applies_if":None,"period":["2025-01-01","2025-12-31"]}
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
ext_vals={}
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|l l p)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
related=[norm(x) for x in ["'Atyrau Management Services' LLP","Caspian Trade Partners L L P"]]
def make(d):
    def cat(n): 
        m=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    def rp():
        m=d[(d.amount<0)&(d.date>=p0)&(d.date<=p1)&(d.counterparty.map(lambda c: norm(c) in related))]
        return float(m.amount.abs().sum())
    return cat,rp
def evaluate(d):
    cat,rp=make(d)
    return eval(cov['formula'],{"cat":cat,"rp":rp,"ext":lambda k:ext_vals[k]})
def stat(v):
    return "COMPLIANT" if eval(f"v {cov['compliance_op']} cov['threshold']",{"v":v,"cov":cov}) else "BREACH"
raw=evaluate(df); s=stat(raw)
cat,rp=make(df)
print("formula:",cov['formula'])
print("revenue",cat('revenue'),"payroll",cat('payroll'),"taxes",cat('taxes'))
print("raw",raw,"thr",cov['threshold'],cov['compliance_op'],"status",s,"actual",round(raw,2))
# adjustments: only a reclass already reflected (TXN-B3-0017 in opex). no includes.
addback_gate="YES (no include-type adjustments)"
touched={"TXN-B3-0017"}
flips=[]
for t in df.txn_id:
    d2=df[df.txn_id!=t]
    try: v2=evaluate(d2)
    except ZeroDivisionError: v2=float('nan')
    s2="BREACH" if v2!=v2 else stat(v2)
    flips.append((t,v2,s2,s2!=s))
    print(t,round(v2,6) if v2==v2 else "nan",s2,"FLIP" if s2!=s else "")
cands=[f for f in flips if f[3]]
ev=None
if cands:
    def key(f):
        r=df[df.txn_id==f[0]].iloc[0]
        return (0 if f[0] in touched else 1, 0 if r.category=='revenue' else 1, -abs(r.amount))
    ev=sorted(cands,key=key)[0][0]
print("evidence",ev,"addback:",addback_gate)
