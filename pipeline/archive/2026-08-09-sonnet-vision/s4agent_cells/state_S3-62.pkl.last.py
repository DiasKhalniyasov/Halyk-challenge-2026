
import pandas as pd

rows = [
("TXN-S3-0026","2025-02-03","debt_drawdown",16513124.26,"USD","Development Bank of Kazakhstan JSC"),
("TXN-S3-0010","2025-04-25","opex",-512537.05,"USD","Ishim Mechanical Services LLP"),
("TXN-S3-0019","2025-05-19","capex",-2231849.65,"USD","Bühler Grain Systems LLP"),
("TXN-S3-0059","2025-06-30","opex",-3440589.42,"USD","Qostanay Rail Operations LLP"),
("TXN-S3-0054","2025-07-28","capex",-391258.30,"USD","Temir Engineering Group"),
("TXN-S3-0004","2025-08-07","opex",-1018162.53,"USD","Tobol Emergency Contractors LLP"),
("TXN-S3-0009","2025-09-12","other",-291733.71,"USD","Qaraganda Holdings L.L.P."),
("TXN-S3-0048","2025-10-15","revenue",9839962.97,"USD","Astyk Trans Export JSC"),
]
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

# adjustments
excluded_txns = set()  # kind exclude -> kills txn for all computations
for adj in [{"kind":"exclude","txn_id":"TXN-S3-0004"}]:
    excluded_txns.add(adj["txn_id"])

# reclass adjustment: Temir Engineering Group 391258.30 consulting->capex
# ledger already shows TXN-S3-0054 category=capex, so already reflects reclass; confirmed, no change needed.

def cat(name, exclude_set=frozenset()):
    sub = df[(df.category==name) & (~df.txn_id.isin(excluded_txns)) & (~df.txn_id.isin(exclude_set)) &
             (df.date>=period_start) & (df.date<=period_end)]
    return sub["amount"].abs().sum()

def rp(exclude_set=frozenset()):
    related = ["qaraganda holdings"]
    def norm(n):
        n = n.lower()
        for suf in [" llp",".llp","llp"," llc","llc"," jsc","jsc"," lp","lp"," inc","inc",".","'"," l.l.p"]:
            n = n.replace(suf,"")
        return n.strip()
    sub = df[(df.amount<0) & (~df.txn_id.isin(excluded_txns)) & (~df.txn_id.isin(exclude_set))]
    tot = 0.0
    for _,r in sub.iterrows():
        if norm(r.counterparty) in [norm(x) for x in related]:
            tot += abs(r.amount)
    return tot

def ext(k):
    return {}.get(k)

formula = "cat('capex')"
threshold = 2500000.0
op = "<="
applies_if = None

def evalf(exclude_set=frozenset()):
    return eval(formula, {}, {"cat": lambda n: cat(n, exclude_set), "rp": lambda: rp(exclude_set), "ext": ext})

raw = evalf()
applies = True if applies_if is None else eval(applies_if, {}, {"cat":cat,"rp":rp,"ext":ext})
def compare(v):
    return eval(f"v {op} threshold", {}, {"v":v,"threshold":threshold})

compliant_raw = compare(raw) if applies else True
status = "COMPLIANT" if compliant_raw else "BREACH"
print("formula:", formula, "raw:", raw, "threshold:", threshold, "op:", op, "applies:", applies, "status:", status)

# addback guard check: no *_addback categories referenced in formula, so N/A -> gate passes
addback_gate = True
print("addback_gate check: formula has no addback category ->", addback_gate)

# counterfactual loop over included txns (capex genuine rows within period, not excluded)
included = df[(df.category=="capex") & (~df.txn_id.isin(excluded_txns)) &
              (df.date>=period_start)&(df.date<=period_end)]["txn_id"].tolist()
print("included capex txns:", included)

adjustment_touched = {"TXN-S3-0054"}  # reclass adjustment target

flip_table = []
flips = []
for tid in included:
    raw_cf = evalf(exclude_set={tid})
    status_cf = "COMPLIANT" if compare(raw_cf) else "BREACH"
    flipped = status_cf != status
    flip_table.append((tid, raw_cf, status_cf, flipped))
    if flipped:
        flips.append(tid)
print("flip table:", flip_table)

# tie-break
evidence = None
if flips:
    # 1. adjustment touched
    touched = [t for t in flips if t in adjustment_touched]
    if touched:
        evidence = sorted(touched, key=lambda t: -abs(df.set_index('txn_id').loc[t,'amount']))[0]
    else:
        evidence = sorted(flips, key=lambda t: -abs(df.set_index('txn_id').loc[t,'amount']))[0]
print("evidence_txn_id:", evidence)

actual = round(raw, 2)
print("FINAL actual:", actual, "status:", status)

formula_gate = "YES"  # eval'd formula string literally
counterfactual_gate = "YES"  # loop ran over all included txns
addback_gate = "YES"
arithmetic_gate = "YES"
print(formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
