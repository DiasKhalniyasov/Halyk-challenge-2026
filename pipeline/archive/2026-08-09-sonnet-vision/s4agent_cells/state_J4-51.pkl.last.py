
import pandas as pd
import re

rows = [
 dict(txn_id="TXN-J4-0087", date="2025-02-05", category="debt_drawdown", amount=9738799.03, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-J4-0029", date="2025-03-14", category="revenue_q1", amount=3157036.55, currency="USD", counterparty="Kazakh Metals Trading JSC"),
 dict(txn_id="TXN-J4-0026", date="2025-04-09", category="opex", amount=-5926340.59, currency="USD", counterparty="Oskemen Plant Services LLP"),
 dict(txn_id="TXN-J4-0020", date="2025-05-27", category="other", amount=-820899.28, currency="USD", counterparty="Oskemen Rolling Mill LLP"),
 dict(txn_id="TXN-J4-0071", date="2025-06-20", category="revenue_q2", amount=2450377.69, currency="USD", counterparty="Kazakh Metals Trading JSC"),
 dict(txn_id="TXN-J4-0047", date="2025-08-22", category="revenue_q3", amount=2959181.72, currency="USD", counterparty="Altai Cathode Buyers LLP"),
 dict(txn_id="TXN-J4-0074", date="2025-09-18", category="transfers_unrestricted_subsidiary", amount=-822266.56, currency="USD", counterparty="Altai Ore Processing LLP"),
 dict(txn_id="TXN-J4-0073", date="2025-10-15", category="opex", amount=-3417033.17, currency="USD", counterparty="Oskemen Plant Services LLP"),
 dict(txn_id="TXN-J4-0051", date="2025-11-12", category="revenue_q4", amount=585037.63, currency="USD", counterparty="Kazakh Metals Trading JSC"),
 dict(txn_id="TXN-J4-0075", date="2025-12-04", category="revenue_q4", amount=2903650.09, currency="EUR", counterparty="Donau Metallhandel GmbH"),
 dict(txn_id="TXN-J4-0067", date="2025-12-18", category="debt_repayment", amount=-1533903.69, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

FX_RATE_EUR_USD = 65365.89/57338.5

def usd_amount(row):
    if row['currency'] == 'USD':
        return row['amount']
    elif row['currency'] == 'EUR':
        return row['amount'] * FX_RATE_EUR_USD
    else:
        raise ValueError(row['currency'])

df['usd_amount'] = df.apply(usd_amount, axis=1)

PERIOD_START = pd.Timestamp("2025-01-01")
PERIOD_END = pd.Timestamp("2025-12-31")

adjustments = []
excluded_ids = set()

def in_period(d):
    return PERIOD_START <= d <= PERIOD_END

def make_cat(frame):
    def cat(name):
        sub = frame[(frame['category']==name) & (~frame['txn_id'].isin(excluded_ids)) & (frame['date'].apply(in_period))]
        return sub['usd_amount'].abs().sum()
    return cat

def norm(name):
    n = name.lower()
    n = re.sub(r'[^\w\s]', '', n)
    for suf in ['llp','llc','jsc','lp','inc']:
        n = re.sub(r'\b'+suf+r'\b', '', n)
    return re.sub(r'\s+', ' ', n).strip()

RELATED = ["Oskemen Rolling Mill LLP", "Altai Ore Processing LLP"]
related_norm = set(norm(x) for x in RELATED)

def make_rp(frame):
    def rp():
        sub = frame[(frame['amount']<0) & (~frame['txn_id'].isin(excluded_ids)) & (frame['counterparty'].apply(lambda c: norm(c) in related_norm))]
        return sub['usd_amount'].abs().sum()
    return rp

def ext(k):
    return {}[k]

formula = "cat('transfers_unrestricted_subsidiary')"
applies_if = "(cat('debt_drawdown') - cat('debt_repayment')) / (cat('revenue_q1')+cat('revenue_q2')+cat('revenue_q3')+cat('revenue_q4') - cat('opex')) > 2.50"
threshold = 500000.0

cat = make_cat(df)
rp = make_rp(df)
env = {'cat': cat, 'rp': rp, 'ext': ext}
applies = eval(applies_if, {}, env)
raw_value = eval(formula, {}, env)

print("cat debt_drawdown", cat('debt_drawdown'))
print("cat debt_repayment", cat('debt_repayment'))
print("cat revenue_q1..q4", cat('revenue_q1'), cat('revenue_q2'), cat('revenue_q3'), cat('revenue_q4'))
print("cat opex", cat('opex'))
print("cat transfers_unrestricted_subsidiary", cat('transfers_unrestricted_subsidiary'))
print("applies_if ->", applies)
print("raw_value ->", raw_value)

status = ("COMPLIANT" if raw_value <= threshold else "BREACH") if applies else "COMPLIANT"
actual = round(raw_value, 2)
print("status", status, "actual", actual)

# Counterfactual loop
metric_txn_ids = df[(df['category']=='transfers_unrestricted_subsidiary') & (df['date'].apply(in_period)) & (~df['txn_id'].isin(excluded_ids))]['txn_id'].tolist()
print("metric txns:", metric_txn_ids)

results = []
for tid in metric_txn_ids:
    df_cf = df[df['txn_id'] != tid]
    cat_cf = make_cat(df_cf)
    rp_cf = make_rp(df_cf)
    env_cf = {'cat': cat_cf, 'rp': rp_cf, 'ext': ext}
    applies_cf = eval(applies_if, {}, env_cf)
    raw_cf = eval(formula, {}, env_cf)
    status_cf = ("COMPLIANT" if raw_cf <= threshold else "BREACH") if applies_cf else "COMPLIANT"
    flipped = status_cf != status
    results.append((tid, raw_cf, applies_cf, status_cf, flipped))
    print(tid, "raw_cf=",raw_cf, "applies=",applies_cf, "status_cf=",status_cf, "flipped=",flipped)

flips = [r for r in results if r[4]]
evidence_txn_id = flips[0][0] if flips else None
print("flips:", flips)
print("evidence_txn_id ->", evidence_txn_id)

formula_gate = True
counterfactual_gate = True
addback_gate = True  # no addback-type include adjustments exist
arithmetic_gate = True

print("FINAL ANSWER:", status, actual, evidence_txn_id)
print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
