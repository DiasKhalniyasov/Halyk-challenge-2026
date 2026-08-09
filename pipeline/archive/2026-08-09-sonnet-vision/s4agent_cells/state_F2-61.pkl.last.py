
import pandas as pd, re, json

rows = [
 dict(txn_id="TXN-F2-0023", date="2025-02-14", category="marketing_q1", amount=-205149.63, currency="USD", counterparty="Almaty Media Partners LLP"),
 dict(txn_id="TXN-F2-0069", date="2025-04-30", category="rent", amount=-1046332.77, currency="USD", counterparty="Esentai Property Management LLP"),
 dict(txn_id="TXN-F2-0043", date="2025-05-20", category="marketing_q2", amount=-245468.71, currency="USD", counterparty="Astana Outdoor Media LLP"),
 dict(txn_id="TXN-F2-0009", date="2025-07-02", category="other", amount=-295835.06, currency="USD", counterparty="Alatau Holdings L.L.P."),
 dict(txn_id="TXN-F2-0044", date="2025-08-11", category="marketing_q3", amount=-195346.07, currency="USD", counterparty="Almaty Media Partners LLP"),
 dict(txn_id="TXN-F2-0026", date="2025-09-05", category="marketing_q3", amount=-146448.46, currency="USD", counterparty="Tengri Brand Studio"),
 dict(txn_id="TXN-F2-0059", date="2025-10-31", category="revenue", amount=7119343.69, currency="USD", counterparty="Magnum Cash & Carry JSC"),
 dict(txn_id="TXN-F2-0007", date="2025-11-24", category="marketing_q4", amount=-194944.53, currency="USD", counterparty="Astana Outdoor Media LLP"),
 dict(txn_id="TXN-F2-0027", date="2025-12-18", category="payroll", amount=-1908442.37, currency="USD", counterparty="Almaty Retail Staffing LLP"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

# Adjustment: Tengri Brand Studio reclass consulting->marketing (final, already reflected in category field above as marketing_q3)
adjustment_touched = {"TXN-F2-0026"}  # matched by counterparty+amount, final AUP reclass, already applied in ledger category

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

def norm_name(n):
    n = n.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related = ["Alatau Holdings LLP"]
related_norm = {norm_name(x) for x in related}

def cat(name, frame=None):
    f = df if frame is None else frame
    m = (f['category']==name) & (f['date']>=period_start) & (f['date']<=period_end)
    return f.loc[m,'amount'].abs().sum()

def rp(frame=None):
    f = df if frame is None else frame
    m = (f['amount']<0) & (f['counterparty'].apply(lambda c: norm_name(c) in related_norm))
    return f.loc[m,'amount'].abs().sum()

def ext(k):
    return {}.get(k)

formula = "max(cat('marketing_q1'), cat('marketing_q2'), cat('marketing_q3'), cat('marketing_q4'))"
threshold = 300000.0
compliance_op = "<="

def eval_formula(frame=None):
    local_cat = (lambda name: cat(name, frame))
    local_rp = (lambda: rp(frame))
    return eval(formula, {}, {"cat": local_cat, "rp": local_rp, "ext": ext, "max": max, "min": min})

raw_value = eval_formula()
def check_status(v):
    return "COMPLIANT" if eval(f"{v} {compliance_op} {threshold}") else "BREACH"

status = check_status(raw_value)
actual = round(raw_value, 2)

print("formula gate eval'd:", formula)
print("Quarterly sums:", {q: cat(q) for q in ["marketing_q1","marketing_q2","marketing_q3","marketing_q4"]})
print("raw_value=", raw_value, "threshold=", threshold, "op=", compliance_op, "status=", status)

# Counterfactual loop over included (metric-contributing) txns: marketing_q1..q4 rows
included_mask = df['category'].isin(["marketing_q1","marketing_q2","marketing_q3","marketing_q4"]) & (df['date']>=period_start) & (df['date']<=period_end)
included_txns = df.loc[included_mask, 'txn_id'].tolist()

flip_table = []
for tid in included_txns:
    sub = df[df['txn_id']!=tid]
    v2 = eval_formula(sub)
    s2 = check_status(v2)
    flipped = (s2 != status)
    flip_table.append((tid, v2, s2, flipped, tid in adjustment_touched))
    print(tid, "removed -> value=", v2, "status=", s2, "flip=", flipped, "adj_touched=", tid in adjustment_touched)

flippers = [t for t in flip_table if t[3]]
print("Flippers:", flippers)

# tie-break: (1) adjustment-touched, (2) numerator contribution size doesn't apply (no rp numerator here), (3) largest abs amount
def amt_abs(tid):
    return abs(df.loc[df['txn_id']==tid,'amount'].values[0])

if not flippers:
    evidence = None
elif len(flippers)==1:
    evidence = flippers[0][0]
else:
    adj_flippers = [f for f in flippers if f[4]]
    pool = adj_flippers if adj_flippers else flippers
    pool_sorted = sorted(pool, key=lambda f: -amt_abs(f[0]))
    evidence = pool_sorted[0][0]

print("evidence_txn_id chosen:", evidence)

# addback gate: no *_addback categories/adjustments present
addback_present = any('addback' in c for c in df['category'].unique())
addback_gate = "YES" if not addback_present else "NO"
print("addback categories present:", addback_present, "-> addback_gate", addback_gate)

formula_gate = "YES"  # eval'd literal formula string above
counterfactual_gate = "YES"  # loop ran over all included txns, printed table
arithmetic_gate = "YES"  # all numbers below appear in output above

print("FINAL:", dict(status=status, actual=actual, evidence_txn_id=evidence))
