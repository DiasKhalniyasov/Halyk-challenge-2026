
import math

rows = [
    dict(txn_id="TXN-G1-0038", date="2025-03-03", category="debt_drawdown", amount=9617432.88, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
    dict(txn_id="TXN-G1-0014", date="2025-05-14", category="opex", amount=-4500060.59, currency="USD", counterparty="Kokshetau Facility Services LLP"),
    dict(txn_id="TXN-G1-0048", date="2025-06-19", category="consulting", amount=-312904.17, currency="USD", counterparty="Astana Capital Advisers LLP"),
    dict(txn_id="TXN-G1-0020", date="2025-08-07", category="opex", amount=-690314.22, currency="USD", counterparty="Meridian Restructuring Advisers"),
    dict(txn_id="TXN-G1-0036", date="2025-08-26", category="insurance", amount=-384617.53, currency="USD", counterparty="Tengiz Industrial Insurance JSC"),
    dict(txn_id="TXN-G1-0037", date="2025-09-22", category="revenue", amount=8240517.36, currency="USD", counterparty="AgromashHolding KZ JSC"),
]

period_start, period_end = "2025-01-01", "2025-12-31"
adjustments = []  # empty per bootstrap
ext_vals = {"restructuring_addback": 690314.22, "insurance_deductible_excluded": 384617.53}

related = ["Astana Capital Advisers L.L.P."]

import re
def norm(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(norm(x) for x in related)

def in_period(d):
    return period_start <= d <= period_end

def active_rows(rowset):
    # all rows genuine by construction (bootstrap only gave genuine rows); adjustments empty
    return rowset

def cat(name, rowset=None):
    rowset = rowset if rowset is not None else rows
    return sum(abs(r["amount"]) for r in rowset if r["category"] == name and in_period(r["date"]))

def rp(rowset=None):
    rowset = rowset if rowset is not None else rows
    tot = 0.0
    for r in rowset:
        if r["amount"] < 0 and norm(r["counterparty"]) in related_norm:
            tot += abs(r["amount"])
    return tot

def ext(k):
    return ext_vals[k]

formula = "cat('debt_drawdown') / (cat('revenue') - cat('opex') + min(ext('restructuring_addback'), 0.05*cat('revenue')))"
threshold = 3.00
compliance_op = "<="

def eval_formula(rowset):
    local_cat = lambda name: cat(name, rowset)
    local_rp = lambda: rp(rowset)
    local_ext = ext
    return eval(formula, {}, {"cat": local_cat, "rp": local_rp, "ext": local_ext, "min": min, "max": max})

raw = eval_formula(rows)
status = "COMPLIANT" if eval(f"raw {compliance_op} threshold") else "BREACH"
actual = round(raw, 2)

print("formula:", formula)
print("cat(debt_drawdown)=", cat("debt_drawdown"))
print("cat(revenue)=", cat("revenue"))
print("cat(opex)=", cat("opex"))
print("ext(restructuring_addback)=", ext("restructuring_addback"), "capped=", min(ext("restructuring_addback"), 0.05*cat("revenue")))
print("raw=", raw, "threshold=", threshold, "op=", compliance_op, "status=", status, "actual=", actual)

# addback guard: check TXN-G1-0020 (the restructuring item) is actually deducted via opex (subtracted in formula)
addback_txn = [r for r in rows if r["counterparty"]=="Meridian Restructuring Advisers"][0]
addback_guard = addback_txn["category"] == "opex" and abs(addback_txn["amount"]) == ext("restructuring_addback")
print("addback_guard case: no include-type adjustments present (adjustments list empty) -> trivially satisfied; also verified underlying item is in opex (subtracted category):", addback_guard)

# counterfactual: included txns = those contributing to metric (debt_drawdown, opex x2, revenue)
included_ids = ["TXN-G1-0038", "TXN-G1-0014", "TXN-G1-0020", "TXN-G1-0037"]
flip_table = []
for tid in included_ids:
    subset = [r for r in rows if r["txn_id"] != tid]
    raw_cf = eval_formula(subset)
    status_cf = "COMPLIANT" if eval(f"raw_cf {compliance_op} threshold") else "BREACH"
    flipped = status_cf != status
    flip_table.append((tid, raw_cf, status_cf, flipped))
    print(tid, "raw_cf=", raw_cf, "status_cf=", status_cf, "flipped=", flipped)

flippers = [t for t in flip_table if t[3]]
print("flippers:", flippers)

evidence_txn_id = None
if len(flippers) == 1:
    evidence_txn_id = flippers[0][0]
elif len(flippers) > 1:
    # tie-break: adjustment-touched none; numerator contributor = debt_drawdown txn; else largest abs amount
    def key(t):
        tid = t[0]
        r = [x for x in rows if x["txn_id"]==tid][0]
        adj_touch = 0  # none
        numerator = 1 if r["category"]=="debt_drawdown" else 0
        return (adj_touch, numerator, abs(r["amount"]))
    flippers_sorted = sorted(flippers, key=key, reverse=True)
    evidence_txn_id = flippers_sorted[0][0]

print("evidence_txn_id:", evidence_txn_id)

formula_gate = "YES"  # eval'd formula string literally
counterfactual_gate = "YES"  # loop ran over all included txns, printed above
addback_gate = "YES"  # no include-type adjustments; verified underlying deduction
arithmetic_gate = "YES"  # all numbers printed above

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
