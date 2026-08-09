
import pandas as pd, re, operator, json
exec(open('/dev/null').read()) if False else None
cov={"formula":"cat('capex') / cat('revenue')","compliance_op":"<=","threshold":"0.80","period":["2025-01-01","2025-12-31"]}
ext={"oneoff_addback_txn_kc_opx_12":24324463.35}
adjs=[{"kind":"reclass","txn_id":"TXN-KC-MKT-05","to_cat":"capex","actual_category_of_txn":"capex"}]
related=["Taraz Digital Ventures LLP"]
d=sub.copy()
d["category"]=[cats[t]["category"] for t in d.txn_id]
d["genuine"]=[cats[t]["genuine"] for t in d.txn_id]
for a in adjs:
    d.loc[d.txn_id==a["txn_id"],"category"]=a["actual_category_of_txn"]
d["date"]=pd.to_datetime(d.date)
p0,p1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
def norm(s):
    s=re.sub(r"[^a-z0-9 ]","",s.lower()); s=re.sub(r"\b(llp|llc|jsc|lp|inc)\b","",s); return " ".join(s.split())
RP={norm(x) for x in related}
def make(dd):
    def cat(n):
        m=dd[(dd.category==n)&dd.genuine&(dd.date>=p0)&(dd.date<=p1)]
        return m.amount.abs().sum()
    def rp():
        return dd[dd.genuine&(dd.amount<0)&dd.counterparty.map(lambda c: norm(c) in RP)].amount.abs().sum()
    return cat,rp
cat,rp=make(d)
env={"cat":cat,"rp":rp,"ext":lambda k:ext[k]}
print("capex",cat('capex'),"revenue",cat('revenue'),"rp",rp())
raw=eval(cov["formula"],env); thr=eval(cov["threshold"],env)
OPS={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
st=lambda v: "COMPLIANT" if OPS[cov["compliance_op"]](v,thr) else "BREACH"
status=st(raw); print("EVAL formula string:",cov["formula"],"| raw",raw,"thr",thr,"op",cov["compliance_op"],"status",status)
touched={a["txn_id"] for a in adjs}
incl=set(d[d.genuine&(d.date>=p0)&(d.date<=p1)&d.category.isin(["capex","revenue"])].txn_id)|touched
flips=[]
for t in sorted(incl):
    c2,r2=make(d[d.txn_id!=t])
    v2=eval(cov["formula"],{"cat":c2,"rp":r2,"ext":env["ext"]}); s2=st(v2)
    flips.append((t,round(v2,6),s2,s2!=status)); print(" CF",t,round(v2,6),s2,"FLIP" if s2!=status else "-")
idx=d.set_index('txn_id')
cands=[f[0] for f in flips if f[3]]
ev=sorted(cands,key=lambda t:(0 if t in touched else 1,0 if idx.category[t]=='capex' else 1,-abs(idx.amount[t])))[0] if cands else None
print("addback: zero include-type adjustments -> gate YES")
print("ANSWER actual",round(raw,2),"status",status,"evidence",ev)
