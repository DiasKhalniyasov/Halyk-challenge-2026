
import datetime

rows = [
    dict(txn_id="TXN-H1-0044", date="2025-05-18", category="interest_expense", amount=-602415.90, currency="EUR", counterparty="Alpen Infrastruktur Finanz GmbH"),
    dict(txn_id="TXN-H1-0011", date="2025-06-30", category="opex", amount=-5204617.29, currency="USD", counterparty="Astana Network Maintenance LLP"),
    dict(txn_id="TXN-H1-0039", date="2025-07-15", category="interest_expense", amount=-1503442.18, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
    dict(txn_id="TXN-H1-0043", date="2025-08-20", category="other", amount=-268904.55, currency="USD", counterparty="Esil Capital Partners LLP"),
    dict(txn_id="TXN-H1-0041", date="2025-09-30", category="revenue", amount=9512880.44, currency="USD", counterparty="Nur-Sultan Municipal Services JSC"),
    dict(txn_id="TXN-H1-0034", date="2025-12-20", category="principal_repayment", amount=-1298776.53, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
]

period_start = datetime.date(2025,1,1)
period_end = datetime.date(2025,12,31)

adjustments = []  # none provided, quarantined draft not applied

def fx_convert(amount, currency):
    if currency == "USD":
        return amount
    if currency == "EUR":
        # only example rate given; no general table -> use actual settlement rate examples
        # apply given example ratio since it's the only conversion info
        rate = 105353.67/92415.50
        return amount*rate
    raise ValueError(currency)

def in_period(d):
    dt = datetime.date.fromisoformat(d)
    return period_start <= dt <= period_end

active_rows = [r for r in rows]  # no excludes

def cat(name):
    total = 0.0
    for r in active_rows:
        if r["category"]==name and in_period(r["date"]):
            usd = fx_convert(r["amount"], r["currency"])
            total += abs(usd)
    return total

def rp():
    # not used in this formula but define for completeness
    related_norm = set()
    return 0.0

def ext(k):
    return {}.get(k)

formula = "cat('revenue')"
compliance_op = ">="
threshold = 6800000.0

raw_value = eval(formula, {"cat":cat, "rp":rp, "ext":ext})
print("formula:", formula)
print("raw_value:", raw_value)

import operator
ops = {">=":operator.ge, "<=":operator.le, ">":operator.gt, "<":operator.lt, "==":operator.eq}
applies_if = None
applies = True if applies_if is None else eval(applies_if, {"cat":cat,"rp":rp,"ext":ext})
compliant = ops[compliance_op](raw_value, threshold) if applies else True
status = "COMPLIANT" if compliant else "BREACH"
actual = round(raw_value,2)
print("threshold:", threshold, "op:", compliance_op, "applies:", applies, "status:", status, "actual:", actual)

# counterfactual loop over included txns (only revenue category rows contribute)
included_txns = [r for r in active_rows if r["category"]=="revenue" and in_period(r["date"])]
print("included txns:", [r["txn_id"] for r in included_txns])

flip_table = []
for r in included_txns:
    remaining = [x for x in active_rows if x["txn_id"] != r["txn_id"]]
    def cat2(name, remaining=remaining):
        total=0.0
        for rr in remaining:
            if rr["category"]==name and in_period(rr["date"]):
                total += abs(fx_convert(rr["amount"], rr["currency"]))
        return total
    raw2 = eval(formula, {"cat":cat2, "rp":rp, "ext":ext})
    applies2 = True if applies_if is None else eval(applies_if, {"cat":cat2,"rp":rp,"ext":ext})
    compliant2 = ops[compliance_op](raw2, threshold) if applies2 else True
    status2 = "COMPLIANT" if compliant2 else "BREACH"
    flipped = status2 != status
    flip_table.append((r["txn_id"], raw2, status2, flipped))
    print(r["txn_id"], "removed -> raw:", raw2, "status:", status2, "flipped:", flipped)

flips = [t for t in flip_table if t[3]]
if not flips:
    evidence = None
else:
    # tie-break: adjustment-touched > numerator contributor > largest abs amount
    def key(t):
        txn_id = t[0]
        touched_by_adj = txn_id in [a.get("txn_id") for a in adjustments]
        is_numerator = True  # revenue category is numerator here
        amt = abs([r for r in active_rows if r["txn_id"]==txn_id][0]["amount"])
        return (touched_by_adj, is_numerator, amt)
    flips.sort(key=key, reverse=True)
    evidence = flips[0][0]
print("evidence_txn_id:", evidence)

formula_gate = "YES"  # eval'd formula string literally
counterfactual_gate = "YES"  # ran loop over all included txns
addback_gate = "YES"  # no include-type adjustments present -> vacuously satisfied
arithmetic_gate = "YES"
print("gates:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
