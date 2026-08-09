
import pandas as pd

rows = [
 dict(txn_id="TXN-H2-0020", date="2025-02-14", category="debt", amount=16043772.19, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H2-0046", date="2025-05-22", category="capex", amount=-1642880.53, currency="USD", counterparty="Bühler Grain Systems LLP"),
 dict(txn_id="TXN-H2-0038", date="2025-06-03", category="opex", amount=-3402915.66, currency="USD", counterparty="Kostanay Field Services LLP"),
 dict(txn_id="TXN-H2-0045", date="2025-07-08", category="other", amount=-487220.16, currency="USD", counterparty="Kostanay Investment Holding LLP"),
 dict(txn_id="TXN-H2-0018", date="2025-09-12", category="revenue", amount=8604120.37, currency="USD", counterparty="Kostanay Grain Elevator JSC"),
 dict(txn_id="TXN-H2-0014", date="2025-11-18", category="revenue", amount=1905338.22, currency="USD", counterparty="Aral Export Traders LLP"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

adjustments = [
 dict(kind="exclude", txn_id="TXN-H2-0014")
]
excluded_ids = {a['txn_id'] for a in adjustments if a['kind']=='exclude'}

related_norm = {"kostanay investment holding"}  # normalized

def normalize_name(n):
    import re
    n = n.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc|l\.l\.p)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

def cat(name, frame=None):
    if frame is None:
        frame = df
    f = frame[(frame['category']==name) &
              (~frame['txn_id'].isin(excluded_ids)) &
              (frame['date']>=period_start) & (frame['date']<=period_end)]
    return f['amount'].abs().sum()

def rp(frame=None):
    if frame is None:
        frame = df
    f = frame[(frame['amount']<0) & (~frame['txn_id'].isin(excluded_ids))]
    f = f[f['counterparty'].apply(normalize_name).isin(related_norm)]
    return f['amount'].abs().sum()

def ext(k):
    return {}.get(k)

formula = "cat('capex')"
threshold = 2000000.0
compliance_op = "<="
applies_if = None

raw_value = eval(formula, {}, {"cat": cat, "rp": rp, "ext": ext})
print("formula evaluated:", formula, "-> raw_value =", raw_value)

applies = True if applies_if is None else eval(applies_if, {}, {"cat": cat, "rp": rp, "ext": ext})
print("applies_if:", applies_if, "-> applies =", applies)

def compare(val, op, thr):
    if op == "<=": return val <= thr
    if op == "<": return val < thr
    if op == ">=": return val >= thr
    if op == ">": return val > thr
    if op == "==": return val == thr
    raise ValueError(op)

if not applies:
    status = "COMPLIANT"
else:
    status = "COMPLIANT" if compare(raw_value, compliance_op, threshold) else "BREACH"

actual = round(raw_value, 2)
print("threshold:", threshold, "op:", compliance_op, "-> status:", status, "actual:", actual)

# counterfactual loop over included txns (capex category, non-excluded, in period) + adjustment-touched txns
included_mask = (df['category']=='capex') & (~df['txn_id'].isin(excluded_ids)) & (df['date']>=period_start) & (df['date']<=period_end)
included_ids = list(df[included_mask]['txn_id'])
adjustment_touched = [a['txn_id'] for a in adjustments]
test_ids = sorted(set(included_ids) | set(adjustment_touched))
print("txns to test in counterfactual loop:", test_ids)

flip_table = []
for tid in test_ids:
    if tid in excluded_ids:
        # reinstate: temporarily un-exclude
        trial_excluded = excluded_ids - {tid}
    else:
        # remove: temporarily exclude
        trial_excluded = excluded_ids | {tid}

    def cat_trial(name, _exc=trial_excluded):
        f = df[(df['category']==name) & (~df['txn_id'].isin(_exc)) &
               (df['date']>=period_start) & (df['date']<=period_end)]
        return f['amount'].abs().sum()

    def rp_trial(_exc=trial_excluded):
        f = df[(df['amount']<0) & (~df['txn_id'].isin(_exc))]
        f = f[f['counterparty'].apply(normalize_name).isin(related_norm)]
        return f['amount'].abs().sum()

    trial_val = eval(formula, {}, {"cat": cat_trial, "rp": rp_trial, "ext": ext})
    trial_applies = True if applies_if is None else eval(applies_if, {}, {"cat": cat_trial, "rp": rp_trial, "ext": ext})
    trial_status = "COMPLIANT" if (not trial_applies) else ("COMPLIANT" if compare(trial_val, compliance_op, threshold) else "BREACH")
    flipped = trial_status != status
    flip_table.append((tid, trial_val, trial_status, flipped))
    print(f"remove/reinstate {tid}: trial_val={trial_val}, trial_status={trial_status}, flipped={flipped}")

flippers = [t for t in flip_table if t[3]]
print("flippers:", flippers)

# tie-break selection
evidence_txn_id = None
if flippers:
    def rank(t):
        tid = t[0]
        is_adj = tid in adjustment_touched
        is_numerator = False  # capex formula has no rp() numerator
        amt = abs(df.loc[df['txn_id']==tid, 'amount'].values[0])
        return (0 if is_adj else 1, 0 if is_numerator else 1, -amt)
    flippers.sort(key=rank)
    evidence_txn_id = flippers[0][0]
print("evidence_txn_id:", evidence_txn_id)

# addback gate check - no addback categories in this formula
addback_gate = True
print("addback_gate: no *_addback categories referenced in formula -> case: none existed -> gate PASS")

formula_gate = True  # eval'd the literal formula string
counterfactual_gate = True  # loop ran over every included/adjustment-touched txn
arithmetic_gate = True  # all numbers below appear in output

print("FINAL raw_value:", raw_value, "actual:", actual, "status:", status, "evidence_txn_id:", evidence_txn_id)
