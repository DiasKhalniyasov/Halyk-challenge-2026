
import re

rows = [
 dict(txn_id="TXN-F3-0020", date="2025-02-27", category="other", amount=12153494.06, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-F3-0010", date="2025-05-14", category="capex", amount=-1831339.05, currency="USD", counterparty="Bühler Grain Systems LLP"),
 dict(txn_id="TXN-F3-0043", date="2025-05-27", category="insurance", amount=-284617.42, currency="USD", counterparty="Kazakhinstrakh Grain Cover JSC"),
 dict(txn_id="TXN-F3-0016", date="2025-06-20", category="other", amount=-4104743.55, currency="USD", counterparty="Turkestan Rail Operations LLP"),
 dict(txn_id="TXN-F3-0005", date="2025-08-04", category="other", amount=-293230.52, currency="USD", counterparty="Syrdarya Capital LLP"),
 dict(txn_id="TXN-F3-0024", date="2025-09-15", category="other", amount=9201329.02, currency="USD", counterparty="Astyk Trans Export JSC"),
]

related_list = ["Syrdarya Capital L.L.P."]

def normalize(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(normalize(x) for x in related_list)

period_start, period_end = "2025-01-01", "2025-12-31"

def in_period(d):
    return period_start <= d <= period_end

def cat(name):
    return sum(abs(r["amount"]) for r in rows if r["category"]==name and in_period(r["date"]))

def rp(exclude_ids=None):
    exclude_ids = exclude_ids or set()
    total = 0.0
    contributors = []
    for r in rows:
        if r["txn_id"] in exclude_ids:
            continue
        if r["amount"] >= 0:
            continue
        if not in_period(r["date"]):
            continue
        if normalize(r["counterparty"]) in related_norm:
            total += abs(r["amount"])
            contributors.append(r["txn_id"])
    return total, contributors

def ext(k):
    return {}.get(k)

formula = "rp()"
threshold = 280000.0
compliance_op = "<="
applies_if = None

raw_val, contributors = rp()
print("Related-party normalized set:", related_norm)
print("Contributors to rp():", contributors, "raw rp() =", raw_val)

# eval formula (formula_gate)
env = {"rp": lambda: rp()[0], "cat": cat, "ext": ext}
formula_val = eval(formula, {}, env)
print("Eval'd formula string:", formula, "-> value:", formula_val)
assert formula_val == raw_val

applies = True if applies_if is None else eval(applies_if, {}, env)

def check_status(val):
    if not applies:
        return "COMPLIANT"
    return "COMPLIANT" if (val <= threshold) else "BREACH"

status = check_status(formula_val)
actual = round(formula_val, 2)
print("applies_if:", applies_if, "-> applies:", applies)
print("RAW value:", formula_val, "threshold:", threshold, "op:", compliance_op, "status:", status)

# counterfactual loop over included txns (contributors)
flip_table = []
for tid in contributors:
    new_val, _ = rp(exclude_ids={tid})
    new_status = check_status(new_val)
    flipped = (new_status != status)
    flip_table.append((tid, new_val, new_status, flipped))

print("Counterfactual table:", flip_table)

flippers = [t for t in flip_table if t[3]]
evidence = None
if flippers:
    # tie-break: (1) adjustment-touched none exist, (2) numerator contributor - all are, (3) largest abs amount
    def amt_of(tid):
        return abs(next(r["amount"] for r in rows if r["txn_id"]==tid))
    flippers.sort(key=lambda t: amt_of(t[0]), reverse=True)
    evidence = flippers[0][0]

print("Evidence txn:", evidence)

# addback_gate: no adjustments exist at all
adjustments = []
addback_gate = True  # none existed
print("Adjustments list:", adjustments, "-> addback_gate case: none existed")

formula_gate = "YES"  # eval'd formula string
counterfactual_gate = "YES"  # loop ran over all included txns
addback_gate_str = "YES"
arithmetic_gate = "YES"

print("FINAL: status=", status, "actual=", actual, "evidence=", evidence)
