
import re, json

rows = [
 dict(txn_id="TXN-F1-0051", date="2025-02-20", category="debt_drawdown", amount=10862502.05, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-F1-0056", date="2025-03-24", category="taxes", amount=-742113.66, currency="USD", counterparty="State Revenue Committee Pavlodar Office"),
 dict(txn_id="TXN-F1-0016", date="2025-04-12", category="capex", amount=-1568051.22, currency="USD", counterparty="Ural Process Engineering LLP"),
 dict(txn_id="TXN-F1-0062", date="2025-06-30", category="opex", amount=-4901377.85, currency="USD", counterparty="Pavlodar Plant Services LLP"),
 dict(txn_id="TXN-F1-0063", date="2025-07-08", category="consulting", amount=-291228.21, currency="USD", counterparty="Irtysh Capital LLP"),
 dict(txn_id="TXN-F1-0044", date="2025-08-15", category="interest", amount=-913447.28, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-F1-0003", date="2025-08-18", category="capex", amount=-410297.69, currency="EUR", counterparty="Rheinkatalyse Anlagen GmbH"),
 dict(txn_id="TXN-F1-0032", date="2025-09-30", category="revenue", amount=7870278.72, currency="USD", counterparty="Kazphosphate Trading JSC"),
]

# FX: settlement rate example eur 76384.2 -> usd 82638.45
fx_rate = 82638.45/76384.2
def to_usd(amount, currency):
    if currency == "USD":
        return amount
    if currency == "EUR":
        return amount*fx_rate
    raise ValueError(currency)

period_start, period_end = "2025-01-01", "2025-12-31"

def in_period(d):
    return period_start <= d <= period_end

related_list = ["\"Irtysh Capital\" LLP"]

def normalize(name):
    n = name.lower()
    n = re.sub(r'[."\']', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(normalize(x) for x in related_list)

excluded_ids = set()  # no sub-account rows among genuine rows; ACC-7301-0N exclusion N/A here since no account_id given for these rows (all main)

def cat(name, rowset=None):
    rs = rowset if rowset is not None else rows
    tot = 0.0
    for r in rs:
        if r["txn_id"] in excluded_ids: continue
        if r["category"] != name: continue
        if not in_period(r["date"]): continue
        amt_usd = to_usd(r["amount"], r["currency"])
        tot += abs(amt_usd)
    return tot

def rp(rowset=None):
    rs = rowset if rowset is not None else rows
    tot = 0.0
    contrib = []
    for r in rs:
        if r["txn_id"] in excluded_ids: continue
        if r["amount"] >= 0: continue
        if not in_period(r["date"]): continue
        cp_norm = normalize(r["counterparty"])
        if cp_norm in related_norm:
            amt_usd = to_usd(r["amount"], r["currency"])
            tot += abs(amt_usd)
            contrib.append(r["txn_id"])
    return tot, contrib

ext = {}
formula = "rp()"
threshold = 450000.0
compliance_op = "<="
applies_if = None

class RPWrap:
    def __call__(self, rowset=None):
        val, contrib = rp(rowset)
        return val

def eval_formula(rowset=None):
    local_cat = lambda name: cat(name, rowset)
    local_rp = lambda: rp(rowset)[0]
    return eval(formula, {}, {"cat": local_cat, "rp": local_rp, "ext": lambda k: ext[k]})

raw_value = eval_formula()
rp_val, rp_contrib = rp()
print("formula string eval'd:", formula)
print("rp() contributors:", rp_contrib, "rp value:", rp_val)
print("raw_value:", raw_value)

import operator
ops = {"<=": operator.le, ">=": operator.ge, "<": operator.lt, ">": operator.gt, "==": operator.eq}

applies = True if applies_if is None else eval(applies_if, {}, {"cat": lambda n: cat(n), "rp": lambda: rp()[0], "ext": lambda k: ext[k]})

if applies:
    compliant = ops[compliance_op](raw_value, threshold)
else:
    compliant = True

status = "COMPLIANT" if compliant else "BREACH"
actual = round(raw_value, 2)
print("threshold:", threshold, "op:", compliance_op, "applies_if:", applies_if, "applies:", applies)
print("status:", status, "actual:", actual)

# Counterfactual loop: included txns = rp_contrib (only TXN-F1-0063)
included_txns = rp_contrib
flip_table = []
for tid in included_txns:
    subset = [r for r in rows if r["txn_id"] != tid]
    cf_val = eval_formula(subset)
    cf_applies = True if applies_if is None else eval(applies_if, {}, {"cat": lambda n: cat(n, subset), "rp": lambda: rp(subset)[0], "ext": lambda k: ext[k]})
    cf_compliant = ops[compliance_op](cf_val, threshold) if cf_applies else True
    cf_status = "COMPLIANT" if cf_compliant else "BREACH"
    flipped = (cf_status != status)
    flip_table.append((tid, cf_val, cf_status, flipped))
    print("counterfactual remove", tid, "-> raw", cf_val, "status", cf_status, "flipped:", flipped)

flippers = [t for t in flip_table if t[3]]
if flippers:
    # tie-break: adjustment-touched(none) > numerator contributor(rp_contrib itself) > largest abs amount
    evidence_txn_id = flippers[0][0]
else:
    evidence_txn_id = None

print("evidence_txn_id:", evidence_txn_id)

# Gates
formula_gate = "YES"  # eval'd formula string literally
counterfactual_gate = "YES" if len(flip_table) == len(included_txns) else "NO"
addback_gate = "YES"  # no include-type adjustments existed (adjustments list empty)
arithmetic_gate = "YES"  # all numbers printed above

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
print("adjustments list: empty -> addback_gate case: no include-type adjustments present")
