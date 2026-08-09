
import re, json
rows = [
 dict(txn_id="TXN-P10-0011",date="2025-02-17",category="insurance",amount=-248663.19,currency="USD",counterparty="Eurasia Insurance Company JSC",account_id="ACC-7810-01"),
 dict(txn_id="TXN-P10-0021",date="2025-03-12",category="rent",amount=-1204663.28,currency="USD",counterparty="Saryarka Terminal Properties LLP",account_id="ACC-7810-01"),
 dict(txn_id="TXN-P10-0020",date="2025-04-09",category="payroll",amount=-1204118.53,currency="USD",counterparty="Karaganda Terminal Personnel LLP",account_id="ACC-7810-01"),
 dict(txn_id="TXN-P10-0055",date="2025-05-08",category="revenue",amount=7204882.16,currency="USD",counterparty="Karaganda Distribution Group JSC",account_id="ACC-7810-01"),
 dict(txn_id="TXN-P10-0017",date="2025-06-04",category="insurance",amount=-142118.64,currency="USD",counterparty="Tengiz Risk Engineering Bureau",account_id="ACC-7810-01"),
 dict(txn_id="TXN-P10-0064",date="2025-08-21",category="utilities",amount=-418204.37,currency="USD",counterparty="Karaganda Energy Supply JSC",account_id="ACC-7810-01"),
 dict(txn_id="TXN-P10-0063",date="2025-09-15",category="taxes",amount=-882447.19,currency="USD",counterparty="State Revenue Committee",account_id="ACC-7810-01"),
 dict(txn_id="TXN-P10-0012",date="2025-10-27",category="opex",amount=-118447.52,currency="USD",counterparty="Altyn Fire Protection LLP",account_id="ACC-7810-01"),
 dict(txn_id="TXN-P10-0002",date="2025-12-02",category="other",amount=-318663.44,currency="USD",counterparty="Saryarka Capital Partners LLP",account_id="ACC-7810-01"),
]
cov = {"formula":"rp() / cat('revenue')","compliance_op":"<=","threshold":"0.05","applies_if":None,"period":["2025-01-01","2025-12-31"]}
related = ["Saryarka Capital Partners LLP"]
# adjustment: reclass opex->insurance for Tengiz 142118.64 (already insurance in row set)
for r in rows:
    if r["counterparty"]=="Tengiz Risk Engineering Bureau" and abs(abs(r["amount"])-142118.64)<1:
        r["category"]="insurance"; r["adj"]=True
    else: r["adj"]=r.get("adj",False)

def norm(n):
    n=n.lower()
    n=re.sub(r'[^a-z0-9 ]',' ',n)
    toks=[t for t in n.split() if t not in ('llp','llc','jsc','lp','inc')]
    return ' '.join(toks)
RP={norm(x) for x in related}
P0,P1=cov["period"]
def inper(r): return P0<=r["date"]<=P1
def mk(rs):
    def cat(name): return sum(abs(r["amount"]) for r in rs if r["category"]==name and inper(r))
    def rp(): return sum(abs(r["amount"]) for r in rs if inper(r) and r["amount"]<0 and norm(r["counterparty"]) in RP and not re.search(r'-0N$',r["account_id"]))
    def ext(k): return {}[k]
    return cat,rp,ext
cat,rp,ext=mk(rows)
raw=eval(cov["formula"],{"cat":cat,"rp":rp,"ext":ext})
thr=eval(cov["threshold"],{"cat":cat,"rp":rp,"ext":ext})
import operator
OPS={"<=":operator.le,"<":operator.lt,">=":operator.ge,">":operator.gt}
def stat(v): return "COMPLIANT" if OPS[cov["compliance_op"]](v,thr) else "BREACH"
status=stat(raw)
print("formula:",cov["formula"],"rp=",rp(),"revenue=",cat('revenue'),"raw=",raw,"thr=",thr,cov["compliance_op"],status)

included=[r for r in rows if inper(r) and (r["category"]=="revenue" or (r["amount"]<0 and norm(r["counterparty"]) in RP) or r["adj"])]
flips=[]
for r in included:
    rs=[x for x in rows if x is not r]
    c2,r2,e2=mk(rs)
    try: v2=eval(cov["formula"],{"cat":c2,"rp":r2,"ext":e2})
    except ZeroDivisionError: v2=float('inf')
    s2=stat(v2) if v2!=float('inf') else "BREACH"
    flips.append((r["txn_id"],r["category"],r["amount"],round(v2,6) if v2!=float('inf') else 'inf',s2,s2!=status))
for f in flips: print(f)
cands=[f for f in flips if f[5]]
def key(f):
    r=[x for x in rows if x["txn_id"]==f[0]][0]
    return (0 if r["adj"] else 1, 0 if (r["amount"]<0 and norm(r["counterparty"]) in RP) else 1, -abs(r["amount"]))
ev=sorted(cands,key=key)[0][0] if cands else None
print("addback: no include-type adjustments -> gate YES (vacuous)")
print("ANSWER",{"status":status,"actual":round(raw,2),"evidence_txn_id":ev})
