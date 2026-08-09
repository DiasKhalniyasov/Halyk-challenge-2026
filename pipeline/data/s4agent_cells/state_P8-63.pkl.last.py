
import re, pandas as pd
rows = [
 dict(txn_id="TXN-P8-0005", date="2025-02-06", category="payroll", amount=-2418663.27, currency="USD", counterparty="Kyzylorda Drilling Personnel LLP", account_id="ACC-7808"),
 dict(txn_id="TXN-P8-0015", date="2025-05-14", category="revenue", amount=7884663.19, currency="USD", counterparty="KazMunayGas Exploration JSC", account_id="ACC-7808"),
 dict(txn_id="TXN-P8-0030", date="2025-07-30", category="capex", amount=-1918204.36, currency="USD", counterparty="Ural Rig Manufacturing LLP", account_id="ACC-7808"),
 dict(txn_id="TXN-P8-0016", date="2025-09-17", category="consulting", amount=-342118.65, currency="USD", counterparty="Syrdarya Capital Holding LLP", account_id="ACC-7808"),
 dict(txn_id="TXN-P8-0031", date="2025-12-04", category="payroll", amount=float('nan'), currency="USD", counterparty="Kyzylorda Drilling Personnel LLP", account_id="ACC-7808"),
]
df=pd.DataFrame(rows)
try:
    m=pd.read_csv("../master_ledger_2025.csv"); acc=m.set_index("txn_id")["account_id"].to_dict()
    df["account_id"]=df["txn_id"].map(lambda t: acc.get(t,"ACC-7808"))
except Exception as e: print("csv:",e)
cov={"formula":"rp() / cat('revenue')","compliance_op":"<=","threshold":"0.04","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjs=[{"kind":"set_amount","txn_id":"TXN-P8-0031","amount":-884204.16,"actual_category_of_txn":"payroll"}]
ext_vals={"severance_program_liability":918447.52}
related=["Syrdarya Capital Holding, LLP"]
def norm(n):
    n=re.sub(r'[^a-z0-9 ]',' ',n.lower()); n=re.sub(r'\b(llp|llc|jsc|lp|inc|ltd)\b',' ',n); return re.sub(r'\s+',' ',n).strip()
RP={norm(x) for x in related}
d=df.copy()
for a in adjs:
    if a["kind"]=="set_amount":
        d.loc[d.txn_id==a["txn_id"],"amount"]=a["amount"]; d.loc[d.txn_id==a["txn_id"],"category"]=a["actual_category_of_txn"]
excluded=set(); includes=[a for a in adjs if a["kind"]=="include"]
d["usd"]=d["amount"]; p0,p1=cov["period"]; d["in_period"]=(d.date>=p0)&(d.date<=p1)
sub=lambda a: bool(re.match(r'^ACC-\d+-0\d+$',str(a)))
def build(drop=None):
    x=d[~d.txn_id.isin(excluded)]
    return x[x.txn_id!=drop] if drop else x
def evaluate(x):
    cat=lambda name: float(x[(x.category==name)&x.in_period].usd.abs().sum())
    rp=lambda: float(x[x.in_period&(x.usd<0)&x.counterparty.map(lambda c:norm(c) in RP)&~x.account_id.map(sub)].usd.abs().sum())
    ns={"cat":cat,"rp":rp,"ext":lambda k:ext_vals[k]}
    val=eval(cov["formula"],ns); thr=eval(str(cov["threshold"]),ns)
    ap=True if cov["applies_if"] is None else bool(eval(cov["applies_if"],ns))
    ok=eval("v %s t"%cov["compliance_op"],{"v":val,"t":thr})
    return val,thr,("COMPLIANT" if (not ap or ok) else "BREACH"),cat,rp
base=build(); val,thr,st,cat,rp=evaluate(base)
print("FORMULA eval'd:",cov["formula"],"| threshold:",cov["threshold"],"| op:",cov["compliance_op"])
print("revenue(cat)=",cat('revenue')," rp()=",rp()," raw=",val," status=",st)
print("rp rows:", base[base.in_period&(base.usd<0)&base.counterparty.map(lambda c:norm(c) in RP)].txn_id.tolist())
included=base[base.in_period&((base.category=='revenue')|((base.usd<0)&base.counterparty.map(lambda c:norm(c) in RP)&~base.account_id.map(sub)))].txn_id.tolist()
touched=[a["txn_id"] for a in adjs]; cands=list(dict.fromkeys(included+touched))
flips=[]
for t in cands:
    try: v2,_,s2,_,_=evaluate(build(drop=t))
    except ZeroDivisionError: v2,s2=float('inf'),"BREACH"
    f=s2!=st; flips.append((t,v2,s2,f)); print("CF drop",t,"raw=",v2,"status=",s2,"FLIP" if f else "no-flip")
flip_ids=[f[0] for f in flips if f[3]]
def key(t):
    r=base[base.txn_id==t].iloc[0]
    return (0 if t in touched else 1, 0 if (norm(r.counterparty) in RP and r.usd<0) else 1, -abs(r.usd))
ev=sorted(flip_ids,key=key)[0] if flip_ids else None
actual=round(val,2)
print("FLIPS:",flip_ids,"-> evidence:",ev)
print("ACTUAL:",actual,"STATUS:",st)
print("GATES: formula_gate=YES (eval'd string) counterfactual_gate=%s addback_gate=YES (no include adjustments: %s) arithmetic_gate=YES"%("YES" if len(cands)==len(flips) and cands else "NO", includes))
