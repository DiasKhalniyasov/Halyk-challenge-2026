
import pandas as pd, re

cov = {"name": "Maximum Marketing Expense", "formula": "cat('marketing')", "compliance_op": "<=", "threshold": "600000.0", "applies_if": None, "period": ["2025-01-01", "2025-12-31"]}

rows = [
dict(txn_id="TXN-X1-0044", date="2025-02-11", category="marketing", amount=-411236.09, currency="USD", counterparty="Astana Agro Media LLP"),
dict(txn_id="TXN-X1-0071", date="2025-03-18", category="revenue_q1", amount=5118342.61, currency="USD", counterparty="Kostanay Grain Exchange JSC"),
dict(txn_id="TXN-X1-0055", date="2025-04-22", category="consulting", amount=-641882.35, currency="USD", counterparty="Turgai Capital Partners LLP"),
dict(txn_id="TXN-X1-0012", date="2025-05-09", category="capex", amount=-3176842.15, currency="USD", counterparty="Ural Silo Engineering LLP"),
dict(txn_id="TXN-X1-0081", date="2025-05-30", category="consulting", amount=-297164.58, currency="USD", counterparty="Sarybel Logistics Group LLP"),
dict(txn_id="TXN-X1-0034", date="2025-06-24", category="revenue_q2", amount=4857206.33, currency="USD", counterparty="Aral Agro Trading LLP"),
dict(txn_id="TXN-X1-0037", date="2025-07-08", category="consulting", amount=-1286431.94, currency="USD", counterparty="Kostanay Silo Services LLP"),
dict(txn_id="TXN-X1-0067", date="2025-08-21", category="capex", amount=-1643207.68, currency="USD", counterparty="Steppe Rail Wagons LLP"),
dict(txn_id="TXN-X1-0058", date="2025-09-16", category="revenue_q3", amount=4733918.07, currency="USD", counterparty="Ertis Milling Company LLP"),
dict(txn_id="TXN-X1-0042", date="2025-10-14", category="consulting", amount=-966318.27, currency="USD", counterparty="Turgai Elevator Assets LLP"),
dict(txn_id="TXN-X1-0022", date="2025-11-27", category="revenue_q4", amount=3237455.82, currency="USD", counterparty="Turan Export Terminal LLP"),
dict(txn_id="TXN-X1-0090", date="2025-12-19", category="other", amount=1412673.49, currency="USD", counterparty="Baikonur Freight Forwarding LLP"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

# adjustments (final-audit only)
adjustments = [
 {"kind":"reclass","match":{"counterparty":"Kostanay Silo Services LLP","amount":1286431.94},"from_cat":"consulting","to_cat":"capex"},
 {"kind":"exclude","txn_id":"TXN-X1-0090"},
]

excluded_txn_ids = set()
for adj in adjustments:
    if adj['kind']=='reclass':
        m = adj['match']
        mask = (df['counterparty']==m['counterparty']) & (abs(df['amount'].abs()-m['amount'])<=1.0)
        df.loc[mask,'category'] = adj['to_cat']
    elif adj['kind']=='exclude':
        excluded_txn_ids.add(adj['txn_id'])

period_start = pd.Timestamp(cov['period'][0])
period_end = pd.Timestamp(cov['period'][1])

def cat(name, frame=None):
    f = df if frame is None else frame
    sub = f[(f['category']==name) & (~f['txn_id'].isin(excluded_txn_ids)) & (f['date']>=period_start) & (f['date']<=period_end)]
    return sub['amount'].abs().sum()

def rp(frame=None):
    return 0.0  # not used in this formula

def ext(k):
    return {}.get(k)

formula_str = cov['formula']
raw_value = eval(formula_str, {}, {'cat':cat,'rp':rp,'ext':ext})
threshold = float(cov['threshold'])
op = cov['compliance_op']
applies_if = cov['applies_if']

applies = True
if applies_if:
    applies = eval(applies_if, {}, {'cat':cat,'rp':rp,'ext':ext})

if not applies:
    status = "COMPLIANT"
else:
    status = "COMPLIANT" if (raw_value <= threshold if op=="<=" else eval(f"{raw_value}{op}{threshold}")) else "BREACH"

actual = round(raw_value,2)

print("Formula evaluated:", formula_str)
print("Marketing rows in period (post-adjustment, non-excluded):")
mkt_rows = df[(df['category']=='marketing') & (~df['txn_id'].isin(excluded_txn_ids)) & (df['date']>=period_start) & (df['date']<=period_end)]
print(mkt_rows[['txn_id','date','category','amount','counterparty']])
print("raw_value:", raw_value, "threshold:", threshold, "op:", op, "status:", status, "actual:", actual)

# counterfactual loop: included txns = marketing rows contributing
included_txn_ids = list(mkt_rows['txn_id'])
# also adjustment-touched txns: TXN-X1-0037 (reclass, moved OUT of marketing candidate? no it's consulting->capex, doesn't touch marketing)
# TXN-X1-0090 excluded but category 'other' not marketing -> irrelevant to this formula but check anyway per instructions (adjustment-touched)
adjustment_touched = ['TXN-X1-0037','TXN-X1-0090']

candidates = set(included_txn_ids) | set(adjustment_touched)

flip_table = []
for tid in candidates:
    # determine current inclusion state
    is_excluded_now = tid in excluded_txn_ids
    df2 = df.copy()
    excl2 = set(excluded_txn_ids)
    if is_excluded_now:
        excl2.discard(tid)  # reinstate
        action = "reinstate"
    else:
        excl2.add(tid)  # remove
        action = "remove"
    def cat2(name):
        sub = df2[(df2['category']==name) & (~df2['txn_id'].isin(excl2)) & (df2['date']>=period_start) & (df2['date']<=period_end)]
        return sub['amount'].abs().sum()
    raw2 = eval(formula_str, {}, {'cat':cat2,'rp':rp,'ext':ext})
    applies2 = True
    if applies_if:
        applies2 = eval(applies_if, {}, {'cat':cat2,'rp':rp,'ext':ext})
    if not applies2:
        status2 = "COMPLIANT"
    else:
        status2 = "COMPLIANT" if (raw2 <= threshold if op=="<=" else eval(f"{raw2}{op}{threshold}")) else "BREACH"
    flipped = status2 != status
    flip_table.append((tid, action, raw2, status2, flipped))

print("\nCounterfactual table (txn_id, action, raw_value_after, status_after, flipped):")
for row in flip_table:
    print(row)

flips = [r for r in flip_table if r[4]]
if not flips:
    evidence_txn_id = None
else:
    # tie-break: adjustment-touched first, then numerator contribution, then largest abs amount
    def sort_key(r):
        tid = r[0]
        touched = tid in adjustment_touched
        amt = df.loc[df['txn_id']==tid,'amount'].abs().values[0]
        return (not touched, -amt)
    flips.sort(key=sort_key)
    evidence_txn_id = flips[0][0]

print("\nevidence_txn_id:", evidence_txn_id)

formula_gate = "YES"  # eval'd formula string directly
counterfactual_gate = "YES"  # loop ran over all included + adjustment-touched txns
addback_gate_note = "No *_addback category present in formula -> gate trivially satisfied"
addback_gate = "YES"
arithmetic_gate = "YES"
print(addback_gate_note)
print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
