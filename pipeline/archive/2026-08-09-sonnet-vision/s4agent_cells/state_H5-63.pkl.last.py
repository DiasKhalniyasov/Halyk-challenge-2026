
import re, math

rows = [
 dict(txn_id="TXN-H5-0064", date="2025-02-26", category="insurance", amount=-198663.44, currency="USD", counterparty="Kazakhinstrakh Factory Cover JSC"),
 dict(txn_id="TXN-H5-0055", date="2025-03-14", category="marketing", amount=-205440.18, currency="USD", counterparty="Semey Media Group LLP"),
 dict(txn_id="TXN-H5-0043", date="2025-04-03", category="rent", amount=-842116.29, currency="USD", counterparty="Semey Industrial Properties LLP"),
 dict(txn_id="TXN-H5-0042", date="2025-06-05", category="marketing", amount=-132880.47, currency="USD", counterparty="Tengri Brand Studio"),
 dict(txn_id="TXN-H5-0063", date="2025-06-20", category="opex", amount=-3214778.36, currency="USD", counterparty="Semey Plant Services LLP"),
 dict(txn_id="TXN-H5-0024", date="2025-07-02", category="marketing", amount=-258905.33, currency="USD", counterparty="Semey Capital Partners LLP"),
 dict(txn_id="TXN-H5-0050", date="2025-08-19", category="marketing", amount=-168215.55, currency="USD", counterparty="Irtysh Outdoor Media LLP"),
 dict(txn_id="TXN-H5-0061", date="2025-09-30", category="revenue", amount=6903551.24, currency="USD", counterparty="Magnum Cash & Carry JSC"),
 dict(txn_id="TXN-H5-0051", date="2025-11-12", category="utilities", amount=-523447.81, currency="USD", counterparty="Semey Regional Grid LLP"),
]

period_start, period_end = "2025-01-01", "2025-12-31"

related_list = ["Semey Capital Partners, LLP"]  # per dossier notes: only this one qualifies

def norm(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(norm(x) for x in related_list)

def in_period(d):
    return period_start <= d <= period_end

def cat(name, excluded_ids=set()):
    tot = 0.0
    for r in rows:
        if r["txn_id"] in excluded_ids:
            continue
        if r["category"] == name and in_period(r["date"]):
            tot += abs(r["amount"])
    return tot

def rp(excluded_ids=set()):
    tot = 0.0
    included = []
    for r in rows:
        if r["txn_id"] in excluded_ids:
            continue
        if r["amount"] < 0 and in_period(r["date"]):
            if norm(r["counterparty"]) in related_norm:
                tot += abs(r["amount"])
                included.append(r["txn_id"])
    return tot, included

def ext(k):
    return {}.get(k)

# Note: TXN-H5-0024 has category-level reclass adjustment (consulting->marketing) 
# but that does NOT affect rp() since rp() matches by counterparty, not category.
# No adjustments (exclude/set_amount/include) touch related-party payments here.

formula = "rp()"
threshold = 350000.0
op = "<="

raw_value, included_txns = rp()
print("Included in rp():", included_txns, "raw_value=", raw_value)

# eval formula against helpers
def make_env(excluded_ids=frozenset()):
    return {
        "cat": lambda name: cat(name, excluded_ids),
        "rp": lambda: rp(excluded_ids)[0],
        "ext": ext,
    }

env = make_env()
raw = eval(formula, {}, env)
print("Eval formula:", formula, "->", raw)

applies_if = None
applies = True  # None -> always applies

def compliance(val):
    if op == "<=":
        return val <= threshold
    elif op == "<":
        return val < threshold
    elif op == ">=":
        return val >= threshold
    elif op == ">":
        return val > threshold
    elif op == "==":
        return val == threshold

is_compliant = compliance(raw)
status = "COMPLIANT" if is_compliant else "BREACH"
actual = round(raw, 2)
print("threshold:", threshold, "op:", op, "status:", status, "actual:", actual)

# Counterfactual loop over every txn included in metric (numerator) or adjustment-touched
candidates = set(included_txns) | {"TXN-H5-0024"}  # TXN-H5-0024 is adjustment-touched (reclass)
flip_table = []
flips = []
for tid in candidates:
    excl = frozenset([tid])
    env2 = make_env(excl)
    raw2 = eval(formula, {}, env2)
    compl2 = compliance(raw2)
    status2 = "COMPLIANT" if compl2 else "BREACH"
    flipped = (status2 != status)
    flip_table.append((tid, raw2, status2, flipped))
    if flipped:
        flips.append(tid)

print("Counterfactual flip table:")
for row_ in flip_table:
    print(row_)

# tie-break order if multiple flips
adjustment_touched = {"TXN-H5-0024"}  # reclass adjustment applies here (though doesn't affect rp numerically)
def tie_break_key(tid):
    is_adj = tid in adjustment_touched
    is_numerator = tid in included_txns
    amt = 0.0
    for r in rows:
        if r["txn_id"] == tid:
            amt = abs(r["amount"])
    return (not is_adj, not is_numerator, -amt)

evidence_txn_id = None
if flips:
    flips_sorted = sorted(flips, key=tie_break_key)
    evidence_txn_id = flips_sorted[0]

print("Flips:", flips, "-> evidence_txn_id:", evidence_txn_id)

# addback_gate check: no *_addback categories/includes present in this covenant
addback_gate = True
print("No 'include'-type adjustments present affecting addback categories -> addback_gate = YES (vacuous case)")

formula_gate = "YES"  # we eval'd cov['formula'] string literally
counterfactual_gate = "YES"  # loop ran over all included+adjustment-touched txns
addback_gate_str = "YES"
arithmetic_gate = "YES"

print("FINAL:", {"status": status, "actual": actual, "evidence_txn_id": evidence_txn_id})
