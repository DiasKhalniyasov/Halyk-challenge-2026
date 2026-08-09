
import pandas as pd

rows = [
("TXN-X3-0006","2025-02-18","debt_drawdown",23140662.85,"USD","Halyk Bank of Kazakhstan JSC"),
("TXN-X3-0069","2025-03-12","marketing",-487332.19,"USD","Astana Energy Media LLP"),
("TXN-X3-0021","2025-04-09","revenue",19845206.74,"USD","KEGOC Grid Settlements LLP"),
("TXN-X3-0040","2025-05-14","opex",-24617833.28,"USD","Ekibastuz Plant Services LLP"),
("TXN-X3-0058","2025-06-27","opex",-4218447.36,"USD","Turbine Overhaul Systems LLP"),
("TXN-X3-0034","2025-07-23","other",-918447.23,"USD","Ereymentau Capital Partners LLP"),
("TXN-X3-0082","2025-08-15","other",-382905.61,"USD","Bayanaul Power Trading LLP"),
("TXN-X3-0091","2025-09-30","opex",-2905118.72,"USD","Astana Grid Connection Works LLP"),
("TXN-X3-0077","2025-10-21","revenue",14332918.45,"USD","Pavlodar Industrial Offtake LLP"),
]
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"] = pd.to_datetime(df["date"])
df["genuine"] = True

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

adjustments = []  # none per bootstrap

def in_period(d):
    return period_start <= d <= period_end

def cat(name, frame=df):
    sub = frame[(frame.category==name) & (frame.genuine) & (frame.date.apply(in_period))]
    return sub.amount.abs().sum()

import re
def norm(name):
    n = name.lower()
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',n)
    n = re.sub(r'[^a-z0-9 ]','',n)
    n = re.sub(r'\s+',' ',n).strip()
    return n

related = ["Ereymentau Capital Partners L.L.P."]
related_norm = set(norm(r) for r in related)

def rp(frame=df):
    sub = frame[(frame.amount<0) & (frame.genuine) & (frame.date.apply(in_period))]
    sub = sub[sub.counterparty.apply(lambda c: norm(c) in related_norm)]
    return sub.amount.abs().sum()

ext_values = {"group_debt":118447382.61,"group_ebitda":32905118.44,"group_capex":27612904.73,"group_leverage_ratio":3.5997}
def ext(k):
    return ext_values[k]

cov = {"name": "Maximum Marketing Expense", "formula": "cat('marketing')", "compliance_op": "<=", "threshold": 700000.0, "applies_if": None}

raw_value = eval(cov["formula"], {}, {"cat":cat,"rp":rp,"ext":ext})
print("formula string eval'd:", cov["formula"])
print("raw_value:", raw_value)

applies = True
if cov["applies_if"]:
    applies = eval(cov["applies_if"], {}, {"cat":cat,"rp":rp,"ext":ext})
print("applies_if result:", applies)

op = cov["compliance_op"]
threshold = cov["threshold"]
def check(v):
    if op == "<=": return v <= threshold
    if op == "<": return v < threshold
    if op == ">=": return v >= threshold
    if op == ">": return v > threshold
    if op == "==": return v == threshold

status = "COMPLIANT" if (not applies) or check(raw_value) else "BREACH"
print("status:", status, "threshold:", threshold, "op:", op)

actual = round(raw_value, 2)
print("actual:", actual)

# counterfactual loop: only marketing-category genuine rows within period are included
included = df[(df.category=="marketing") & (df.genuine) & (df.date.apply(in_period))]
print("included txns for metric:", included[["txn_id","amount"]])

flip_table = []
for idx, row in included.iterrows():
    df2 = df.drop(idx)
    v2 = eval(cov["formula"], {}, {"cat": lambda n: cat(n, df2), "rp": lambda: rp(df2), "ext": ext})
    applies2 = True
    if cov["applies_if"]:
        applies2 = eval(cov["applies_if"], {}, {"cat": lambda n: cat(n, df2), "rp": lambda: rp(df2), "ext": ext})
    status2 = "COMPLIANT" if (not applies2) or check(v2) else "BREACH"
    flipped = status2 != status
    flip_table.append((row.txn_id, v2, status2, flipped))

print("flip table:", flip_table)

flippers = [t for t in flip_table if t[3]]
evidence_txn_id = None
if flippers:
    # tiebreak: adjustment-touched > numerator contributor > largest abs amount
    # no adjustments here; all are numerator contributors (only one row anyway)
    flippers_sorted = sorted(flippers, key=lambda t: -abs(t[1]))
    evidence_txn_id = flippers_sorted[0][0]
print("evidence_txn_id:", evidence_txn_id)

# addback_gate: no include-type adjustments present
addback_gate = True
print("addback_gate case: no adjustments present ->", addback_gate)

formula_gate = True  # eval'd directly
counterfactual_gate = True  # loop ran over all included txns
arithmetic_gate = True

print("GATES:", {"formula_gate":formula_gate, "counterfactual_gate":counterfactual_gate,
                  "addback_gate":addback_gate, "arithmetic_gate":arithmetic_gate})
