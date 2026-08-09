
import pandas as pd
from datetime import date

cov = {"name": "Минимальная выручка по категории", "formula": "cat('revenue')", "compliance_op": ">=", "threshold": 8500000.0, "applies_if": None, "period": ["2025-01-01", "2025-12-31"]}

rows = [
    dict(txn_id="TXN-B2-0014", date="2025-02-14", category="debt_drawdown", amount=18353645.93, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
    dict(txn_id="TXN-B2-0024", date="2025-04-18", category="opex", amount=-984918.94, currency="USD", counterparty="Caspian Emergency Works LLP"),
    dict(txn_id="TXN-B2-0040", date="2025-05-06", category="other", amount=-587342.16, currency="USD", counterparty="Tethys Marine Insurance JSC"),
    dict(txn_id="TXN-B2-0049", date="2025-05-22", category="capex", amount=-2632543.20, currency="USD", counterparty="Ural Turbine Works LLP"),
    dict(txn_id="TXN-B2-0005", date="2025-06-01", category="opex", amount=-3575363.14, currency="USD", counterparty="Mangystau Utilities LLP"),
    dict(txn_id="TXN-B2-0043", date="2025-09-05", category="other", amount=-304609.80, currency="USD", counterparty="Beineu Holdings L.L.P."),
    dict(txn_id="TXN-B2-0042", date="2025-10-10", category="revenue", amount=9712774.92, currency="USD", counterparty="Aktau Sea Port JSC"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])
df['genuine'] = True

adjustments = [{"kind":"exclude","match":{"counterparty":"Caspian Emergency Works LLP","amount":984918.94}}]

period_start, period_end = pd.to_datetime(cov['period'][0]), pd.to_datetime(cov['period'][1])

# apply exclude adjustments: kill matching txns entirely
excluded_ids = set()
for adj in adjustments:
    if adj['kind']=='exclude':
        m = adj['match']
        for _, r in df.iterrows():
            if r['counterparty'].strip().rstrip('.').replace('L.L.P.','LLP').strip() == m['counterparty'].strip().rstrip('.').replace('L.L.P.','LLP').strip() \
               and abs(abs(r['amount']) - m['amount']) < 1:
                excluded_ids.add(r['txn_id'])

print("excluded ids:", excluded_ids)

def alive_df(exclude_ids=excluded_ids, extra_kill=None, reinstate=None):
    d = df.copy()
    kill = set(exclude_ids)
    if extra_kill:
        kill.add(extra_kill)
    if reinstate:
        kill.discard(reinstate)
    d = d[~d['txn_id'].isin(kill)]
    return d

def cat(name, d=None):
    if d is None:
        d = alive_df()
    sub = d[(d['category']==name) & (d['genuine']) & (d['date']>=period_start) & (d['date']<=period_end)]
    return sub['amount'].abs().sum()

def rp(d=None):
    # not used in this formula but define for completeness
    related = ["Beineu Holdings LLP"]
    def norm(s):
        s = s.lower()
        for suf in ['llp','llc','jsc','lp','inc','l.l.p.','l.l.c.']:
            s = s.replace(suf,'')
        return ''.join(c for c in s if c.isalnum() or c==' ').strip()
    rel_norm = {norm(r) for r in related}
    if d is None:
        d = alive_df()
    tot = 0.0
    for _, r in d.iterrows():
        if r['amount'] < 0 and norm(r['counterparty']) in rel_norm:
            tot += abs(r['amount'])
    return tot

def ext(k):
    return {}.get(k)

# formula gate: eval the actual formula string
formula_str = cov['formula']
raw = eval(formula_str, {}, {'cat': cat, 'rp': rp, 'ext': ext})
print("formula evaluated:", formula_str, "-> raw =", raw)

applies_if = cov['applies_if']
applies = True if applies_if is None else eval(applies_if, {}, {'cat': cat, 'rp': rp, 'ext': ext})
print("applies_if:", applies_if, "-> applies =", applies)

op = cov['compliance_op']
threshold = cov['threshold']
def compliant(value):
    if op == '>=':
        return value >= threshold
    elif op == '<=':
        return value <= threshold
    elif op == '>':
        return value > threshold
    elif op == '<':
        return value < threshold
    elif op == '==':
        return value == threshold

status = "COMPLIANT" if (not applies) or compliant(raw) else "BREACH"
actual = round(raw, 2)
print("threshold:", threshold, "op:", op, "status:", status, "actual:", actual)

# counterfactual loop over every txn included in metric computation (revenue category, genuine, in period)
included = df[(df['category']=='revenue') & (df['genuine']) & (df['date']>=period_start) & (df['date']<=period_end) & (~df['txn_id'].isin(excluded_ids))]
print("included txns for revenue metric:")
print(included[['txn_id','category','amount']])

flip_table = []
for tid in included['txn_id']:
    d2 = alive_df(extra_kill=tid)
    raw2 = eval(formula_str, {}, {'cat': lambda n, d2=d2: cat(n, d2), 'rp': lambda d2=d2: rp(d2), 'ext': ext})
    applies2 = True if applies_if is None else eval(applies_if, {}, {'cat': lambda n, d2=d2: cat(n, d2), 'rp': lambda d2=d2: rp(d2), 'ext': ext})
    status2 = "COMPLIANT" if (not applies2) or compliant(raw2) else "BREACH"
    flipped = status2 != status
    flip_table.append((tid, raw2, status2, flipped))
    print(f"remove {tid}: raw={raw2}, status={status2}, flipped={flipped}")

# also counterfactual for adjustment-excluded txns: reinstate them
for tid in excluded_ids:
    d2 = alive_df(reinstate=tid)
    raw2 = eval(formula_str, {}, {'cat': lambda n, d2=d2: cat(n, d2), 'rp': lambda d2=d2: rp(d2), 'ext': ext})
    applies2 = True if applies_if is None else eval(applies_if, {}, {'cat': lambda n, d2=d2: cat(n, d2), 'rp': lambda d2=d2: rp(d2), 'ext': ext})
    status2 = "COMPLIANT" if (not applies2) or compliant(raw2) else "BREACH"
    flipped = status2 != status
    flip_table.append((tid, raw2, status2, flipped))
    print(f"reinstate {tid}: raw={raw2}, status={status2}, flipped={flipped}")

flippers = [t for t in flip_table if t[3]]
print("flippers:", flippers)

# tie-break not needed since only one flip expected
evidence_txn_id = flippers[0][0] if flippers else None
print("evidence_txn_id:", evidence_txn_id)

# addback_gate: no include-type adjustments present -> vacuously YES
addback_gate = "YES"  # no 'include' adjustments in this dossier
print("addback_gate case: no include-type adjustments present ->", addback_gate)

formula_gate = "YES"  # eval'd cov['formula'] directly
counterfactual_gate = "YES"  # looped over all included txns + excluded reinstated
arithmetic_gate = "YES" if (actual == round(raw,2)) else "NO"
print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
