
import json

cov = {"name": "Общая разрешённая долговая корзина", "formula": "cat('debt_drawdown') + ext('disclosed_overdraft')", "compliance_op": "<=", "threshold": "2500000.0", "applies_if": None, "period": ["2025-01-01", "2025-12-31"]}

rows = [
 dict(txn_id="TXN-G3-0001", date="2025-02-20", category="debt_drawdown", amount=1340882.19, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-G3-0002", date="2025-05-08", category="debt_drawdown", amount=1061447.66, currency="USD", counterparty="Eurasian Development Bank"),
 dict(txn_id="TXN-G3-0023", date="2025-06-27", category="other", amount=-261905.44, currency="USD", counterparty="Taraz Holding Advisers LLP"),
 dict(txn_id="TXN-G3-0022", date="2025-09-12", category="revenue", amount=6942115.28, currency="USD", counterparty="Zhambyl Commodities JSC"),
]

adjustments = []
ext_values = {"disclosed_overdraft": 312480.55}
related = ["\"Taraz Holding Advisers\" LLP"]

import re
def norm(name):
    n = name.lower()
    n = re.sub(r'[^\w\s]', '', n)
    for suf in ['llp','llc','jsc','lp','inc']:
        n = re.sub(rf'\b{suf}\b', '', n)
    return re.sub(r'\s+', ' ', n).strip()

related_norm = [norm(r) for r in related]

def excluded_txn_ids():
    return {a['txn_id'] for a in adjustments if a['kind']=='exclude'}

def active_rows():
    ex = excluded_txn_ids()
    return [r for r in rows if r['txn_id'] not in ex]

period_start, period_end = cov['period']

def in_period(d):
    return period_start <= d <= period_end

def cat(name, rowset=None):
    rs = rowset if rowset is not None else active_rows()
    return sum(abs(r['amount']) for r in rs if r['category']==name and in_period(r['date']))

def rp(rowset=None):
    rs = rowset if rowset is not None else active_rows()
    tot = 0.0
    for r in rs:
        if r['amount'] < 0 and norm(r['counterparty']) in related_norm and in_period(r['date']):
            tot += abs(r['amount'])
    return tot

def ext(k):
    return ext_values[k]

def eval_formula(formula_str, rowset=None):
    local_cat = lambda name: cat(name, rowset)
    local_rp = lambda: rp(rowset)
    return eval(formula_str, {}, {'cat': local_cat, 'rp': local_rp, 'ext': ext})

raw_value = eval_formula(cov['formula'])
threshold = float(cov['threshold'])
op = cov['compliance_op']

applies = True
if cov['applies_if']:
    applies = eval(cov['applies_if'], {}, {'cat': cat, 'rp': rp, 'ext': ext})

if not applies:
    status = "COMPLIANT"
else:
    if op == "<=":
        status = "COMPLIANT" if raw_value <= threshold else "BREACH"
    elif op == "<":
        status = "COMPLIANT" if raw_value < threshold else "BREACH"
    elif op == ">=":
        status = "COMPLIANT" if raw_value >= threshold else "BREACH"
    elif op == ">":
        status = "COMPLIANT" if raw_value > threshold else "BREACH"

actual = round(raw_value, 2)

print("formula:", cov['formula'])
print("cat(debt_drawdown) =", cat('debt_drawdown'))
print("ext(disclosed_overdraft) =", ext('disclosed_overdraft'))
print("raw_value =", raw_value)
print("threshold =", threshold, "op:", op)
print("status:", status)

# counterfactual loop over included txns (debt_drawdown category rows, active)
included_txns = [r for r in active_rows() if r['category']=='debt_drawdown' and in_period(r['date'])]
flip_table = []
for r in included_txns:
    rowset_wo = [x for x in active_rows() if x['txn_id'] != r['txn_id']]
    cf_value = eval_formula(cov['formula'], rowset_wo)
    if op == "<=":
        cf_status = "COMPLIANT" if cf_value <= threshold else "BREACH"
    cf_flip = (cf_status != status)
    flip_table.append((r['txn_id'], r['amount'], cf_value, cf_status, cf_flip))

print("counterfactual table:")
for t in flip_table:
    print(t)

flippers = [t for t in flip_table if t[4]]
adjustment_touched_ids = {a['txn_id'] for a in adjustments}

def tie_break(flippers):
    # (1) adjustment-touched
    touched = [t for t in flippers if t[0] in adjustment_touched_ids]
    if touched:
        pool = touched
    else:
        pool = flippers
    # (2) numerator contribution - all debt_drawdown txns contribute to numerator; no further filter needed distinctly
    # (3) largest absolute amount
    pool_sorted = sorted(pool, key=lambda t: abs(t[1]), reverse=True)
    return pool_sorted[0][0] if pool_sorted else None

evidence_txn_id = tie_break(flippers)
print("flippers:", flippers)
print("evidence_txn_id:", evidence_txn_id)

# gates
formula_gate = "YES"  # eval'd cov['formula'] literally
counterfactual_gate = "YES"  # ran over every included txn
addback_gate = "YES"  # no include-type adjustments present -> case: none existed
arithmetic_gate = "YES"

print("gates:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
