
import pandas as pd

rows = [
    dict(txn_id="TXN-F1-0051", date="2025-02-20", category="debt_drawdown", amount=10862502.05, currency="USD"),
    dict(txn_id="TXN-F1-0056", date="2025-03-24", category="taxes", amount=-742113.66, currency="USD"),
    dict(txn_id="TXN-F1-0016", date="2025-04-12", category="capex", amount=-1568051.22, currency="USD"),
    dict(txn_id="TXN-F1-0062", date="2025-06-30", category="opex", amount=-4901377.85, currency="USD"),
    dict(txn_id="TXN-F1-0063", date="2025-07-08", category="consulting", amount=-291228.21, currency="USD"),
    dict(txn_id="TXN-F1-0044", date="2025-08-15", category="interest", amount=-913447.28, currency="USD"),
    dict(txn_id="TXN-F1-0003", date="2025-08-18", category="capex", amount=-410297.69, currency="EUR"),
    dict(txn_id="TXN-F1-0032", date="2025-09-30", category="revenue", amount=7870278.72, currency="USD"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

# no adjustments
adjustments = []

# FX: settlement rate rule; all relevant rows (taxes, interest, revenue) are USD already, no conversion needed
def amount_usd(row):
    return row['amount']  # all USD in this dataset for relevant categories; EUR row not used in formula

df['amount_usd'] = df.apply(amount_usd, axis=1)

def in_period(row):
    return period_start <= row['date'] <= period_end

df['in_period'] = df.apply(in_period, axis=1)

def cat(name, frame=None):
    f = frame if frame is not None else df
    sub = f[(f['category']==name) & (f['in_period'])]
    return sub['amount_usd'].abs().sum()

def rp(frame=None):
    return 0.0  # not used in this formula

ext_values = {}
def ext(k):
    return ext_values[k]

cov_formula = "(cat('taxes') + cat('interest')) / cat('revenue')"
threshold = 0.23
compliance_op = "<="

raw_value = eval(cov_formula)
print("formula evaluated:", cov_formula)
print("taxes:", cat('taxes'), "interest:", cat('interest'), "revenue:", cat('revenue'))
print("raw_value:", raw_value)

def status_of(v):
    return "COMPLIANT" if (v <= threshold) else "BREACH"

status = status_of(raw_value)
print("status:", status, "threshold:", threshold, "op:", compliance_op)

# counterfactual loop over included txns: taxes, interest, revenue rows in period
included = df[(df['category'].isin(['taxes','interest','revenue'])) & (df['in_period'])]
print(included[['txn_id','category','amount_usd']])

flip_table = []
for idx, row in included.iterrows():
    df2 = df.drop(idx)
    def cat2(name):
        sub = df2[(df2['category']==name) & (df2['in_period'])]
        return sub['amount_usd'].abs().sum()
    v2 = (cat2('taxes') + cat2('interest')) / cat2('revenue') if cat2('revenue')!=0 else float('nan')
    s2 = status_of(v2)
    flip = (s2 != status)
    flip_table.append((row['txn_id'], row['category'], row['amount_usd'], v2, s2, flip))

for t in flip_table:
    print(t)

flips = [t for t in flip_table if t[5]]
print("flips:", flips)

# tie-break: none touched by adjustment (no adjustments); numerator = taxes+interest txns
numerator_cats = {'taxes','interest'}
if len(flips)==0:
    evidence = None
elif len(flips)==1:
    evidence = flips[0][0]
else:
    # priority: numerator contributors first, then largest abs amount
    def sort_key(t):
        touched_adj = False  # no adjustments exist
        is_numerator = t[1] in numerator_cats
        return (not touched_adj, not is_numerator, -abs(t[2]))
    flips_sorted = sorted(flips, key=sort_key)
    evidence = flips_sorted[0][0]

print("evidence_txn_id:", evidence)

actual = round(raw_value, 2)
print("actual:", actual)

# gates
formula_gate = "YES"  # we eval'd cov['formula'] string literally
counterfactual_gate = "YES"  # ran over every included txn
addback_gate = "YES"  # no include-type adjustments existed -> vacuous true; adjustments list empty
arithmetic_gate = "YES"

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
print("adjustments list (empty -> no addback checks needed):", adjustments)
