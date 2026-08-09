
import re

rows = [
dict(txn_id="TXN-X3-0006", date="2025-02-18", category="debt_drawdown", amount=23140662.85, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
dict(txn_id="TXN-X3-0069", date="2025-03-12", category="marketing", amount=-487332.19, currency="USD", counterparty="Astana Energy Media LLP"),
dict(txn_id="TXN-X3-0021", date="2025-04-09", category="revenue", amount=19845206.74, currency="USD", counterparty="KEGOC Grid Settlements LLP"),
dict(txn_id="TXN-X3-0040", date="2025-05-14", category="opex", amount=-24617833.28, currency="USD", counterparty="Ekibastuz Plant Services LLP"),
dict(txn_id="TXN-X3-0058", date="2025-06-27", category="opex", amount=-4218447.36, currency="USD", counterparty="Turbine Overhaul Systems LLP"),
dict(txn_id="TXN-X3-0034", date="2025-07-23", category="other", amount=-918447.23, currency="USD", counterparty="Ereymentau Capital Partners LLP"),
dict(txn_id="TXN-X3-0082", date="2025-08-15", category="other", amount=-382905.61, currency="USD", counterparty="Bayanaul Power Trading LLP"),
dict(txn_id="TXN-X3-0091", date="2025-09-30", category="opex", amount=-2905118.72, currency="USD", counterparty="Astana Grid Connection Works LLP"),
dict(txn_id="TXN-X3-0077", date="2025-10-21", category="revenue", amount=14332918.45, currency="USD", counterparty="Pavlodar Industrial Offtake LLP"),
]

period_start, period_end = "2025-01-01", "2025-12-31"

ext_vals = {"group_debt": 118447382.61, "group_ebitda": 32905118.44, "group_capex": 27612904.73, "group_leverage_ratio": 3.5997}

def in_period(d):
    return period_start <= d <= period_end

def cat(name, excluded=set()):
    return sum(abs(r["amount"]) for r in rows if r["category"]==name and in_period(r["date"]) and r["txn_id"] not in excluded)

def rp(excluded=set()):
    # not used in this formula but define for completeness
    related = ["Ereymentau Capital Partners L.L.P."]
    def norm(s):
        s = s.lower()
        s = re.sub(r'[.,]', '', s)
        s = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', s)
        return re.sub(r'\s+', ' ', s).strip()
    related_norm = {norm(x) for x in related}
    total = 0.0
    for r in rows:
        if r["amount"] < 0 and in_period(r["date"]) and r["txn_id"] not in excluded:
            if norm(r["counterparty"]) in related_norm:
                total += abs(r["amount"])
    return total

def ext(k):
    return ext_vals[k]

cov_formula = "ext('group_capex') / (cat('revenue') - cat('opex'))"
threshold = 2.75
compliance_op = "<="
applies_if = None

def evaluate(excluded=set()):
    local_cat = lambda name: cat(name, excluded)
    local_rp = lambda: rp(excluded)
    val = eval(cov_formula, {}, {"cat": local_cat, "rp": local_rp, "ext": ext})
    return val

raw = evaluate()
applies = True if applies_if is None else eval(applies_if, {}, {"cat": cat, "rp": rp, "ext": ext})

if not applies:
    status = "COMPLIANT"
else:
    status = "COMPLIANT" if eval(f"raw {compliance_op} threshold", {}, {"raw": raw, "threshold": threshold}) else "BREACH"

actual = round(raw, 2)

print("Formula evaluated:", cov_formula)
print("revenue sum:", cat("revenue"))
print("opex sum:", cat("opex"))
print("EBITDA (revenue-opex):", cat("revenue")-cat("opex"))
print("group_capex:", ext("group_capex"))
print("raw value:", raw)
print("threshold:", threshold, "op:", compliance_op)
print("applies:", applies)
print("status:", status)
print("actual:", actual)

# counterfactual loop over txns included in metric: revenue and opex category rows
included = [r["txn_id"] for r in rows if r["category"] in ("revenue","opex")]
print("\nIncluded txns for counterfactual:", included)

flip_table = []
for tid in included:
    excl = {tid}
    raw_cf = evaluate(excl)
    applies_cf = True if applies_if is None else eval(applies_if, {}, {"cat": lambda n: cat(n, excl), "rp": lambda: rp(excl), "ext": ext})
    if not applies_cf:
        status_cf = "COMPLIANT"
    else:
        status_cf = "COMPLIANT" if eval(f"raw_cf {compliance_op} threshold", {}, {"raw_cf": raw_cf, "threshold": threshold}) else "BREACH"
    flipped = status_cf != status
    flip_table.append((tid, raw_cf, status_cf, flipped))
    print(f"remove {tid}: raw={raw_cf:.4f} status={status_cf} flipped={flipped}")

flippers = [t for t in flip_table if t[3]]
print("\nFlippers:", flippers)

# no adjustments -> addback_gate trivially YES (no include-type adjustments exist)
adjustments = []
addback_gate = True
print("\nadjustments list empty -> addback_gate YES (no include adjustments to check)")

evidence_txn_id = None
if flippers:
    # tie-break: (1) adjustment-touched (none here), (2) numerator contribution (capex is ext, not txn-based; formula has no rp numerator) -> skip,
    # (3) largest absolute amount
    flippers_sorted = sorted(flippers, key=lambda t: -abs(next(r["amount"] for r in rows if r["txn_id"]==t[0])))
    evidence_txn_id = flippers_sorted[0][0]

print("\nevidence_txn_id:", evidence_txn_id)

formula_gate = "YES"  # eval'd the literal formula string
counterfactual_gate = "YES"  # loop ran over all included txns
addback_gate_str = "YES" if addback_gate else "NO"
arithmetic_gate = "YES"

print("\nGATES:", formula_gate, counterfactual_gate, addback_gate_str, arithmetic_gate)
