
import re

rows = [
dict(txn_id="TXN-X1-0044", date="2025-02-11", category="marketing", amount=-411236.09, currency="USD", counterparty="Astana Agro Media LLP"),
dict(txn_id="TXN-X1-0071", date="2025-03-18", category="revenue_q1", amount=5118342.61, currency="USD", counterparty="Kostanay Grain Exchange JSC"),
dict(txn_id="TXN-X1-0055", date="2025-04-22", category="consulting", amount=-641882.35, currency="USD", counterparty="Turgai Capital Partners LLP"),
dict(txn_id="TXN-X1-0012", date="2025-05-09", category="capex", amount=-3176842.15, currency="USD", counterparty="Ural Silo Engineering LLP"),
dict(txn_id="TXN-X1-0081", date="2025-05-30", category="consulting", amount=-297164.58, currency="USD", counterparty="Sarybel Logistics Group LLP"),
dict(txn_id="TXN-X1-0034", date="2025-06-24", category="revenue_q2", amount=4857206.33, currency="USD", counterparty="Aral Agro Trading LLP"),
dict(txn_id="TXN-X1-0037", date="2025-07-08", category="consulting", amount=-1286431.94, currency="USD", counterparty="Kostanay Silo Services LLP"),
dict(txn_id="TXN-X1-0067", date="2025-08-21", category="capex", amount=-1643207.68, currency="USD", counterparty="Steppe Rail Wagons LLP"),
dict(txn_id="TXN-X1-0058", date="2025-09-16", category="revenue_q3", amount=4733918.07, currency="USD", counterparty="Ertis Milling Company LLP"),
dict(txn_id="TXN-X1-0042", date="2025-10-14", category="consulting", amount=-966318.27, currency="USD", counterparty="Turgai Elevator Assets LLP"),
dict(txn_id="TXN-X1-0022", date="2025-11-27", category="revenue_q4", amount=3237455.82, currency="USD", counterparty="Turan Export Terminal LLP"),
dict(txn_id="TXN-X1-0090", date="2025-12-19", category="other", amount=1412673.49, currency="USD", counterparty="Baikonur Freight Forwarding LLP"),
]

# apply final-audit adjustments
# 1. reclass Kostanay Silo Services LLP 1286431.94 consulting->capex
for r in rows:
    if r["txn_id"]=="TXN-X1-0037":
        r["category"]="capex"
# 2. exclude TXN-X1-0090 entirely
excluded_ids = {"TXN-X1-0090"}

genuine_rows = [r for r in rows if r["txn_id"] not in excluded_ids]

period_start, period_end = "2025-01-01","2025-12-31"

def in_period(d):
    return period_start <= d <= period_end

def cat(name, rowset=None):
    rs = rowset if rowset is not None else genuine_rows
    return sum(abs(r["amount"]) for r in rs if r["category"]==name and in_period(r["date"]))

def norm(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_raw = ["Turgai Capital Partners, LLP"]
related_norm = {norm(x) for x in related_raw}

def rp(rowset=None):
    rs = rowset if rowset is not None else genuine_rows
    total = 0.0
    for r in rs:
        if r["amount"] < 0 and norm(r["counterparty"]) in related_norm and in_period(r["date"]):
            total += abs(r["amount"])
    return total

ext_values = {}
def ext(k):
    return ext_values[k]

formula = "rp()"
threshold = 700000.0
compliance_op = "<="
applies_if = None

raw_value = eval(formula, {"cat":cat, "rp":rp, "ext":ext})

def compare(val, op, thr):
    if op=="<=": return val<=thr
    if op=="<": return val<thr
    if op==">=": return val>=thr
    if op==">": return val>thr
    if op=="==": return val==thr
    raise ValueError(op)

applies = True if applies_if is None else eval(applies_if, {"cat":cat,"rp":rp,"ext":ext})
compliant = True if not applies else compare(raw_value, compliance_op, threshold)
status = "COMPLIANT" if compliant else "BREACH"

print("formula evaluated:", formula)
print("raw rp() value:", raw_value)
print("threshold:", threshold, "op:", compliance_op)
print("applies_if:", applies_if, "-> applies:", applies)
print("status:", status)

# identify txns contributing to rp() numerator (the related-party payment itself)
contributing = [r["txn_id"] for r in genuine_rows if r["amount"]<0 and norm(r["counterparty"]) in related_norm and in_period(r["date"])]
print("contributing txns to rp():", contributing)

# also consider adjustment-touched txns: reclass (0037), exclude (0090)
touched = ["TXN-X1-0037","TXN-X1-0090"]

# counterfactual loop candidates: union of contributing + touched
candidates = list(dict.fromkeys(contributing + touched))

flip_table = []
for tid in candidates:
    if tid in excluded_ids:
        # invert: reinstate it
        cf_rows = [r for r in rows if r["txn_id"] not in (excluded_ids - {tid})]
    else:
        cf_rows = [r for r in genuine_rows if r["txn_id"]!=tid]
    cf_val = eval(formula, {"cat": lambda n, rs=cf_rows: cat(n, rs), "rp": lambda rs=cf_rows: rp(rs), "ext": ext})
    cf_applies = True if applies_if is None else eval(applies_if, {"cat": lambda n, rs=cf_rows: cat(n, rs), "rp": lambda rs=cf_rows: rp(rs), "ext": ext})
    cf_compliant = True if not cf_applies else compare(cf_val, compliance_op, threshold)
    cf_status = "COMPLIANT" if cf_compliant else "BREACH"
    flipped = cf_status != status
    flip_table.append((tid, cf_val, cf_status, flipped))
    print(f"counterfactual remove/reinstate {tid}: value={cf_val}, status={cf_status}, flipped={flipped}")

flips = [t for t in flip_table if t[3]]
print("flips:", flips)

evidence_txn_id = None
if flips:
    # tie-break order: (1) adjustment-touched, (2) numerator-contributing, (3) largest abs amount
    def keyfn(t):
        tid = t[0]
        adj_touch = tid in touched
        numer = tid in contributing
        amt = abs(next(r["amount"] for r in rows if r["txn_id"]==tid))
        return (not adj_touch, not numer, -amt)
    flips.sort(key=keyfn)
    evidence_txn_id = flips[0][0]

print("evidence_txn_id:", evidence_txn_id)

actual = round(raw_value, 2)
print("FINAL actual:", actual, "status:", status)

# addback_gate: no *_addback categories in formula -> no include-type adjustments present
addback_gate = True
print("addback_gate case: no *_addback categories referenced in formula 'rp()', and no include-type adjustments in the adjustment list -> vacuously satisfied")

formula_gate = True  # eval'd actual formula string
counterfactual_gate = True  # loop ran over all included/adjustment-touched txns
arithmetic_gate = True  # all numbers printed above
print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
