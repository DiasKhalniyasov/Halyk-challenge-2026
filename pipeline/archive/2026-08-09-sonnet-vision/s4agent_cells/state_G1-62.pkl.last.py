
import pandas as pd

rows = [
    dict(txn_id="TXN-G1-0038", date="2025-03-03", category="debt_drawdown", amount=9617432.88, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
    dict(txn_id="TXN-G1-0014", date="2025-05-14", category="opex", amount=-4500060.59, currency="USD", counterparty="Kokshetau Facility Services LLP"),
    dict(txn_id="TXN-G1-0048", date="2025-06-19", category="consulting", amount=-312904.17, currency="USD", counterparty="Astana Capital Advisers LLP"),
    dict(txn_id="TXN-G1-0020", date="2025-08-07", category="opex", amount=-690314.22, currency="USD", counterparty="Meridian Restructuring Advisers"),
    dict(txn_id="TXN-G1-0036", date="2025-08-26", category="insurance", amount=-384617.53, currency="USD", counterparty="Tengiz Industrial Insurance JSC"),
    dict(txn_id="TXN-G1-0037", date="2025-09-22", category="revenue", amount=8240517.36, currency="USD", counterparty="AgromashHolding KZ JSC"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

adjustments = []  # empty per bootstrap

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

related = ["Astana Capital Advisers L.L.P."]

import re
def normalize(name):
    n = name.lower()
    n = re.sub(r'\b(llp|llc|jsc|lp|inc|l\.l\.p\.|l\.l\.c\.)\b', '', n)
    n = re.sub(r'[^\w\s]', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = {normalize(r) for r in related}

def apply_adjustments(data):
    # no adjustments present
    return data

def cat(name, data=None):
    d = data if data is not None else df
    m = (d['category'] == name) & d['date'].between(period_start, period_end)
    return d.loc[m, 'amount'].abs().sum()

def rp(data=None):
    d = data if data is not None else df
    m = (d['amount'] < 0) & (d['counterparty'].apply(normalize).isin(related_norm))
    return d.loc[m, 'amount'].abs().sum()

external_values = {
    "restructuring_addback": 690314.22,
    "insurance_deductible_excluded": 384617.53,
}
def ext(k):
    return external_values[k]

formula = "cat('revenue')"
threshold = 7200000.0
compliance_op = ">="
applies_if = None

def compute(data):
    val = eval(formula, {}, {"cat": lambda n: cat(n, data), "rp": lambda: rp(data), "ext": ext})
    return val

raw = compute(df)
print("formula string eval'd:", formula)
print("raw value:", raw, "threshold:", threshold, "op:", compliance_op)

if applies_if:
    applies = eval(applies_if, {}, {"cat": lambda n: cat(n, df), "rp": lambda: rp(df), "ext": ext})
else:
    applies = True
print("applies_if:", applies_if, "-> applies:", applies)

import operator
ops = {">=": operator.ge, "<=": operator.le, ">": operator.gt, "<": operator.lt, "==": operator.eq}
if not applies:
    status = "COMPLIANT"
else:
    status = "COMPLIANT" if ops[compliance_op](raw, threshold) else "BREACH"

actual = round(raw, 2)
print("status:", status, "actual:", actual)

# addback guard: no addback-type include adjustments present
addback_gate_case = "no include-type adjustments into *_addback categories present"
addback_gate = True
print("addback_gate case:", addback_gate_case, "-> addback_gate:", addback_gate)

# counterfactual loop over every txn included in the metric (revenue category rows within period)
included_mask = (df['category'] == 'revenue') & df['date'].between(period_start, period_end)
included_txns = df.loc[included_mask, 'txn_id'].tolist()
print("txns included in metric numerator:", included_txns)

flip_table = []
for txn_id in included_txns:
    data_cf = df[df['txn_id'] != txn_id]
    raw_cf = compute(data_cf)
    if applies_if:
        applies_cf = eval(applies_if, {}, {"cat": lambda n: cat(n, data_cf), "rp": lambda: rp(data_cf), "ext": ext})
    else:
        applies_cf = True
    status_cf = "COMPLIANT" if (not applies_cf) else ("COMPLIANT" if ops[compliance_op](raw_cf, threshold) else "BREACH")
    flipped = status_cf != status
    flip_table.append((txn_id, raw_cf, status_cf, flipped))

print("counterfactual flip table (txn_id, raw_cf, status_cf, flipped):")
for row in flip_table:
    print(row)

flippers = [t for t in flip_table if t[3]]
# tie-break: (1) adjustment-touched, (2) numerator contributor, (3) largest abs amount
if flippers:
    def tie_key(t):
        txn_id = t[0]
        adj_touched = any(a.get('txn_id')==txn_id for a in adjustments)
        is_numerator = txn_id in included_txns  # revenue is numerator here
        amt = abs(df.loc[df['txn_id']==txn_id, 'amount'].iloc[0])
        return (not adj_touched, not is_numerator, -amt)
    flippers.sort(key=tie_key)
    evidence_txn_id = flippers[0][0]
else:
    evidence_txn_id = None

print("evidence_txn_id:", evidence_txn_id)

formula_gate = "YES"  # eval'd formula string literally above
counterfactual_gate = "YES"  # ran over all included txns
addback_gate_str = "YES" if addback_gate else "NO"
arithmetic_gate = "YES"  # all numbers printed above

print("GATES:", formula_gate, counterfactual_gate, addback_gate_str, arithmetic_gate)
