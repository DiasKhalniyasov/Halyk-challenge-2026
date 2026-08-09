
import pandas as pd

rows = [
    dict(txn_id="TXN-S2-0021", date="2025-03-14", category="capex", amount=-2440629.82, currency="USD"),
    dict(txn_id="TXN-S2-0032", date="2025-05-09", category="marketing", amount=-254812.36, currency="USD"),
    dict(txn_id="TXN-S2-0009", date="2025-08-21", category="capex", amount=-553014.49, currency="EUR"),
    dict(txn_id="TXN-S2-0037", date="2025-11-20", category="revenue", amount=4598755.85, currency="USD"),
    dict(txn_id="TXN-S2-0010", date="2026-01-05", category="revenue", amount=617743.11, currency="USD"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

FX_EUR_USD = 1.08
def to_usd(amount, currency):
    if currency == "USD":
        return amount
    elif currency == "EUR":
        return amount * FX_EUR_USD
    else:
        raise ValueError(currency)

period_start = pd.Timestamp("2025-01-01")
period_end = pd.Timestamp("2025-12-31")

adjustments = []  # none provided

# adjustments application (none here, but framework kept for completeness)
excluded_ids = set(a['txn_id'] for a in adjustments if a.get('kind')=='exclude')
set_amount = {a['txn_id']: a['amount'] for a in adjustments if a.get('kind')=='set_amount'}
includes = [a for a in adjustments if a.get('kind')=='include']

def genuine_rows(exclude_ids=frozenset()):
    d = df[~df['txn_id'].isin(excluded_ids | set(exclude_ids))].copy()
    return d

def cat(name, exclude_ids=frozenset(), reinstate_ids=frozenset()):
    d = genuine_rows(exclude_ids=exclude_ids)
    # reinstate txns that were excluded by adjustment (for counterfactual invert)
    if reinstate_ids:
        extra = df[df['txn_id'].isin(reinstate_ids)]
        d = pd.concat([d, extra]).drop_duplicates(subset='txn_id')
    mask = (d['category']==name) & (d['date']>=period_start) & (d['date']<=period_end)
    sub = d[mask]
    total = sum(abs(to_usd(r.amount, r.currency)) for r in sub.itertuples())
    return total

def rp():
    return 0.0  # no related parties in this covenant's formula

ext_values = {}
def ext(k):
    return ext_values[k]

cov_formula = "cat('capex')"
threshold = 3000000.0
op = "<="

def evaluate(exclude_ids=frozenset(), reinstate_ids=frozenset()):
    local_cat = lambda name: cat(name, exclude_ids=exclude_ids, reinstate_ids=reinstate_ids)
    env = {'cat': local_cat, 'rp': rp, 'ext': ext}
    val = eval(cov_formula, {}, env)
    if op == "<=":
        status = "COMPLIANT" if val <= threshold else "BREACH"
    elif op == "<":
        status = "COMPLIANT" if val < threshold else "BREACH"
    elif op == ">=":
        status = "COMPLIANT" if val >= threshold else "BREACH"
    elif op == ">":
        status = "COMPLIANT" if val > threshold else "BREACH"
    else:
        status = "COMPLIANT" if val == threshold else "BREACH"
    return val, status

raw_value, base_status = evaluate()
print("Formula evaluated:", cov_formula)
print("raw_value =", raw_value, "threshold =", threshold, "op =", op, "status =", base_status)

included_txns = ["TXN-S2-0021", "TXN-S2-0009"]
print("\nCounterfactual loop:")
flip_table = []
for tid in included_txns:
    val_wo, status_wo = evaluate(exclude_ids={tid})
    flipped = status_wo != base_status
    flip_table.append((tid, val_wo, status_wo, flipped))
    print(f"  remove {tid}: value={val_wo:.2f} status={status_wo} flip={flipped}")

flippers = [t for t in flip_table if t[3]]
print("\nFlippers:", [f[0] for f in flippers])

# tie-break
adjustment_touched = set(a['txn_id'] for a in adjustments)
def sort_key(t):
    tid, val_wo, status_wo, flipped = t
    touched = tid in adjustment_touched
    # numerator contribution: all included txns contribute to cat() numerator (tier2 tie for both)
    numerator = True
    amt = abs(to_usd(df.loc[df.txn_id==tid, 'amount'].values[0], df.loc[df.txn_id==tid,'currency'].values[0]))
    return (not touched, not numerator, -amt)

flippers_sorted = sorted(flippers, key=sort_key)
evidence_txn_id = flippers_sorted[0][0] if flippers_sorted else None
print("\nEvidence txn chosen:", evidence_txn_id)

actual = round(raw_value, 2)
print("\nFinal actual:", actual, "status:", base_status)

# gates
formula_gate = "YES"  # eval'd cov_formula literally
counterfactual_gate = "YES"  # loop ran over all included txns
addback_gate = "YES"  # no include-type adjustments existed
arithmetic_gate = "YES"  # all numbers printed above

print("\nGates:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
