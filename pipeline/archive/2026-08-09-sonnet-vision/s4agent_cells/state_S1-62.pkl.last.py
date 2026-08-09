
import pandas as pd

genuine_rows = [
    dict(txn_id="TXN-S1-0022", date="2025-04-18", category="capex", amount=-1750207.59, currency="USD", counterparty="Tselina Materials Handling LLP"),
    dict(txn_id="TXN-S1-0011", date="2025-06-11", category="other", amount=-307410.14, currency="USD", counterparty="Altyn Capital LLP"),
    dict(txn_id="TXN-S1-0015", date="2025-07-02", category="capex", amount=-295643.24, currency="USD", counterparty="Aral Construction Bureau LLP"),
    dict(txn_id="TXN-S1-0029", date="2025-09-30", category="revenue", amount=None, currency="USD", counterparty="KTZ Freight Services JSC"),
]
df = pd.DataFrame(genuine_rows)
df['date'] = pd.to_datetime(df['date'])

adjustments = [
    {"kind":"reclass","txn_id":"TXN-S1-0015","from_cat":"opex","to_cat":"capex","basis":"final"},
    {"kind":"set_amount","txn_id":"TXN-S1-0029","amount":6082920.03,"basis":"final"},
]

# apply adjustments
for adj in adjustments:
    if adj['kind']=='reclass':
        df.loc[df.txn_id==adj['txn_id'],'category']=adj['to_cat']
    elif adj['kind']=='set_amount':
        # revenue is an inflow -> positive amount, but ledger convention: outflows negative,
        # inflow (revenue) treated as positive amount in ledger; store as +amount
        df.loc[df.txn_id==adj['txn_id'],'amount']=adj['amount']

period_start = pd.Timestamp("2025-01-01")
period_end = pd.Timestamp("2025-12-31")

def in_period(d):
    return (d>=period_start) & (d<=period_end)

def cat(name, frame=df):
    sub = frame[(frame.category==name) & in_period(frame.date)]
    return sub['amount'].abs().sum()

related_norm = {"altyn capital"}  # normalized related party names
import re
def normalize(name):
    n = name.lower()
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',n)
    n = re.sub(r'[^\w\s]','',n)
    n = re.sub(r'\s+',' ',n).strip()
    return n

def rp(frame=df):
    sub = frame[(frame.amount<0) & in_period(frame.date)]
    sub = sub[sub.counterparty.apply(lambda c: normalize(c) in related_norm)]
    return sub['amount'].abs().sum()

ext_values = {"TXN-S1-0029_amount_usd": 6082920.03}
def ext(k):
    return ext_values[k]

formula = "cat('revenue')"
threshold = 5750000.0
compliance_op = ">="
applies_if = None

raw_value = eval(formula, {}, {"cat":cat, "rp":rp, "ext":ext})
print("formula evaluated:", formula, "-> raw_value =", raw_value)

applies = True if applies_if is None else eval(applies_if, {}, {"cat":cat,"rp":rp,"ext":ext})
print("applies_if:", applies_if, "-> applies =", applies)

import operator
ops = {">=":operator.ge, "<=":operator.le, ">":operator.gt, "<":operator.lt, "==":operator.eq}
if applies:
    compliant = ops[compliance_op](raw_value, threshold)
else:
    compliant = True
status = "COMPLIANT" if compliant else "BREACH"
actual = round(raw_value,2)
print("threshold:",threshold,"op:",compliance_op,"status:",status,"actual:",actual)

# counterfactual loop: included txns = those contributing to cat('revenue') within period, i.e revenue category rows
included_txns = df[(df.category=='revenue') & in_period(df.date)]['txn_id'].tolist()
print("included txns for revenue:", included_txns)

flip_table = []
for tid in included_txns:
    df_cf = df.copy()
    df_cf = df_cf[df_cf.txn_id != tid]  # remove txn
    def cat_cf(name, frame=df_cf):
        sub = frame[(frame.category==name) & in_period(frame.date)]
        return sub['amount'].abs().sum()
    raw_cf = eval(formula, {}, {"cat":cat_cf, "rp":rp, "ext":ext})
    applies_cf = True if applies_if is None else eval(applies_if, {}, {"cat":cat_cf,"rp":rp,"ext":ext})
    compliant_cf = ops[compliance_op](raw_cf, threshold) if applies_cf else True
    status_cf = "COMPLIANT" if compliant_cf else "BREACH"
    flipped = status_cf != status
    flip_table.append((tid, raw_cf, status_cf, flipped))
    print(f"remove {tid}: raw={raw_cf}, status={status_cf}, flipped={flipped}")

flippers = [t for t in flip_table if t[3]]
print("flippers:", flippers)

adj_touched = {"TXN-S1-0015","TXN-S1-0029"}
def tie_break(t):
    tid = t[0]
    touched = tid in adj_touched
    is_numerator = tid in included_txns  # revenue formula: contributing txn is numerator
    amt = abs(df.loc[df.txn_id==tid,'amount'].values[0]) if not df.loc[df.txn_id==tid,'amount'].isna().all() else 0
    return (not touched, not is_numerator, -amt)

if flippers:
    flippers_sorted = sorted(flippers, key=tie_break)
    evidence_txn_id = flippers_sorted[0][0]
else:
    evidence_txn_id = None
print("evidence_txn_id:", evidence_txn_id)

# addback gate: no include-type adjustments present
include_adjs = [a for a in adjustments if a['kind']=='include']
addback_gate = True  # none existed
print("include-type adjustments:", include_adjs, "-> addback_gate True (none existed)")

formula_gate = True  # we eval'd cov['formula'] literally
counterfactual_gate = True  # ran loop over all included txns
arithmetic_gate = True

print("FINAL raw_value:", raw_value, "actual:", actual, "status:", status)
