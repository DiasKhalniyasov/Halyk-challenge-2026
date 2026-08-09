
import re, json
rows = [
 dict(txn_id="TXN-B1-0020", date="2025-05-12", category="consulting", amount=-592296.10, currency="USD", cp="Irtysh Advisory Bureau"),
 dict(txn_id="TXN-B1-0023", date="2025-06-30", category="opex", amount=-6166592.66, currency="USD", cp="Pavlodar Plant Services LLP"),
 dict(txn_id="TXN-B1-0033", date="2025-07-15", category="interest_expense", amount=-1540833.29, currency="USD", cp="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-B1-0030", date="2025-08-20", category="consulting", amount=-307018.08, currency="USD", cp="Ertis Capital LLP"),
 dict(txn_id="TXN-B1-0026", date="2025-09-30", category="revenue", amount=9741934.78, currency="USD", cp="KEGOC National Grid JSC"),
 dict(txn_id="TXN-B1-0014", date="2025-11-04", category="utilities", amount=-937215.88, currency="USD", cp="Pavlodar Regional Grid LLP"),
 dict(txn_id="TXN-B1-0004", date="2025-12-22", category="payroll", amount=-1284663.42, currency="USD", cp="Pavlodar Personnel Bureau LLP"),
]
cov = {"formula":"max(cat('payroll'), cat('utilities'))","compliance_op":"<=","threshold":"1500000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjustments = [dict(kind="reclass", cp="Irtysh Advisory Bureau", amount=-592296.10, from_cat="consulting", to_cat="interest_expense", basis="final")]
ext = {}
def norm(s):
    s=s.lower(); s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=' '.join(w for w in s.split() if w not in {'llp','llc','jsc','lp','inc'})
    return s
related={norm("Ertis Capital, LLP")}

def apply_adj(rs):
    out=[dict(r) for r in rs]
    for a in adjustments:
        if a['kind']=='reclass':
            for r in out:
                if norm(r['cp'])==norm(a['cp']) and abs(r['amount']-a['amount'])<1:
                    r['category']=a['to_cat']
    return out
addback_gate = True  # no include adjustments
p0,p1=cov['period']
def build(rs):
    rs=apply_adj(rs)
    def cat(n): return sum(abs(r['amount']) for r in rs if r['category']==n and p0<=r['date']<=p1)
    def rp(): return sum(abs(r['amount']) for r in rs if r['amount']<0 and norm(r['cp']) in related)
    return cat, rp, rs
cat,rp,adjrows = build(rows)
env={'cat':cat,'rp':rp,'ext':lambda k:ext[k],'max':max,'min':min,'abs':abs}
raw=eval(cov['formula'],env)
thr=eval(str(cov['threshold']),env)
import operator
ops={'<=':operator.le,'>=':operator.ge,'<':operator.lt,'>':operator.gt,'==':operator.eq}
def status_of(v): return "COMPLIANT" if ops[cov['compliance_op']](v,thr) else "BREACH"
st=status_of(raw)
print("formula:",cov['formula'],"payroll=",cat('payroll'),"utilities=",cat('utilities'))
print("raw",raw,"thr",thr,"op",cov['compliance_op'],"status",st)

# counterfactual over included txns (contribute to metric) + adjustment-touched
included=[r for r in adjrows if r['category'] in ('payroll','utilities') and p0<=r['date']<=p1]
touched=[r for r in adjrows if norm(r['cp'])==norm(adjustments[0]['cp'])]
cand={r['txn_id']:r for r in included+touched}
flips=[]
for tid,r in cand.items():
    sub=[x for x in rows if x['txn_id']!=tid]
    c2,r2,_=build(sub)
    e2={'cat':c2,'rp':r2,'ext':lambda k:ext[k],'max':max,'min':min,'abs':abs}
    v2=eval(cov['formula'],e2); s2=status_of(v2)
    flips.append((tid,r['category'],r['amount'],round(v2,2),s2,s2!=st))
    print("CF",tid,r['category'],r['amount'],round(v2,2),s2,"FLIP" if s2!=st else "-")
fl=[f for f in flips if f[5]]
ev=None
if fl:
    adjids={t['txn_id'] for t in touched}
    fl.sort(key=lambda f:(0 if f[0] in adjids else 1, -abs(f[2])))
    ev=fl[0][0]
print("evidence",ev,"actual",round(raw,2),"addback: no include adjustments ->",addback_gate)
