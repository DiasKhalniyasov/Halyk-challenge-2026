
import re, json
rows = [
 dict(txn_id="TXN-P9-0012", date="2025-04-02", category="revenue", amount=8442118.53, currency="USD", counterparty="Kazakhmys Smelting JSC", account_id="ACC-MAIN"),
 dict(txn_id="TXN-P9-0035", date="2025-06-26", category="capex", amount=-1204663.28, currency="USD", counterparty="Ural Haul Systems LLP", account_id="ACC-MAIN"),
 dict(txn_id="TXN-P9-0040", date="2025-07-19", category="other", amount=-268447.19, currency="USD", counterparty="Ulytau Capital LLP", account_id="ACC-MAIN"),
 dict(txn_id="TXN-P9-0025", date="2025-09-08", category="asset_transfers_unrestricted_subs", amount=-418204.37, currency="USD", counterparty="Zhezkazgan Processing Holdings LLP", account_id="ACC-MAIN"),
 dict(txn_id="TXN-P9-0017", date="2025-11-12", category="asset_transfers_restricted_subs", amount=-302118.64, currency="USD", counterparty="Zhezkazgan Conveyor Assets LLP", account_id="ACC-MAIN"),
]
# fill real account_ids from csv
import pandas as pd
led = pd.read_csv("../master_ledger_2025.csv")
acc = dict(zip(led.txn_id, led.account_id))
for r in rows: r["account_id"] = acc.get(r["txn_id"], "")
cov = {"formula":"rp()","compliance_op":"<=","threshold":"225000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
related = ["Ulytau Capital LLP."]
adjustments = []
ext_vals = {}

def norm(n):
    n = n.lower()
    n = re.sub(r'[^a-z0-9 ]',' ',n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc|ltd)\b',' ',n)
    return re.sub(r'\s+',' ',n).strip()
REL = {norm(x) for x in related}
p0,p1 = cov["period"]
def inper(r): return p0 <= r["date"] <= p1

def make(excl=frozenset(), reinstate=frozenset()):
    return [r for r in rows if r["txn_id"] not in excl]

def helpers(rs):
    def cat(name): return sum(abs(r["amount"]) for r in rs if r["category"]==name and inper(r))
    def rp():
        tot=0; used=[]
        for r in rs:
            if r["amount"]<0 and inper(r) and norm(r["counterparty"]) in REL:
                if re.search(r'ACC-\d+-0N', str(r["account_id"])): continue
                tot+=abs(r["amount"]); used.append(r["txn_id"])
        rp.used=used
        return tot
    return cat, rp
def ext(k): return ext_vals[k]

def compute(rs):
    cat, rp = helpers(rs)
    val = eval(cov["formula"], {"cat":cat,"rp":rp,"ext":ext})
    used = getattr(rp,"used",[])
    return val, used

raw, used = compute(rows)
thr = eval(cov["threshold"])
op = cov["compliance_op"]
def status(v):
    ok = {"<=":v<=thr,"<":v<thr,">=":v>=thr,">":v>thr}[op]
    return "COMPLIANT" if ok else "BREACH"
st = status(raw)
print("formula:", cov["formula"], "| raw:", raw, "| thr:", thr, op, "| status:", st)
print("rp included txns:", used)

print("\ncounterfactual:")
flips=[]
for t in used:
    rs2=[r for r in rows if r["txn_id"]!=t]
    v2,_=compute(rs2); s2=status(v2)
    f = s2!=st
    print(f"  remove {t}: raw={v2:.2f} status={s2} flip={f}")
    if f: flips.append(t)
ev = None
if flips:
    ev = sorted(flips, key=lambda t: -abs(next(r["amount"] for r in rows if r["txn_id"]==t)))[0]
print("evidence:", ev)
print("addback: no include adjustments ->", "vacuous YES")
print("ANSWER actual:", round(raw,2))
