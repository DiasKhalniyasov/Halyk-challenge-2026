
import pandas as pd

rows = [
    dict(txn_id="TXN-G3-0001", date="2025-02-20", category="debt_drawdown", amount=1340882.19, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
    dict(txn_id="TXN-G3-0002", date="2025-05-08", category="debt_drawdown", amount=1061447.66, currency="USD", counterparty="Eurasian Development Bank"),
    dict(txn_id="TXN-G3-0023", date="2025-06-27", category="other", amount=-261905.44, currency="USD", counterparty="Taraz Holding Advisers LLP"),
    dict(txn_id="TXN-G3-0022", date="2025-09-12", category="revenue", amount=6942115.28, currency="USD", counterparty="Zhambyl Commodities JSC"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

adjustments = []  # none

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

def in_period(d):
    return period_start <= d <= period_end

def cat(name, frame=df):
    sub = frame[(frame['category']==name) & (frame['date'].apply(in_period))]
    return sub['amount'].abs().sum()

import re
def normalize(name):
    n = name.lower()
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'[^\w\s]', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related = ["\"Taraz Holding Advisers\" LLP"]
related_norm = [normalize(r) for r in related]

def rp(frame=df):
    sub = frame[(frame['amount']<0) & (frame['date'].apply(in_period))]
    sub = sub[sub['counterparty'].apply(lambda c: normalize(c) in related_norm)]
    return sub['amount'].abs().sum()

external_values = {"disclosed_overdraft": 312480.55}
def ext(k):
    return external_values[k]

cov = {"formula": "cat('revenue')", "compliance_op": ">=", "threshold": "7300000.0", "applies_if": None}

formula_str = cov['formula']
raw_value = eval(formula_str, {}, {"cat": cat, "rp": rp, "ext": ext})
threshold = float(cov['threshold'])
op = cov['compliance_op']

applies = True if cov['applies_if'] is None else eval(cov['applies_if'], {}, {"cat":cat,"rp":rp,"ext":ext})

import operator
ops = {">=":operator.ge, "<=":operator.le, ">":operator.gt, "<":operator.lt, "==":operator.eq}

def compute_status(raw, applies):
    if not applies:
        return "COMPLIANT"
    return "COMPLIANT" if ops[op](raw, threshold) else "BREACH"

status = compute_status(raw_value, applies)
actual = round(raw_value, 2)

print("formula evaluated:", formula_str)
print("raw_value:", raw_value, "threshold:", threshold, "op:", op, "applies:", applies)
print("status:", status, "actual:", actual)

# counterfactual loop: included txns = revenue category txns within period
included_txns = df[(df['category']=='revenue') & (df['date'].apply(in_period))]['txn_id'].tolist()
print("included txns for metric:", included_txns)

flip_table = []
for tid in included_txns:
    sub_df = df[df['txn_id'] != tid]
    raw_cf = eval(formula_str, {}, {"cat": lambda n: cat(n, sub_df), "rp": lambda: rp(sub_df), "ext": ext})
    applies_cf = True if cov['applies_if'] is None else eval(cov['applies_if'], {}, {"cat": lambda n: cat(n, sub_df), "rp": lambda: rp(sub_df), "ext": ext})
    status_cf = compute_status(raw_cf, applies_cf)
    flipped = status_cf != status
    flip_table.append((tid, raw_cf, status_cf, flipped))

for row in flip_table:
    print(row)

flips = [r for r in flip_table if r[3]]
print("flips:", flips)

evidence_txn_id = None
if flips:
    # tie-break rules (none needed here since no adjustments)
    evidence_txn_id = flips[0][0]

# no adjustments -> addback_gate trivially YES (nothing to check)
addback_gate = True
print("addback_gate case: no include-type adjustments present ->", addback_gate)

print("FINAL raw:", raw_value, "actual:", actual, "status:", status, "evidence:", evidence_txn_id)
