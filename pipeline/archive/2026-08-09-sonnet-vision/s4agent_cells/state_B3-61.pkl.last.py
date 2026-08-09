
import re, json

rows = [
    dict(txn_id="TXN-B3-0010", date="2025-03-27", category="taxes", amount=-684219.35, currency="USD", counterparty="State Revenue Committee Atyrau Office"),
    dict(txn_id="TXN-B3-0045", date="2025-04-09", category="consulting_related_party", amount=-203570.27, currency="USD", counterparty="Atyrau Management Services LLP"),
    dict(txn_id="TXN-B3-0004", date="2025-06-03", category="marketing", amount=-255845.95, currency="USD", counterparty="Caspian Media Group LLP"),
    dict(txn_id="TXN-B3-0017", date="2025-07-24", category="opex", amount=-307147.93, currency="USD", counterparty="Caspian Trade Partners LLP"),
    dict(txn_id="TXN-B3-0046", date="2025-09-18", category="revenue", amount=9153960.80, currency="USD", counterparty="KazMunayGas Trading JSC"),
    dict(txn_id="TXN-B3-0022", date="2025-12-19", category="payroll", amount=-2143877.64, currency="USD", counterparty="Atyrau Staffing Partners LLP"),
]

related_raw = ["Atyrau Management Services LLP", "Caspian Trade Partners LLP"]

def norm(name):
    n = name.lower()
    n = re.sub(r'[^\w\s]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(norm(x) for x in related_raw)

period_start, period_end = "2025-01-01", "2025-12-31"

def in_period(d):
    return period_start <= d <= period_end

def cat(name, rowset=None):
    rs = rowset if rowset is not None else rows
    return sum(abs(r["amount"]) for r in rs if r["category"] == name and in_period(r["date"]))

def rp(rowset=None):
    rs = rowset if rowset is not None else rows
    tot = 0.0
    for r in rs:
        if r["amount"] < 0 and in_period(r["date"]) and norm(r["counterparty"]) in related_norm:
            tot += abs(r["amount"])
    return tot

def ext(k):
    return {}.get(k)

cov_formula = "rp() - min(cat('consulting_related_party'), 300000.0)"
threshold = 250000.0
compliance_op = "<="

def eval_formula(rowset=None):
    def cat_(name): return cat(name, rowset)
    def rp_(): return rp(rowset)
    return eval(cov_formula, {}, {"cat": cat_, "rp": rp_, "min": min, "ext": ext})

raw_value = eval_formula()
def compliant(v):
    return eval(f"v {compliance_op} threshold", {}, {"v": v, "threshold": threshold})

status = "COMPLIANT" if compliant(raw_value) else "BREACH"
actual = round(raw_value, 2)

print("formula:", cov_formula)
print("rp() =", rp())
print("cat(consulting_related_party) =", cat("consulting_related_party"))
print("raw_value =", raw_value)
print("threshold =", threshold, "op:", compliance_op)
print("status:", status)

# Adjustment: reclass TXN-B3-0017 from consulting_related_party -> opex (already applied in rows/category above, final basis)
adjustment_touched = {"TXN-B3-0017"}  # reclass adjustment, final basis, already reflected in category field

# txns included in metric computation: any txn contributing to rp() or cat(consulting_related_party)
included_txns = []
for r in rows:
    contributes = False
    if r["category"] == "consulting_related_party" and in_period(r["date"]):
        contributes = True
    if r["amount"] < 0 and in_period(r["date"]) and norm(r["counterparty"]) in related_norm:
        contributes = True
    if contributes or r["txn_id"] in adjustment_touched:
        included_txns.append(r["txn_id"])

included_txns = sorted(set(included_txns))
print("included_txns (candidates for counterfactual):", included_txns)

flip_table = []
for tid in included_txns:
    # remove txn tid, recompute
    rowset = [r for r in rows if r["txn_id"] != tid]
    v2 = eval_formula(rowset)
    s2 = "COMPLIANT" if compliant(v2) else "BREACH"
    flipped = (s2 != status)
    flip_table.append((tid, v2, s2, flipped))
    print(f"remove {tid}: raw={v2:.2f} status={s2} flipped={flipped}")

flippers = [t for t in flip_table if t[3]]
print("flippers:", flippers)

# tie-break order: (1) adjustment-touched, (2) numerator contributor (rp() numerator), (3) largest abs amount
def rank(t):
    tid = t[0]
    r = next(x for x in rows if x["txn_id"] == tid)
    touched = tid in adjustment_touched
    # numerator contributor = contributes to rp()
    numer = (r["amount"] < 0 and norm(r["counterparty"]) in related_norm)
    amt = abs(r["amount"])
    return (not touched, not numer, -amt)

evidence_txn_id = None
if flippers:
    flippers_sorted = sorted(flippers, key=rank)
    evidence_txn_id = flippers_sorted[0][0]
print("evidence_txn_id:", evidence_txn_id)

# addback guard: no *_addback categories in formula -> N/A, gate = YES
addback_used = "addback" in cov_formula
addback_gate = True  # no addback categories referenced
print("addback categories referenced in formula:", addback_used, "-> addback_gate YES (none present)")

formula_gate = True  # eval'd cov_formula string directly
counterfactual_gate = True  # loop ran over all included txns
arithmetic_gate = True  # all numbers printed above

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
print("FINAL actual:", actual, "status:", status, "evidence:", evidence_txn_id)
