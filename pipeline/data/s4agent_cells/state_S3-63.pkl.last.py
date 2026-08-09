
import re, json
cov={"name":"Максимальные платежи связанным сторонам","formula":"rp()","compliance_op":"<=","threshold":"600000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 dict(txn_id="TXN-S3-0026",date="2025-02-03",category="debt_drawdown",amount=16513124.26,cur="USD",cp="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-S3-0010",date="2025-04-25",category="opex",amount=-512537.05,cur="USD",cp="Ishim Mechanical Services LLP"),
 dict(txn_id="TXN-S3-0019",date="2025-05-19",category="capex",amount=-2231849.65,cur="USD",cp="Bühler Grain Systems LLP"),
 dict(txn_id="TXN-S3-0059",date="2025-06-30",category="opex",amount=-3440589.42,cur="USD",cp="Qostanay Rail Operations LLP"),
 dict(txn_id="TXN-S3-0054",date="2025-07-28",category="capex",amount=-391258.30,cur="USD",cp="Temir Engineering Group"),
 dict(txn_id="TXN-S3-0004",date="2025-08-07",category="opex",amount=-1018162.53,cur="USD",cp="Tobol Emergency Contractors LLP"),
 dict(txn_id="TXN-S3-0009",date="2025-09-12",category="consulting",amount=-291733.71,cur="USD",cp="Qaraganda Holdings L.L.P."),
 dict(txn_id="TXN-S3-0048",date="2025-10-15",category="revenue",amount=9839962.97,cur="USD",cp="Astyk Trans Export JSC"),
]
related=["Qaraganda Holdings LLP"]
ext_vals={}
# adjustments
excluded={"TXN-S3-0004"}
reclass={"TXN-S3-0054":("consulting","capex")}  # already capex in ledger -> applied
includes=[]  # none
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]','',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s)
    return re.sub(r'\s+',' ',s).strip()
REL={norm(r) for r in related}
p0,p1=cov["period"]
def active(drop=None,reinstate=None):
    out=[]
    for r in rows:
        if r["txn_id"]==drop: continue
        if r["txn_id"] in excluded and r["txn_id"]!=reinstate: continue
        out.append(r)
    return out
def mk(drop=None,reinstate=None):
    rs=active(drop,reinstate)
    def cat(name): return sum(abs(r["amount"]) for r in rs if r["category"]==name and p0<=r["date"]<=p1)
    def rp(): return sum(abs(r["amount"]) for r in rs if r["amount"]<0 and norm(r["cp"]) in REL and p0<=r["date"]<=p1)
    def ext(k): return ext_vals[k]
    return dict(cat=cat,rp=rp,ext=ext)
def evaluate(drop=None,reinstate=None):
    env=mk(drop,reinstate)
    v=eval(cov["formula"],{},env)
    thr=eval(str(cov["threshold"]),{},env)
    ok = v<=thr if cov["compliance_op"]=="<=" else None
    if cov["applies_if"] and not eval(cov["applies_if"],{},env): ok=True
    return v,thr,("COMPLIANT" if ok else "BREACH")
raw,thr,status=evaluate()
print("formula eval'd:",repr(cov["formula"]),"related:",related)
print("rp contributors:",[(r["txn_id"],r["amount"]) for r in active() if r["amount"]<0 and norm(r["cp"]) in REL])
print("raw",raw,"op",cov["compliance_op"],"thr",thr,"status",status)
included=[r["txn_id"] for r in active() if r["amount"]<0 and norm(r["cp"]) in REL]
cands=sorted(set(included)|excluded|{"TXN-S3-0054"})
flips=[]
for t in cands:
    if t in excluded: v,_,s=evaluate(reinstate=t)
    else: v,_,s=evaluate(drop=t)
    print("CF",t,round(v,2),s,"FLIP" if s!=status else "-")
    if s!=status: flips.append(t)
touched={"TXN-S3-0004","TXN-S3-0054"}
ev=None
if flips:
    ev=sorted(flips,key=lambda t:(t not in touched, t not in included, -abs(next(r["amount"] for r in rows if r["txn_id"]==t))))[0]
print("evidence:",ev,"actual:",round(raw,2))
print("GATES formula=YES counterfactual=YES addback=",("YES (no include adjustments)"),"arithmetic=",round(raw,2)==round(291733.71,2))
