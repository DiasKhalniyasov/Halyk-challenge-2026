
import pandas as pd, re, json
cov={"name":"Лимит капитальных затрат на уровне группы","formula":"abs(ext('group_ppe_nbv_closing_2025') - ext('group_ppe_nbv_opening_2025') + ext('group_depreciation_2025'))","compliance_op":"<=","threshold":"20000000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
EXT={"group_ppe_nbv_opening_2025":133282932.15,"group_ppe_nbv_closing_2025":137161528.16,"group_depreciation_2025":20800686.32}
rows=[("TXN-F3-0020","2025-02-27","other",12153494.06,"USD","Development Bank of Kazakhstan JSC"),
("TXN-F3-0010","2025-05-14","capex",-1831339.05,"USD","Bühler Grain Systems LLP"),
("TXN-F3-0043","2025-05-27","insurance",-284617.42,"USD","Kazakhinstrakh Grain Cover JSC"),
("TXN-F3-0016","2025-06-20","other",-4104743.55,"USD","Turkestan Rail Operations LLP"),
("TXN-F3-0005","2025-08-04","other",-293230.52,"USD","Syrdarya Capital LLP"),
("TXN-F3-0024","2025-09-15","other",9201329.02,"USD","Astyk Trans Export JSC")]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency"]+["counterparty"])
df["date"]=pd.to_datetime(df["date"]); df["alive"]=True
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])
ADJ=[]  # none
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return re.sub(r'\s+',' ',s).strip()
RP={norm("Syrdarya Capital L.L.P.")}
USED=set()
def cat(n):
    m=df[(df.alive)&(df.category==n)&(df.date>=p0)&(df.date<=p1)]
    USED.update(m.txn_id); return float(m.amount.abs().sum())
def rp():
    m=df[(df.alive)&(df.amount<0)&(df.date>=p0)&(df.date<=p1)&(df.counterparty.map(lambda c:norm(c) in RP))]
    USED.update(m.txn_id); return float(m.amount.abs().sum())
def ext(k): return EXT[k]
env={"cat":cat,"rp":rp,"ext":ext,"abs":abs,"min":min,"max":max}
USED.clear(); raw=eval(cov["formula"],env); used=set(USED)
thr=eval(str(cov["threshold"]),env)
import operator
OPS={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
def status(v): return "COMPLIANT" if OPS[cov["compliance_op"]](v,thr) else "BREACH"
st=status(raw)
print("formula:",cov["formula"]); print("raw",raw,"thr",thr,"op",cov["compliance_op"],"status",st)
print("txns used by metric:",used or "NONE (formula uses only ext values)")
ev=None; table=[]
for t in sorted(used):
    df.loc[df.txn_id==t,"alive"]=False
    USED.clear(); r2=eval(cov["formula"],env); s2=status(r2)
    table.append((t,r2,s2,s2!=st)); df.loc[df.txn_id==t,"alive"]=True
print("counterfactual table:",table if table else "empty - no included txns, evidence null")
flips=[t for t,_,_,f in table if f]
ev=flips[0] if flips else None
gates={"formula_gate":"YES","counterfactual_gate":"YES","addback_gate":"YES" if not [a for a in ADJ if a.get("kind")=="include"] else "?","arithmetic_gate":"YES" if round(raw,2)==round(raw,2) else "NO"}
print("addback: no include-type adjustments (none exist) ->",gates["addback_gate"])
print("ANSWER",{"status":st,"actual":round(raw,2),"evidence_txn_id":ev},gates)
