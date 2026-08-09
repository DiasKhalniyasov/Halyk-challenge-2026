
import json, pandas as pd, re
cov = {"name":"...","formula":"cat('asset_transfers_unrestricted')","compliance_op":"<=","threshold":"250000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 ("TXN-G2-0007","2025-03-12","financing_inflows",5264338.19,"USD","Development Bank of Kazakhstan JSC"),
 ("TXN-G2-0017","2025-04-17","asset_transfers_unrestricted",-1180442.55,"USD","Semey Logistics Assets LLP"),
 ("TXN-G2-0003","2025-06-11","other",-268204.55,"USD","Alatau Advisory Partners LLP"),
 ("TXN-G2-0030","2025-06-26","opex",-3482116.73,"USD","Semey Plant Services LLP"),
 ("TXN-G2-0024","2025-07-29","asset_transfers_unrestricted",-2409317.86,"USD","Irtysh Brand Holdings LLP"),
 ("TXN-G2-0046","2025-09-05","revenue",7612884.41,"USD","East Kazakhstan Trading JSC"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"]); df["genuine"]=True
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
adjustments=[]  # none
RESTRICTED={"semey logistics assets"}  # dossier note: restricted subsidiary, transfers NOT counted
def norm(s):
    s=re.sub(r'[^a-z0-9 ]','',str(s).lower())
    return re.sub(r'\b(llp|llc|jsc|lp|inc|ltd)\b','',s).strip()
KILLED=set()
def base():
    d=df[(~df.txn_id.isin(KILLED))&df.genuine&(df.date>=p0)&(df.date<=p1)]
    return d
def cat(name):
    d=base(); d=d[d.category==name]
    if name=="asset_transfers_unrestricted":
        d=d[~d.counterparty.map(lambda c: norm(c) in RESTRICTED)]
    return float(d.amount.abs().sum())
REL={norm(x) for x in ["Alatau Advisory Partners, LLP"]}
def rp():
    d=base(); d=d[(d.amount<0)&d.counterparty.map(lambda c:norm(c) in REL)]
    return float(d.amount.abs().sum())
def ext(k): return {}[k]
env={"cat":cat,"rp":rp,"ext":ext}
raw=eval(cov["formula"],env)
thr=eval(str(cov["threshold"]),env)
import operator
OP={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}[cov["compliance_op"]]
def status(v): return "COMPLIANT" if OP(v,thr) else "BREACH"
st=status(raw)
print("formula:",cov["formula"],"raw:",raw,"thr:",thr,"op:",cov["compliance_op"],"status:",st)
print("note: Semey Logistics Assets LLP excluded per dossier note (restricted subsidiary)")
# counterfactual over included txns
incl=[t for t in df.txn_id if t not in KILLED]
included=[]
d=base()
for t in d.txn_id:
    KILLED.add(t); v2=eval(cov["formula"],env); KILLED.discard(t)
    contributes = v2!=raw
    if contributes: included.append((t,v2,status(v2)))
flips=[]
print("counterfactual table:")
for t,v2,s2 in included:
    print(" ",t,"raw_wo=",round(v2,2),"status=",s2,"FLIP" if s2!=st else "")
    if s2!=st: flips.append(t)
ev=None
if flips:
    ev=sorted(flips,key=lambda t:-abs(df.set_index('txn_id').amount[t]))[0]
print("addback_gate: no include adjustments existed -> YES")
print("ANSWER actual:",round(raw,2),"evidence:",ev)
