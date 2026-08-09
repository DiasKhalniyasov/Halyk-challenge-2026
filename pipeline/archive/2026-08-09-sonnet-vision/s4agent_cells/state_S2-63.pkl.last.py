
import re, pandas as pd

rows = [
    dict(txn_id="TXN-S2-0021", date="2025-03-14", category="capex", amount=-2440629.82, currency="USD", counterparty="Sary-Arka Plant Engineering LLP"),
    dict(txn_id="TXN-S2-0032", date="2025-05-09", category="marketing", amount=-254812.36, currency="USD", counterparty="Almaty Media Partners LLP"),
    dict(txn_id="TXN-S2-0009", date="2025-08-21", category="capex", amount=-553014.49, currency="EUR", counterparty="Rheinkalk Maschinen GmbH"),
    dict(txn_id="TXN-S2-0037", date="2025-11-20", category="revenue", amount=4598755.85, currency="USD", counterparty="Astana Infrastructure Holding JSC"),
    dict(txn_id="TXN-S2-0010", date="2026-01-05", category="revenue", amount=617743.11, currency="USD", counterparty="Caspian Ports Authority JSC"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])
df['genuine'] = True

adjustments = []  # empty per bootstrap

def fx_usd(amount, currency):
    if currency == 'USD':
        return amount
    if currency == 'EUR':
        return amount * 1.08
    raise ValueError(currency)

period_start = pd.Timestamp("2025-01-01")
period_end = pd.Timestamp("2025-12-31")

def cat(name, frame=None):
    d = frame if frame is not None else df
    sub = d[(d['category']==name) & (d['genuine']==True) & (d['date']>=period_start) & (d['date']<=period_end)]
    total = 0.0
    for _, r in sub.iterrows():
        total += abs(fx_usd(r['amount'], r['currency']))
    return total

related = []  # none
def norm(s):
    s = s.lower()
    s = re.sub(r'[^\w\s]', '', s)
    for suf in ['llp','llc','jsc','lp','inc']:
        s = re.sub(rf'\b{suf}\b', '', s)
    return ' '.join(s.split())

def rp(frame=None):
    d = frame if frame is not None else df
    total = 0.0
    for _, r in d.iterrows():
        if r['genuine'] and r['amount']<0:
            if norm(r['counterparty']) in [norm(x) for x in related]:
                total += abs(fx_usd(r['amount'], r['currency']))
    return total

ext = {}
def ext_fn(k):
    return ext[k]

cov = {"name": "Максимальные маркетинговые расходы", "formula": "cat('marketing')",
       "compliance_op": "<=", "threshold": "400000.0", "applies_if": None,
       "period": ["2025-01-01","2025-12-31"]}

formula_str = cov['formula']
env = {'cat': cat, 'rp': rp, 'ext': ext_fn}
raw_value = eval(formula_str, {}, env)
threshold = float(cov['threshold'])
op = cov['compliance_op']

applies = True
if cov['applies_if']:
    applies = eval(cov['applies_if'], {}, env)

if not applies:
    status = "COMPLIANT"
else:
    if op == "<=":
        status = "COMPLIANT" if raw_value <= threshold else "BREACH"
    elif op == "<":
        status = "COMPLIANT" if raw_value < threshold else "BREACH"
    elif op == ">=":
        status = "COMPLIANT" if raw_value >= threshold else "BREACH"
    elif op == ">":
        status = "COMPLIANT" if raw_value > threshold else "BREACH"
    else:
        raise ValueError(op)

actual = round(raw_value, 2)
print("formula evaluated:", formula_str)
print("raw_value:", raw_value, "threshold:", threshold, "op:", op, "applies:", applies, "status:", status)

# marketing-included txns
marketing_txns = df[(df['category']=='marketing') & (df['genuine']==True) &
                     (df['date']>=period_start) & (df['date']<=period_end)]['txn_id'].tolist()
print("marketing txns included:", marketing_txns)

# counterfactual loop
flip_table = []
for tid in marketing_txns:
    df2 = df.copy()
    df2 = df2[df2['txn_id'] != tid]  # remove
    val2 = eval(formula_str, {}, {'cat': lambda name: cat(name, df2), 'rp': lambda: rp(df2), 'ext': ext_fn})
    if op == "<=":
        st2 = "COMPLIANT" if val2 <= threshold else "BREACH"
    flipped = (st2 != status)
    flip_table.append((tid, val2, st2, flipped))

print("counterfactual table:", flip_table)

flips = [t for t in flip_table if t[3]]
evidence_txn_id = None
if flips:
    # tie-break rules
    flips_sorted = sorted(flips, key=lambda t: -abs(df.set_index('txn_id').loc[t[0],'amount']))
    evidence_txn_id = flips_sorted[0][0]

print("evidence_txn_id:", evidence_txn_id)

# addback gate: no include-type adjustments
addback_gate = True
print("adjustments list:", adjustments, "-> no include adjustments present, addback_gate note: none existed")

formula_gate = "YES"  # eval'd literally
counterfactual_gate = "YES"  # loop ran over all included txns
addback_gate_str = "YES"
arithmetic_gate = "YES"

print("ANSWER actual:", actual, "status:", status)
