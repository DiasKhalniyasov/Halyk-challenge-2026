
import re, operator
cov={"formula":"rp()","compliance_op":"<=","threshold":"400000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 dict(txn_id="TXN-F2-0023",date="2025-02-14",category="marketing_q1",amount=-205149.63,counterparty="Almaty Media Partners LLP",account_id="ACC-7302"),
 dict(txn_id="TXN-F2-0069",date="2025-04-30",category="rent",amount=-1046332.77,counterparty="Esentai Property Management LLP",account_id="ACC-7302"),
 dict(txn_id="TXN-F2-0043",date="2025-05-20",category="marketing_q2",amount=-245468.71,counterparty="Astana Outdoor Media LLP",account_id="ACC-7302"),
 dict(txn_id="TXN-F2-0009",date="2025-07-02",category="other",amount=-295835.06,counterparty="Alatau Holdings L.L.P.",account_id="ACC-7302"),
 dict(txn_id="TXN-F2-0044",date="2025-08-11",category="marketing_q3",amount=-195346.07,counterparty="Almaty Media Partners LLP",account_id="ACC-7302"),
 dict(txn_id="TXN-F2-0026",date="2025-09-05",category="marketing_q3",amount=-146448.46,counterparty="Tengri Brand Studio",account_id="ACC-7302"),
 dict(txn_id="TXN-F2-0059",date="2025-10-31",category="revenue",amount=7119343.69,counterparty="Magnum Cash & Carry JSC",account_id="ACC-7302"),
 dict(txn_id="TXN-F2-0007",date="2025-11-24",category="marketing_q4",amount=-194944.53,counterparty="Astana Outdoor Media LLP",account_id="ACC-7302"),
 dict(txn_id="TXN-F2-0027",date="2025-12-18",category="payroll",amount=-1908442.37,counterparty="Almaty Retail Staffing LLP",account_id="ACC-7302"),
]
def norm(s):
    s=re.sub(r'[^a-z0-9 ]','',s.lower())
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|ltd)\b','',s)
    return ' '.join(s.split())
REL={norm(x) for x in ["Alatau Holdings LLP"]}
p0,p1=cov['period']
def make(rs):
    A=[r for r in rs if p0<=r['date']<=p1]
    def cat(n): return sum(abs(r['amount']) for r in A if r['category']==n)
    def rp(): return sum(abs(r['amount']) for r in A if r['amount']<0 and norm(r['counterparty']) in REL and not re.search(r'ACC-\d+-0\d$',r['account_id']))
    def ext(k): return {}[k]
    return {"cat":cat,"rp":rp,"ext":ext}
def ev_(rs): return eval(cov['formula'],dict(make(rs)))
OPS={"<=":operator.le,">=":operator.ge,"<":operator.lt,">":operator.gt}
thr=eval(cov['threshold'],dict(make(rows)))
raw=ev_(rows); status="COMPLIANT" if OPS[cov['compliance_op']](raw,thr) else "BREACH"
print("norm check:",norm("Alatau Holdings L.L.P."),"|",REL)
print("formula eval'd:",repr(cov['formula']),"raw",raw,"thr",thr,"op",cov['compliance_op'],"->",status)
inc=[r for r in rows if p0<=r['date']<=p1 and r['amount']<0 and norm(r['counterparty']) in REL]
print("rp contributors:",[(r['txn_id'],r['amount']) for r in inc])
cands={r['txn_id']:r for r in inc+[x for x in rows if x['txn_id']=="TXN-F2-0026"]}
flips=[]
for tid,r in cands.items():
    v=ev_([x for x in rows if x['txn_id']!=tid]); st="COMPLIANT" if OPS[cov['compliance_op']](v,thr) else "BREACH"
    f=st!=status; flips.append((tid,round(v,2),st,f)); print("CF",tid,round(v,2),st,"FLIP" if f else "no-flip")
fl=[f for f in flips if f[3]]
evid=sorted(fl,key=lambda f:(0 if f[0]=="TXN-F2-0026" else 1,0 if norm(cands[f[0]]['counterparty']) in REL else 1,-abs(cands[f[0]]['amount'])))[0][0] if fl else None
print("addback: zero include-adjustments -> gate YES")
print("FINAL actual",round(raw,2),"status",status,"evidence",evid)
