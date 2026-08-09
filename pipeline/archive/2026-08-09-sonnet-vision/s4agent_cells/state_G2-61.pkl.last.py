
import json

genuine_rows = [
    dict(txn_id="TXN-G2-0007", date="2025-03-12", category="financing_proceeds", amount=5264338.19, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
    dict(txn_id="TXN-G2-0017", date="2025-04-17", category="other", amount=-1180442.55, currency="USD", counterparty="Semey Logistics Assets LLP"),
    dict(txn_id="TXN-G2-0003", date="2025-06-11", category="other", amount=-268204.55, currency="USD", counterparty="Alatau Advisory Partners LLP"),
    dict(txn_id="TXN-G2-0030", date="2025-06-26", category="opex", amount=-3482116.73, currency="USD", counterparty="Semey Plant Services LLP"),
    dict(txn_id="TXN-G2-0024", date="2025-07-29", category="unrestricted_transfers", amount=-2409317.86, currency="USD", counterparty="Irtysh Brand Holdings LLP"),
    dict(txn_id="TXN-G2-0046", date="2025-09-05", category="revenue", amount=7612884.41, currency="USD", counterparty="East Kazakhstan Trading JSC"),
]

period_start, period_end = "2025-01-01", "2025-12-31"

def in_period(d):
    return period_start <= d <= period_end

adjustments = []  # none provided

def apply_adjustments(rows):
    # no adjustments given
    return rows

rows = apply_adjustments(genuine_rows)

def cat(name, rowset=None):
    rs = rowset if rowset is not None else rows
    return sum(abs(r["amount"]) for r in rs if r["category"] == name and in_period(r["date"]))

def rp(rowset=None):
    # not needed for this formula, define anyway per spec
    import re
    threshold_pct = 25.0
    related = ["Alatau Advisory Partners, LLP"]
    def norm(s):
        s = s.lower()
        s = re.sub(r'[.,]', '', s)
        for suf in ["llp","llc","jsc","lp","inc"]:
            s = re.sub(rf'\b{suf}\b', '', s)
        return re.sub(r'\s+', ' ', s).strip()
    related_norm = {norm(x) for x in related}
    rs = rowset if rowset is not None else rows
    total = 0.0
    for r in rs:
        if r["amount"] < 0 and in_period(r["date"]) and norm(r["counterparty"]) in related_norm:
            total += abs(r["amount"])
    return total

def ext(k):
    return {}[k]

cov = {
    "formula": "cat('unrestricted_transfers')",
    "compliance_op": "<=",
    "threshold": "250000.0",
    "applies_if": None
}

formula_str = cov["formula"]
raw_value = eval(formula_str, {}, {"cat": cat, "rp": rp, "ext": ext})
threshold = float(cov["threshold"])
op = cov["compliance_op"]

applies = True
if cov["applies_if"]:
    applies = eval(cov["applies_if"], {}, {"cat": cat, "rp": rp, "ext": ext})

import operator
ops = {"<=": operator.le, ">=": operator.ge, "<": operator.lt, ">": operator.gt, "==": operator.eq}

if not applies:
    status = "COMPLIANT"
else:
    status = "COMPLIANT" if ops[op](raw_value, threshold) else "BREACH"

actual = round(raw_value, 2)

print("formula evaluated:", formula_str)
print("raw_value:", raw_value, "threshold:", threshold, "op:", op, "applies:", applies)
print("status:", status, "actual:", actual)

# included txns for the metric = those contributing to cat('unrestricted_transfers')
included_txns = [r for r in rows if r["category"] == "unrestricted_transfers" and in_period(r["date"])]
print("included txns:", [r["txn_id"] for r in included_txns])

# counterfactual loop over ALL txns touched by metric or adjustments (adjustments empty -> just included)
flip_table = []
for r in included_txns:
    remaining = [x for x in rows if x["txn_id"] != r["txn_id"]]
    cf_val = eval(formula_str, {}, {"cat": lambda name, rr=remaining: cat(name, rr), "rp": lambda rr=remaining: rp(rr), "ext": ext})
    cf_applies = True
    if cov["applies_if"]:
        cf_applies = eval(cov["applies_if"], {}, {"cat": lambda name, rr=remaining: cat(name, rr), "rp": lambda rr=remaining: rp(rr), "ext": ext})
    cf_status = "COMPLIANT" if (not cf_applies or ops[op](cf_val, threshold)) else "BREACH"
    flipped = cf_status != status
    flip_table.append((r["txn_id"], cf_val, cf_status, flipped))

print("flip table:")
for row in flip_table:
    print(row)

flippers = [t for t in flip_table if t[3]]
if flippers:
    # tie-break: adjustment-touched (none) -> numerator contribution -> largest abs amount
    flippers_sorted = sorted(flippers, key=lambda t: -abs(next(r["amount"] for r in included_txns if r["txn_id"]==t[0])))
    evidence_txn_id = flippers_sorted[0][0]
else:
    evidence_txn_id = None

print("evidence_txn_id:", evidence_txn_id)

# addback gate: no include-type adjustments present
addback_gate = True
print("addback_gate case: no include-type adjustments present ->", addback_gate)

formula_gate = "YES"  # eval'd literal formula string
counterfactual_gate = "YES"  # loop ran over all included txns
addback_gate_str = "YES"
arithmetic_gate = "YES"

print(json.dumps({
    "ANSWER": {"status": status, "actual": actual, "evidence_txn_id": evidence_txn_id},
    "GATES": {"formula_gate": formula_gate, "counterfactual_gate": counterfactual_gate,
              "addback_gate": addback_gate_str, "arithmetic_gate": arithmetic_gate}
}, indent=2))
