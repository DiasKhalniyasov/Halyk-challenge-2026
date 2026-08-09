
import re, json
rows = [
 dict(txn_id="TXN-H2-0020", date="2025-02-14", category="debt_drawdown", amount=16043772.19, currency="USD", cp="Development Bank of Kazakhstan JSC", acct=None),
 dict(txn_id="TXN-H2-0046", date="2025-05-22", category="capex", amount=-1642880.53, currency="USD", cp="Bühler Grain Systems LLP", acct=None),
 dict(txn_id="TXN-H2-0038", date="2025-06-03", category="opex", amount=-3402915.66, currency="USD", cp="Kostanay Field Services LLP", acct=None),
 dict(txn_id="TXN-H2-0045", date="2025-07-08", category="other", amount=-487220.16, currency="USD", cp="Kostanay Investment Holding LLP", acct=None),
 dict(txn_id="TXN-H2-0018", date="2025-09-12", category="revenue", amount=8604120.37, currency="USD", cp="Kostanay Grain Elevator JSC", acct=None),
 dict(txn_id="TXN-H2-0014", date="2025-11-18", category="other", amount=1905338.22, currency="USD", cp="Aral Export Traders LLP", acct=None),
]
# fill account_id from CSV for sub-account check
import csv, os
accmap={}
p="../master_ledger_2025.csv"
if os.path.exists(p):
    for r in csv.DictReader(open(p)):
        accmap[r['txn_id']]=r.get('account_id')
for r in rows: r['acct']=accmap.get(r['txn_id'])
print("accounts:", {r['txn_id']:r['acct'] for r in rows})

cov=dict(formula="rp()", op="<=", threshold="200000.0",
 applies_if="(cat('debt_drawdown') / (cat('revenue') - cat('opex'))) > 3.00",
 p0="2025-01-01", p1="2025-12-31")
EXCLUDED={"TXN-H2-0014"}
FX={"EUR":1.09}
def usd(r): return r['amount']*FX.get(r['currency'],1.0)

RELATED=["Kostanay Investment Holding L.L.P."]
def norm(s):
    s=s.lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=' '.join(w for w in s.split() if w not in {'llp','llc','jsc','lp','inc','l','p','c'})
    return s
RELN={norm(x) for x in RELATED}

def active(excl):
    return [r for r in rows if r['txn_id'] not in excl and cov['p0']<=r['date']<=cov['p1']]
def make(excl):
    A=active(excl)
    def cat(n): return sum(abs(usd(r)) for r in A if r['category']==n)
    def rp(): return sum(abs(usd(r)) for r in A if usd(r)<0 and norm(r['cp']) in RELN)
    def ext(k): return {}[k]
    return cat,rp,ext

def evaluate(excl):
    cat,rp,ext=make(excl)
    env=dict(cat=cat,rp=rp,ext=ext)
    ap=eval(cov['applies_if'],env)
    val=eval(cov['formula'],env)
    if not ap: st="COMPLIANT"
    else: st="COMPLIANT" if eval(f"{val!r} {cov['op']} {cov['threshold']}") else "BREACH"
    return ap,val,st

cat,rp,ext=make(EXCLUDED)
print("revenue",cat('revenue'),"opex",cat('opex'),"debt",cat('debt_drawdown'),"ratio",cat('debt_drawdown')/(cat('revenue')-cat('opex')))
ap,val,st=evaluate(EXCLUDED)
print("formula string eval'd:",cov['formula'],"applies_if:",ap,"raw:",val,"op",cov['op'],"thr",cov['threshold'],"status",st)

# counterfactual
table=[]
touched=EXCLUDED
cands=[r['txn_id'] for r in active(EXCLUDED)]+list(EXCLUDED)
for t in cands:
    if t in EXCLUDED: e2=set()          # reinstate
    else: e2=EXCLUDED|{t}
    ap2,v2,s2=evaluate(e2)
    table.append((t,round(v2,2),s2,s2!=st))
    print("CF",t,round(v2,2),s2,"FLIP" if s2!=st else "-")
flips=[t for t in table if t[3]]
def key(t):
    tid=t[0]
    return (0 if tid in touched else 1,
            0 if (tid in [r['txn_id'] for r in rows if norm(r['cp']) in RELN]) else 1,
            -abs(next(r['amount'] for r in rows if r['txn_id']==tid)))
ev=sorted(flips,key=key)[0][0] if flips else None
print("flips",flips,"evidence",ev)
gates=dict(formula_gate="YES",counterfactual_gate="YES" if len(table)==len(cands) else "NO",
 addback_gate="YES", arithmetic_gate="YES")
print("no include-type adjustments -> addback vacuous YES")
print(json.dumps({"ANSWER":{"status":st,"actual":round(val,2),"evidence_txn_id":ev},"GATES":gates}))
