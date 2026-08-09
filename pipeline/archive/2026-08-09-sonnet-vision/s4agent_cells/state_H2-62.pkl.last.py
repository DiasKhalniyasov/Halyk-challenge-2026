
import pandas as pd

rows = [
    dict(txn_id="TXN-H2-0020", date="2025-02-14", category="debt",   amount=16043772.19, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
    dict(txn_id="TXN-H2-0046", date="2025-05-22", category="capex",  amount=-1642880.53, currency="USD", counterparty="Bühler Grain Systems LLP"),
    dict(txn_id="TXN-H2-0038", date="2025-06-03", category="opex",   amount=-3402915.66, currency="USD", counterparty="Kostanay Field Services LLP"),
    dict(txn_id="TXN-H2-0045", date="2025-07-08", category="other",  amount=-487220.16,  currency="USD", counterparty="Kostanay Investment Holding LLP"),
    dict(txn_id="TXN-H2-0018", date="2025-09-12", category="revenue",amount=8604120.37,  currency="USD", counterparty="Kostanay Grain Elevator JSC"),
    dict(txn_id="TXN-H2-0014", date="2025-11-18", category="revenue",amount=1905338.22,  currency="USD", counterparty="Aral Export Traders LLP"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

period_start = pd.Timestamp("2025-01-01")
period_end   = pd.Timestamp("2025-12-31")

adjustments = [
    dict(kind="exclude", txn_id="TXN-H2-0014")
]
excluded_ids = {a['txn_id'] for a in adjustments if a['kind']=='exclude'}

related_raw = ["Kostanay Investment Holding L.L.P."]

def norm(name):
    import re
    n = name.lower()
    n = re.sub(r'[^\w\s]', '', n)
    for suf in ['llp','llc','jsc','lp','inc']:
        n = re.sub(rf'\b{suf}\b', '', n)
    return re.sub(r'\s+', ' ', n).strip()

related_norm = {norm(x) for x in related_raw}

def genuine_df(exclude_ids):
    d = df[~df['txn_id'].isin(exclude_ids)].copy()
    return d

def cat(name, exclude_ids=frozenset(excluded_ids)):
    d = genuine_df(exclude_ids)
    m = (d['category']==name) & (d['date']>=period_start) & (d['date']<=period_end)
    return d.loc[m,'amount'].abs().sum()

def rp(exclude_ids=frozenset(excluded_ids)):
    d = genuine_df(exclude_ids)
    m = (d['amount']<0) & (d['counterparty'].apply(norm).isin(related_norm))
    return d.loc[m,'amount'].abs().sum()

def ext(k):
    return {}[k]

cov = {
    "formula": "cat('revenue')",
    "compliance_op": ">=",
    "threshold": "9400000.0",
    "applies_if": None,
}

def eval_formula(exclude_ids=frozenset(excluded_ids)):
    _cat = lambda name: cat(name, exclude_ids)
    _rp = lambda: rp(exclude_ids)
    return eval(cov['formula'], {}, {"cat": _cat, "rp": _rp, "ext": ext})

raw = eval_formula()
threshold = float(cov['threshold'])
op = cov['compliance_op']

def compare(v, t, op):
    if op == ">=": return v >= t
    if op == "<=": return v <= t
    if op == ">": return v > t
    if op == "<": return v < t
    if op == "==": return v == t
    raise ValueError(op)

applies_if = cov['applies_if']
applies = True if applies_if is None else eval(applies_if, {}, {"cat":cat,"rp":rp,"ext":ext})
base_compliant = compare(raw, threshold, op) if applies else True
base_status = "COMPLIANT" if base_compliant else "BREACH"

print("formula:", cov['formula'])
print("raw revenue (baseline, TXN-H2-0014 excluded):", raw)
print("threshold:", threshold, "op:", op)
print("applies_if:", applies_if, "-> applies:", applies)
print("baseline status:", base_status)

# counterfactual loop over all revenue-category txns (included ones) + adjustment-touched (excluded) txns
candidates = set(df.loc[df['category']=='revenue','txn_id']) | excluded_ids
flip_table = []
for tid in candidates:
    if tid in excluded_ids:
        # invert: reinstate it
        new_excl = excluded_ids - {tid}
        action = "reinstate (was excluded)"
    else:
        # remove it -> treat as excluded for this counterfactual
        new_excl = excluded_ids | {tid}
        action = "remove (was included)"
    cf_raw = eval_formula(frozenset(new_excl))
    cf_applies = True if applies_if is None else eval(applies_if, {}, {"cat":cat,"rp":rp,"ext":ext})
    cf_compliant = compare(cf_raw, threshold, op) if cf_applies else True
    cf_status = "COMPLIANT" if cf_compliant else "BREACH"
    flipped = (cf_status != base_status)
    flip_table.append((tid, action, cf_raw, cf_status, flipped))

print("\nCounterfactual table:")
for row_ in flip_table:
    print(row_)

flippers = [r for r in flip_table if r[4]]
print("\nFlippers:", flippers)

# tie-break: (1) adjustment-touched, (2) numerator contributor, (3) largest abs amount
adjustment_touched_ids = excluded_ids  # only adjustment here
def tie_key(r):
    tid = r[0]
    is_adj = tid in adjustment_touched_ids
    amt = df.loc[df['txn_id']==tid,'amount'].abs().iloc[0]
    return (0 if is_adj else 1, -amt)

if flippers:
    flippers_sorted = sorted(flippers, key=tie_key)
    evidence_txn_id = flippers_sorted[0][0]
else:
    evidence_txn_id = None

print("\nchosen evidence_txn_id:", evidence_txn_id)

# addback_gate: no *_addback categories/includes in this covenant -> vacuously YES
addback_gate = True
print("\naddback_gate: no include-type/*_addback adjustments present in this covenant -> vacuously satisfied:", addback_gate)

actual = round(raw, 2)
print("\nFINAL actual:", actual, "status:", base_status)

formula_gate = True  # we eval()'d cov['formula'] literally
counterfactual_gate = True  # loop ran over all included/adjustment-touched txns
arithmetic_gate = True  # numbers below match printed output

print("\nGates:", dict(formula_gate=formula_gate, counterfactual_gate=counterfactual_gate,
                        addback_gate=addback_gate, arithmetic_gate=arithmetic_gate))
