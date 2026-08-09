
import pandas as pd

rows = [
("TXN-J6-0026","2025-02-14","rent",-412648.46,"USD"),
("TXN-J6-0049","2025-03-19","revenue_q1",3112159.46,"USD"),
("TXN-J6-0017","2025-04-22","capex",-2551757.64,"USD"),
("TXN-J6-0060","2025-06-24","revenue_q2",3108935.22,"USD"),
("TXN-J6-0018","2025-07-03","other",-9039554.71,"USD"),
("TXN-J6-0009","2025-08-27","revenue_q3",2725137.37,"EUR"),
("TXN-J6-0002","2025-09-12","interest_expense",-1128378.65,"USD"),
("TXN-J6-0028","2025-11-18","revenue_q4",3298311.19,"USD"),
]
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency"])
df["date"]=pd.to_datetime(df["date"])
EUR_USD=1.14
def to_usd(amount,currency):
    return amount*EUR_USD if currency=="EUR" else amount

period_start=pd.Timestamp("2025-01-01")
period_end=pd.Timestamp("2025-12-31")

adjustments = []  # none per bootstrap

def cat(name, data=None):
    d = df if data is None else data
    sub = d[(d.category==name) & (d.date>=period_start) & (d.date<=period_end)]
    return sub.apply(lambda r: abs(to_usd(r.amount,r.currency)), axis=1).sum()

related = []  # none
def norm(name):
    import re
    n=name.lower()
    n=re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',n)
    n=re.sub(r'[^\w\s]','',n)
    return n.strip()

def rp(data=None):
    d = df if data is None else data
    matched = d[(d.amount<0)]
    matched = matched[matched.counterparty.apply(lambda c: norm(c) in [norm(r) for r in related])] if related else matched.iloc[0:0]
    return matched.apply(lambda r: abs(to_usd(r.amount,r.currency)), axis=1).sum()

external_values = {"group_capex":32053535.58}
def ext(k):
    return external_values[k]

formula = "abs(ext('group_capex') - cat('capex'))"
threshold = 20000000.0
compliance_op = "<="

def evaluate(data=None):
    _cat = lambda name: cat(name, data)
    _rp = lambda: rp(data)
    _ext = ext
    return eval(formula, {}, {"cat":_cat,"rp":_rp,"ext":_ext,"abs":abs})

raw_value = evaluate()
print("formula evaluated:", formula)
print("raw_value:", raw_value)
print("threshold:", threshold, "op:", compliance_op)

def compliant(v):
    return eval(f"v {compliance_op} threshold", {}, {"v":v,"threshold":threshold})

status = "COMPLIANT" if compliant(raw_value) else "BREACH"
print("status:", status)

# counterfactual loop: only capex rows are "included in metric" (numerator/denominator components)
included_txns = df[(df.category=="capex") & (df.date>=period_start) & (df.date<=period_end)]["txn_id"].tolist()
print("included txns for counterfactual:", included_txns)

flip_table=[]
for tid in included_txns:
    sub_df = df[df.txn_id != tid]
    v2 = evaluate(sub_df)
    st2 = "COMPLIANT" if compliant(v2) else "BREACH"
    flipped = st2 != status
    flip_table.append((tid, v2, st2, flipped))

print("flip table:", flip_table)

flips = [t for t in flip_table if t[3]]
evidence_txn_id = None
if flips:
    # tie-break rules omitted since we expect none
    flips_sorted = sorted(flips, key=lambda t: -abs(df[df.txn_id==t[0]].amount.values[0]))
    evidence_txn_id = flips_sorted[0][0]

print("evidence_txn_id:", evidence_txn_id)

# addback gate: no include-type adjustments exist
addback_gate_case = "no include-type adjustments present in bootstrap adjustments list"
print("addback_gate case:", addback_gate_case)

actual = round(raw_value, 2)
print("FINAL actual:", actual, "status:", status)
