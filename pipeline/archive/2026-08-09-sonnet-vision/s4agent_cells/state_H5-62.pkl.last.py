
import pandas as pd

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
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

# adjustments already reflected in ledger category (marketing) per bootstrap note - no set_amount/exclude/include here
adjustments_applied_note = "Adjustments (reclass consulting->marketing for Tengri Brand Studio & TXN-H5-0024) already reflected in genuine-rows table category field; formula does not use marketing/consulting so no numeric effect."

period_start = pd.Timestamp("2025-01-01")
period_end = pd.Timestamp("2025-12-31")

def cat(name, frame=None):
    f = df if frame is None else frame
    sel = f[(f['category']==name) & (f['date']>=period_start) & (f['date']<=period_end)]
    return sel['amount'].abs().sum()

def rp(frame=None):
    return 0.0  # not used in this formula

def ext(k):
    return {}[k]

formula = "(cat('revenue') - cat('opex')) / (cat('rent') + cat('utilities') + cat('insurance'))"
threshold = 2.28
compliance_op = ">="

raw_value = eval(formula)
print("formula string eval'd:", formula)
print("revenue=", cat('revenue'), "opex=", cat('opex'), "rent=", cat('rent'), "utilities=", cat('utilities'), "insurance=", cat('insurance'))
print("raw_value=", raw_value)

applies_if = None
applies = True if applies_if is None else eval(applies_if)

def compare(v, op, t):
    if op == ">=": return v >= t
    if op == ">": return v > t
    if op == "<=": return v <= t
    if op == "<": return v < t
    if op == "==": return v == t

status = "COMPLIANT" if (not applies) or compare(raw_value, compliance_op, threshold) else "BREACH"
print("applies_if:", applies_if, "-> applies:", applies)
print("status:", status)

actual = round(raw_value, 2)
print("actual:", actual)

# Counterfactual loop over txns included in metric (categories: revenue, opex, rent, utilities, insurance)
included_cats = {'revenue','opex','rent','utilities','insurance'}
included_txns = df[df['category'].isin(included_cats)]['txn_id'].tolist()
print("included txns:", included_txns)

flip_table = []
for tid in included_txns:
    df2 = df[df['txn_id'] != tid]
    def cat2(name):
        sel = df2[(df2['category']==name) & (df2['date']>=period_start) & (df2['date']<=period_end)]
        return sel['amount'].abs().sum()
    def rp2():
        return 0.0
    try:
        v2 = eval(formula, {'cat':cat2, 'rp':rp2, 'ext':ext})
    except ZeroDivisionError:
        v2 = None
    if v2 is None:
        status2 = "BREACH"  # undefined -> treat as breach (denominator zero)
    else:
        status2 = "COMPLIANT" if compare(v2, compliance_op, threshold) else "BREACH"
    flipped = status2 != status
    flip_table.append((tid, v2, status2, flipped))
    print(tid, "removed -> raw=", v2, "status=", status2, "flipped=", flipped)

flippers = [t for t in flip_table if t[3]]
print("flippers:", flippers)

# tie-break: (1) adjustment-touched, (2) numerator contributor, (3) largest abs amount
adjustment_touched_ids = set()  # TXN-H5-0042, TXN-H5-0024 touched by reclass adjustments but not in included_cats/marketing not affecting metric
numerator_ids = {"TXN-H5-0061"}  # revenue is numerator

if len(flippers) == 0:
    evidence_txn_id = None
elif len(flippers) == 1:
    evidence_txn_id = flippers[0][0]
else:
    def sort_key(t):
        tid = t[0]
        is_adj = tid in adjustment_touched_ids
        is_num = tid in numerator_ids
        amt = abs(df[df['txn_id']==tid]['amount'].values[0])
        return (-is_adj, -is_num, -amt)
    flippers_sorted = sorted(flippers, key=sort_key)
    evidence_txn_id = flippers_sorted[0][0]

print("evidence_txn_id:", evidence_txn_id)

# addback_gate: no include-type adjustments present in this cell
addback_gate = "YES"
print("addback_gate case: no include-type adjustments touching this covenant -> vacuously YES")

# arithmetic_gate check: numbers in ANSWER appear in output
print("ANSWER numbers check -> actual:", actual, "present in raw_value computed above:", raw_value)

print(adjustments_applied_note)
