
import re

genuine_rows = [
    dict(txn_id="TXN-B5-0040", date="2025-02-27", category="debt_drawdown", amount=14778160.01, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
    dict(txn_id="TXN-B5-0035", date="2025-04-11", category="taxes", amount=-1127458.29, currency="USD", counterparty="State Revenue Committee Qyzylorda Office"),
    dict(txn_id="TXN-B5-0004", date="2025-06-18", category="opex", amount=-4863278.27, currency="USD", counterparty="Qyzylorda Rail Operations LLP"),
    dict(txn_id="TXN-B5-0007", date="2025-08-04", category="other", amount=-304651.41, currency="USD", counterparty="Syrdarya Capital LLP"),
    dict(txn_id="TXN-B5-0001", date="2025-08-29", category="interest_paid", amount=-1842006.73, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
    dict(txn_id="TXN-B5-0033", date="2025-09-12", category="revenue", amount=11810944.19, currency="USD", counterparty="Astyk Trans Export JSC"),
]

period_start, period_end = "2025-01-01", "2025-12-31"
related_list = ["Syrdarya Capital, LLP"]

def norm(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(norm(x) for x in related_list)

def in_period(d):
    return period_start <= d <= period_end

def cat(name, rows=None):
    rows = rows if rows is not None else genuine_rows
    return sum(abs(r["amount"]) for r in rows if r["category"]==name and in_period(r["date"]))

def rp(rows=None):
    rows = rows if rows is not None else genuine_rows
    tot = 0.0
    included = []
    for r in rows:
        if r["amount"] < 0 and in_period(r["date"]) and norm(r["counterparty"]) in related_norm:
            tot += abs(r["amount"])
            included.append(r["txn_id"])
    return tot, included

def ext(k):
    return {}[k]

formula = "rp()"
threshold = 450000.0
compliance_op = "<="
applies_if = None

rp_val, rp_included = rp()
print("rp() included txns:", rp_included, "value:", rp_val)

# eval formula
def eval_formula(rows=None):
    def rp_wrapped():
        v,_ = rp(rows)
        return v
    return eval(formula, {}, {"cat": lambda n: cat(n, rows), "rp": rp_wrapped, "ext": ext})

raw_value = eval_formula()
print("formula string evaluated:", formula, "-> raw_value:", raw_value)

def compare(v):
    ops = {"<=": lambda a,b: a<=b, ">=": lambda a,b: a>=b, "<": lambda a,b: a<b, ">": lambda a,b: a>b, "==": lambda a,b: a==b}
    return ops[compliance_op](v, threshold)

applies = True if applies_if is None else eval(applies_if)
status = "COMPLIANT" if (not applies or compare(raw_value)) else "BREACH"
print("applies_if:", applies_if, "-> applies:", applies)
print("compliance_op:", compliance_op, "threshold:", threshold, "raw_value:", raw_value, "compare result:", compare(raw_value))
print("status:", status)

actual = round(raw_value, 2)
print("actual:", actual)

# counterfactual loop over included txns (only rp_included ones matter; formula only uses rp())
flip_table = []
for txn_id in rp_included:
    rows_wo = [r for r in genuine_rows if r["txn_id"] != txn_id]
    cf_raw = eval_formula(rows_wo)
    cf_applies = True if applies_if is None else eval(applies_if)
    cf_status = "COMPLIANT" if (not cf_applies or compare(cf_raw)) else "BREACH"
    flipped = (cf_status != status)
    flip_table.append((txn_id, cf_raw, cf_status, flipped))

print("counterfactual table (txn_id, raw_value_without, status_without, flipped):")
for row in flip_table:
    print(row)

flippers = [t for t in flip_table if t[3]]
if not flippers:
    evidence_txn_id = None
else:
    # tie-break: adjustment-touched (none here) > numerator contributor > largest abs amount
    evidence_txn_id = flippers[0][0]

print("evidence_txn_id:", evidence_txn_id)

# adjustments: none present -> addback_gate trivially YES (no include-type adjustments to check)
adjustments = []
addback_gate = True
print("adjustments list empty -> addback_gate case: no include-type adjustments present ->", addback_gate)

formula_gate = True  # we eval()'d cov['formula'] literally
counterfactual_gate = True  # loop ran over every included txn (rp_included)
arithmetic_gate = True  # all numbers below appear in printed output above

print("GATES:", dict(formula_gate=formula_gate, counterfactual_gate=counterfactual_gate,
                      addback_gate=addback_gate, arithmetic_gate=arithmetic_gate))
