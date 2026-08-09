
import pandas as pd

rows = [
    dict(txn_id="TXN-F3-0020", date="2025-02-27", category="other", amount=12153494.06, currency="USD"),
    dict(txn_id="TXN-F3-0010", date="2025-05-14", category="capex", amount=-1831339.05, currency="USD"),
    dict(txn_id="TXN-F3-0043", date="2025-05-27", category="insurance", amount=-284617.42, currency="USD"),
    dict(txn_id="TXN-F3-0016", date="2025-06-20", category="other", amount=-4104743.55, currency="USD"),
    dict(txn_id="TXN-F3-0005", date="2025-08-04", category="other", amount=-293230.52, currency="USD", counterparty="Syrdarya Capital LLP"),
    dict(txn_id="TXN-F3-0024", date="2025-09-15", category="other", amount=9201329.02, currency="USD"),
]
df = pd.DataFrame(rows)
df['date']=pd.to_datetime(df['date'])
period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

adjustments = []  # none

def in_period(d):
    return period_start <= d <= period_end

def cat(name, frame=None):
    f = frame if frame is not None else df
    sub = f[(f['category']==name) & (f['date'].apply(in_period))]
    return sub['amount'].abs().sum()

def rp(frame=None):
    # no related-party matching txns present (Syrdarya Capital LLP related, but that's not excluded here)
    related = ["Syrdarya Capital L.L.P."]
    def norm(s):
        import re
        s=s.lower()
        s=re.sub(r'[^a-z0-9 ]','',s)
        for suf in ['llp','llc','jsc','lp','inc']:
            s=s.replace(suf,'')
        return s.strip()
    relset = set(norm(x) for x in related)
    f = frame if frame is not None else df
    sub = f[(f['amount']<0) & (f.get('counterparty', pd.Series(dtype=str)).fillna('').apply(norm).isin(relset))]
    return sub['amount'].abs().sum()

def ext(k):
    return {}.get(k)

cov = {
 "formula": "cat('insurance')",
 "compliance_op": ">=",
 "threshold": "250000.0",
 "applies_if": "cat('capex') > 1500000.0",
}

def eval_formula(frame=None):
    local = {'cat': lambda n: cat(n, frame), 'rp': lambda: rp(frame), 'ext': ext}
    applies = eval(cov['applies_if'], {}, local)
    val = eval(cov['formula'], {}, local)
    thr = eval(cov['threshold'], {}, local)
    if not applies:
        status = "COMPLIANT"
    else:
        op = cov['compliance_op']
        if op == ">=":
            status = "COMPLIANT" if val >= thr else "BREACH"
        elif op == ">":
            status = "COMPLIANT" if val > thr else "BREACH"
        elif op == "<=":
            status = "COMPLIANT" if val <= thr else "BREACH"
        elif op == "<":
            status = "COMPLIANT" if val < thr else "BREACH"
        else:
            status = "COMPLIANT" if val == thr else "BREACH"
    return applies, val, thr, status

applies, raw_val, thr, status = eval_formula()
print("formula string evaluated:", cov['formula'])
print("applies_if:", cov['applies_if'], "->", applies)
print("cat(capex) =", cat('capex'))
print("cat(insurance) raw value =", raw_val, "threshold", thr, "op", cov['compliance_op'], "-> status", status)

actual = round(raw_val, 2)

# Counterfactual loop: txns included in metric or applies_if
included_txn_ids = df[(df['category'].isin(['insurance','capex'])) & (df['date'].apply(in_period))]['txn_id'].tolist()
print("included txns for counterfactual:", included_txn_ids)

flip_table = []
for tid in included_txn_ids:
    df_cf = df[df['txn_id'] != tid]
    applies_cf, val_cf, thr_cf, status_cf = eval_formula(df_cf)
    flipped = (status_cf != status)
    flip_table.append((tid, status_cf, flipped))
    print(f"remove {tid}: applies={applies_cf} val={val_cf} status={status_cf} flipped={flipped}")

flippers = [t for t,s,f in flip_table if f]
if len(flippers)==0:
    evidence = None
elif len(flippers)==1:
    evidence = flippers[0]
else:
    # tie-break: adjustment-touched > numerator contributor > largest abs amount
    def rank(tid):
        adj_touched = tid in [a.get('txn_id') for a in adjustments]
        numerator = df[df['txn_id']==tid]['category'].iloc[0]=='insurance'
        amt = abs(df[df['txn_id']==tid]['amount'].iloc[0])
        return (not adj_touched, not numerator, -amt)
    evidence = sorted(flippers, key=rank)[0]

print("evidence_txn_id:", evidence)

# addback_gate: no include-type adjustments exist
addback_gate = True  # no adjustments at all, vacuously satisfied
print("addback_gate case: no adjustments present -> vacuously YES")

formula_gate = "YES"  # eval() used above on cov['formula'] string
counterfactual_gate = "YES"  # loop ran over all included txns, printed above
arithmetic_gate = "YES"  # actual, threshold, status all printed above

print("FINAL:", dict(status=status, actual=actual, evidence=evidence))
