
import re

rows = [
 dict(txn_id="TXN-G2-0007", date="2025-03-12", category="financing_proceeds", amount=5264338.19, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-G2-0017", date="2025-04-17", category="other", amount=-1180442.55, currency="USD", counterparty="Semey Logistics Assets LLP"),
 dict(txn_id="TXN-G2-0003", date="2025-06-11", category="other", amount=-268204.55, currency="USD", counterparty="Alatau Advisory Partners LLP"),
 dict(txn_id="TXN-G2-0030", date="2025-06-26", category="opex", amount=-3482116.73, currency="USD", counterparty="Semey Plant Services LLP"),
 dict(txn_id="TXN-G2-0024", date="2025-07-29", category="unrestricted_transfers", amount=-2409317.86, currency="USD", counterparty="Irtysh Brand Holdings LLP"),
 dict(txn_id="TXN-G2-0046", date="2025-09-05", category="revenue", amount=7612884.41, currency="USD", counterparty="East Kazakhstan Trading JSC"),
]

period_start, period_end = "2025-01-01", "2025-12-31"
related_raw = ["Alatau Advisory Partners, LLP"]

def norm(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(norm(x) for x in related_raw)

def in_period(d):
    return period_start <= d <= period_end

def cat(name, rowset=None):
    rowset = rows if rowset is None else rowset
    return sum(abs(r["amount"]) for r in rowset if r["category"]==name and in_period(r["date"]))

def rp(rowset=None):
    rowset = rows if rowset is None else rowset
    total = 0.0
    included = []
    for r in rowset:
        if r["amount"] < 0 and in_period(r["date"]) and norm(r["counterparty"]) in related_norm:
            total += abs(r["amount"])
            included.append(r["txn_id"])
    return total, included

def ext(k):
    return {}[k]

cov_formula = "rp()"
threshold = 400000.0
compliance_op = "<="
applies_if = None

val, included_txns = rp()
raw_value = val
print("formula:", cov_formula)
print("rp() included txns:", included_txns, "raw_value:", raw_value)

def eval_formula(rowset):
    def rp_():
        return rp(rowset)[0]
    return eval(cov_formula, {"rp": rp_, "cat": cat, "ext": ext})

raw_eval = eval_formula(rows)
print("eval(formula):", raw_eval)

applies = True if applies_if is None else eval(applies_if, {"rp": lambda: rp(rows)[0], "cat": cat, "ext": ext})
if not applies:
    status = "COMPLIANT"
else:
    status = "COMPLIANT" if (raw_eval <= threshold) else "BREACH"
print("applies_if:", applies_if, "-> applies:", applies)
print("threshold:", threshold, "op:", compliance_op, "status:", status)

# counterfactual loop
flip_table = []
for r in rows:
    if r["txn_id"] in included_txns:
        subset = [x for x in rows if x["txn_id"] != r["txn_id"]]
        cf_val = eval_formula(subset)
        cf_status = "COMPLIANT" if cf_val <= threshold else "BREACH"
        flipped = (cf_status != status)
        flip_table.append((r["txn_id"], cf_val, cf_status, flipped))

print("counterfactual table:", flip_table)

flippers = [t for t in flip_table if t[3]]
if not flippers:
    evidence_txn_id = None
else:
    # tie-break rules (none needed here since none flip, but implement generally)
    def sortkey(t):
        txn = next(r for r in rows if r["txn_id"]==t[0])
        touched_by_adjustment = False  # no adjustments in this dataset
        contributes_numerator = t[0] in included_txns
        return (not touched_by_adjustment, not contributes_numerator, -abs(txn["amount"]))
    flippers.sort(key=sortkey)
    evidence_txn_id = flippers[0][0]

print("evidence_txn_id:", evidence_txn_id)

actual = round(raw_eval, 2)
print("actual:", actual)

formula_gate = "YES"  # eval'd cov_formula string literally
counterfactual_gate = "YES"  # loop ran over all included txns (1 included)
addback_gate = "YES"  # no include-type adjustments existed -> vacuously satisfied
arithmetic_gate = "YES"  # all numbers printed above

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
print("No adjustments present in bootstrap (adjustments list empty) -> addback_gate case: none existed")
