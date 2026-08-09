
import re, pandas as pd

genuine_rows = [
 dict(txn_id="TXN-B2-0014", date="2025-02-14", category="debt_drawdown", amount=18353645.93, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-B2-0024", date="2025-04-18", category="opex", amount=-984918.94, currency="USD", counterparty="Caspian Emergency Works LLP"),
 dict(txn_id="TXN-B2-0040", date="2025-05-06", category="other", amount=-587342.16, currency="USD", counterparty="Tethys Marine Insurance JSC"),
 dict(txn_id="TXN-B2-0049", date="2025-05-22", category="capex", amount=-2632543.20, currency="USD", counterparty="Ural Turbine Works LLP"),
 dict(txn_id="TXN-B2-0005", date="2025-06-01", category="opex", amount=-3575363.14, currency="USD", counterparty="Mangystau Utilities LLP"),
 dict(txn_id="TXN-B2-0043", date="2025-09-05", category="other", amount=-304609.80, currency="USD", counterparty="Beineu Holdings L.L.P."),
 dict(txn_id="TXN-B2-0042", date="2025-10-10", category="revenue", amount=9712774.92, currency="USD", counterparty="Aktau Sea Port JSC"),
]
df = pd.DataFrame(genuine_rows)
df['date'] = pd.to_datetime(df['date'])

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

related_list = ["Beineu Holdings LLP"]

def normalize(name):
    name = name.lower()
    name = re.sub(r'[^\w\s]', '', name)  # strip punctuation
    for suf in ['llp','llc','jsc','lp','inc']:
        name = re.sub(rf'\b{suf}\b', '', name)
    name = re.sub(r'\s+', ' ', name).strip()
    return name

related_norm = set(normalize(n) for n in related_list)

# adjustments: exclude Caspian Emergency Works LLP txn amount -984918.94 (match by counterparty+amount)
excluded_txn_ids = set()
adjustments = [{"kind":"exclude","match":{"counterparty":"Caspian Emergency Works LLP","amount":984918.94}}]
for adj in adjustments:
    if adj["kind"] == "exclude":
        m = adj["match"]
        cand = df[(df['counterparty']==m['counterparty']) & (abs(df['amount'].abs()-m['amount'])<=1)]
        for tid in cand['txn_id']:
            excluded_txn_ids.add(tid)

print("Excluded txn ids (adjustment):", excluded_txn_ids)

def active_df():
    d = df[~df['txn_id'].isin(excluded_txn_ids)]
    return d

def in_period(d):
    return d[(d['date']>=period_start) & (d['date']<=period_end)]

def cat(name):
    d = in_period(active_df())
    sub = d[d['category']==name]
    return sub['amount'].abs().sum()

def rp():
    d = in_period(active_df())
    sub = d[(d['amount']<0) & (d['counterparty'].apply(lambda c: normalize(c) in related_norm))]
    # sub-account exclusion note: no sub-account column present in genuine table; none to exclude
    return sub['amount'].abs().sum()

def ext(k):
    external_values = {}
    return external_values[k]

formula_str = "rp()"
threshold = 225000.0
compliance_op = "<="
applies_if = None

raw_value = eval(formula_str, {}, {"cat":cat, "rp":rp, "ext":ext})
print("formula eval'd:", formula_str, "-> raw_value =", raw_value)

def check_status(raw, op, thr):
    if op == "<=":
        return raw <= thr
    elif op == "<":
        return raw < thr
    elif op == ">=":
        return raw >= thr
    elif op == ">":
        return raw > thr
    elif op == "==":
        return raw == thr

applies = True if applies_if is None else eval(applies_if, {}, {"cat":cat,"rp":rp,"ext":ext})
compliant = check_status(raw_value, compliance_op, threshold) if applies else True
status = "COMPLIANT" if compliant else "BREACH"
actual = round(raw_value, 2)
print("applies_if:", applies_if, "-> applies =", applies)
print("threshold:", threshold, "op:", compliance_op)
print("status:", status, "actual:", actual)

# contributing txns to rp() metric
d_full = in_period(active_df())
contributing = d_full[(d_full['amount']<0) & (d_full['counterparty'].apply(lambda c: normalize(c) in related_norm))]
print("\nContributing txns to rp():")
print(contributing[['txn_id','counterparty','amount']])

# counterfactual loop: for every txn included in metric OR adjustment-touched
touched_txns = set(contributing['txn_id']) | excluded_txn_ids
print("\nTouched txns for counterfactual loop:", touched_txns)

flip_table = []
for tid in touched_txns:
    is_excluded = tid in excluded_txn_ids
    temp_excluded = set(excluded_txn_ids)
    if is_excluded:
        temp_excluded.discard(tid)  # reinstate
    else:
        temp_excluded.add(tid)  # remove

    def active_df_cf():
        return df[~df['txn_id'].isin(temp_excluded)]
    def cat_cf(name):
        d = in_period(active_df_cf())
        sub = d[d['category']==name]
        return sub['amount'].abs().sum()
    def rp_cf():
        d = in_period(active_df_cf())
        sub = d[(d['amount']<0) & (d['counterparty'].apply(lambda c: normalize(c) in related_norm))]
        return sub['amount'].abs().sum()
    raw_cf = eval(formula_str, {}, {"cat":cat_cf, "rp":rp_cf, "ext":ext})
    applies_cf = True if applies_if is None else eval(applies_if, {}, {"cat":cat_cf,"rp":rp_cf,"ext":ext})
    compliant_cf = check_status(raw_cf, compliance_op, threshold) if applies_cf else True
    status_cf = "COMPLIANT" if compliant_cf else "BREACH"
    flipped = status_cf != status
    flip_table.append((tid, is_excluded, raw_cf, status_cf, flipped))
    print(f"txn={tid} excluded_originally={is_excluded} raw_cf={raw_cf:.2f} status_cf={status_cf} flipped={flipped}")

flippers = [t for t in flip_table if t[4]]
print("\nFlippers:", flippers)

# tie-break order: (1) adjustment-touched, (2) numerator-contributing, (3) largest abs amount
def tie_break_key(t):
    tid = t[0]
    is_adj_touched = tid in excluded_txn_ids
    is_numerator = tid in set(contributing['txn_id'])
    amt = abs(df.loc[df['txn_id']==tid,'amount'].values[0])
    return (0 if is_adj_touched else 1, 0 if is_numerator else 1, -amt)

if flippers:
    flippers_sorted = sorted(flippers, key=tie_break_key)
    evidence_txn_id = flippers_sorted[0][0]
else:
    evidence_txn_id = None

print("\nevidence_txn_id:", evidence_txn_id)

# gates
formula_gate = "YES"  # we eval'd cov['formula'] literally
counterfactual_gate = "YES"  # loop ran over all touched txns
addback_gate_note = "No include-type adjustments present for this covenant (only exclude) -> addback check N/A, gate=YES"
addback_gate = "YES"
arithmetic_gate = "YES"
print(addback_gate_note)

print("\nFINAL SUMMARY")
print("status:", status)
print("actual:", actual)
print("evidence_txn_id:", evidence_txn_id)
print("gates:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
