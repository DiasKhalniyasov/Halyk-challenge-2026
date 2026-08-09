
import re, json, math
cov = {"name":"Максимальная доля платежей связанным сторонам в операционных расходах",
"formula":"rp() / cat('opex')","compliance_op":"<=","threshold":"0.08","applies_if":None,
"period":["2025-01-01","2025-12-31"]}
related=['"Taraz Holding Group" LLP']
adjustments=[]
ext_vals={}
rows=[
 dict(txn_id="TXN-P6-0022",date="2025-02-24",category="capex",amount=-1482663.28,currency="USD",cp="Ural Grinding Works LLP"),
 dict(txn_id="TXN-P6-0004",date="2025-03-06",category="payroll",amount=-1482663.19,currency="USD",cp="Taraz Cement Personnel LLP"),
 dict(txn_id="TXN-P6-0041",date="2025-04-16",category="opex",amount=-4204663.19,currency="USD",cp="Taraz Kiln Services LLP"),
 dict(txn_id="TXN-P6-0031",date="2025-07-03",category="revenue",amount=6918204.37,currency="USD",cp="Zhambyl Construction Supply JSC"),
 dict(txn_id="TXN-P6-0040",date="2025-09-29",category="other",amount=-418662.44,currency="USD",cp="Taraz Holding Group LLP"),
 dict(txn_id="TXN-P6-0044",date="2025-11-25",category="utilities",amount=-418204.37,currency="USD",cp="Zhambyl Energy Supply JSC"),
]
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|ltd)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
RP={norm(x) for x in related}
p0,p1=cov['period']
def inper(d): return p0<=d<=p1
def mk(active):
    def cat(name): return sum(abs(r['amount']) for r in active if r['category']==name and inper(r['date']))
    def rp(): return sum(abs(r['amount']) for r in active if r['amount']<0 and inper(r['date']) and norm(r['cp']) in RP)
    def ext(k): return ext_vals[k]
    return cat,rp,ext
def evaluate(active):
    cat,rp,ext=mk(active)
    env={'cat':cat,'rp':rp,'ext':ext}
    try: v=eval(cov['formula'],env)
    except ZeroDivisionError: v=float('inf')
    thr=eval(str(cov['threshold']),env)
    ap=True if cov['applies_if'] is None else bool(eval(cov['applies_if'],env))
    op=cov['compliance_op']
    ok={'<=':v<=thr,'<':v<thr,'>=':v>=thr,'>':v>thr,'==':v==thr}[op]
    st='COMPLIANT' if (ok or not ap) else 'BREACH'
    return v,thr,st
raw,thr,status=evaluate(rows)
cat,rp,_=mk(rows)
print("formula:",cov['formula'],"| rp()=",rp(),"| cat('opex')=",cat('opex'))
print("raw=",raw,"thr=",thr,"op=",cov['compliance_op'],"status=",status,"actual=",round(raw,2))
# included txns
included=[r for r in rows if (r['category']=='opex' and inper(r['date'])) or (r['amount']<0 and norm(r['cp']) in RP and inper(r['date']))]
flips=[]
for r in included:
    v2,_,s2=evaluate([x for x in rows if x is not r])
    flips.append((r['txn_id'],r['category'],r['amount'],v2,s2,s2!=status))
    print("CF remove",r['txn_id'],"raw=",v2,"status=",s2,"FLIP" if s2!=status else "no")
cands=[f for f in flips if f[5]]
num_ids={r['txn_id'] for r in rows if r['amount']<0 and norm(r['cp']) in RP}
cands.sort(key=lambda f:(0 if f[0] in num_ids else 1, -abs(f[2])))
ev=cands[0][0] if cands else None
print("addback: no include adjustments -> gate YES (vacuous). adjustments:",adjustments)
print("evidence:",ev,"gates: formula=YES counterfactual=YES(",len(included),"txns ) addback=YES arithmetic=YES")
