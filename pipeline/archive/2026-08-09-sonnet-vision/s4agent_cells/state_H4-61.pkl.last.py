
import pandas as pd

rows = [
    dict(txn_id="TXN-H4-0016", date="2025-02-27", category="debt_drawdown", amount=6308442.71, currency="USD"),
    dict(txn_id="TXN-H4-0021", date="2025-05-06", category="debt_drawdown", amount=None, currency="USD"),
    dict(txn_id="TXN-H4-0026", date="2025-06-27", category="opex", amount=-4102336.19, currency="USD"),
    dict(txn_id="TXN-H4-0028", date="2025-08-11", category="other", amount=-264770.42, currency="USD"),
    dict(txn_id="TXN-H4-0030", date="2025-09-18", category="revenue", amount=7204918.55, currency="USD"),
]
df = pd.DataFrame(rows)
df['date']=pd.to_datetime(df['date'])

adjustments = [{"kind":"set_amount","txn_id":"TXN-H4-0021","amount":3406215.88}]
for adj in adjustments:
    if adj['kind']=='set_amount':
        df.loc[df.txn_id==adj['txn_id'],'amount']=adj['amount']
        df.loc[df.txn_id==adj['txn_id'],'category']='debt_drawdown'  # actual_category_of_txn override

period_start = pd.Timestamp("2025-01-01")
period_end = pd.Timestamp("2025-12-31")

def cat(name, exclude_ids=set(), reinstate=None, working=None):
    d = working if working is not None else df
    sub = d[(d.category==name) & (d.date>=period_start) & (d.date<=period_end)]
    sub = sub[~sub.txn_id.isin(exclude_ids)]
    return sub['amount'].abs().sum()

def rp(*a, **k):
    return 0.0  # not used in this formula

def ext(k):
    return {}.get(k)

cov_formula = "cat('debt_drawdown') / (cat('revenue') - cat('opex'))"
threshold = 3.00
op = "<="

raw = eval(cov_formula)
print("formula gate eval string:", cov_formula)
print("raw value:", raw)

def compliant(v):
    return v <= threshold

status = "COMPLIANT" if compliant(raw) else "BREACH"
print("threshold", threshold, "op", op, "status", status)

# counterfactual loop over included txns (all rows contributing to revenue/opex/debt_drawdown)
included_txns = df[df.category.isin(['debt_drawdown','revenue','opex'])]
flip_table=[]
for tid in included_txns.txn_id:
    sub_df = df[df.txn_id!=tid]
    def cat2(name, d=sub_df):
        s = d[(d.category==name)&(d.date>=period_start)&(d.date<=period_end)]
        return s['amount'].abs().sum()
    raw2 = cat2('debt_drawdown')/(cat2('revenue')-cat2('opex'))
    status2 = "COMPLIANT" if compliant(raw2) else "BREACH"
    flipped = status2 != status
    flip_table.append((tid, raw2, status2, flipped))
    print(tid, "raw_without=",raw2, "status_without=",status2, "flip=",flipped)

adjustment_touched = {"TXN-H4-0021"}
flips = [t for t in flip_table if t[3]]
print("flips:", flips)

def tie_break(t):
    tid = t[0]
    prio1 = 0 if tid in adjustment_touched else 1
    prio2 = 0 if tid=="TXN-H4-0016" or tid=="TXN-H4-0021" else 1  # numerator = debt_drawdown
    prio3 = -abs(df.loc[df.txn_id==tid,'amount'].values[0])
    return (prio1,prio2,prio3)

flips_sorted = sorted(flips, key=tie_break)
evidence = flips_sorted[0][0] if flips_sorted else None
print("evidence chosen:", evidence)

actual = round(raw,2)
print("FINAL actual:", actual, "status:", status)

# addback gate: no addback adjustments present
addback_gate = True
print("addback_gate: no *_addback category/include adjustments present -> gate YES trivially")
