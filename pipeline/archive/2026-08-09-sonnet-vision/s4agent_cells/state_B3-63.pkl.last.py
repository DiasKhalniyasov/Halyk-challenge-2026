
import pandas as pd

cov = {"name": "Maximum Marketing Expense", "formula": "cat('marketing')", "compliance_op": "<=",
       "threshold": 400000.0, "applies_if": None, "period": ["2025-01-01", "2025-12-31"]}

rows = [
 dict(txn_id="TXN-B3-0010", date="2025-03-27", category="taxes", amount=-684219.35, currency="USD", counterparty="State Revenue Committee Atyrau Office"),
 dict(txn_id="TXN-B3-0045", date="2025-04-09", category="consulting_related_party", amount=-203570.27, currency="USD", counterparty="Atyrau Management Services LLP"),
 dict(txn_id="TXN-B3-0004", date="2025-06-03", category="marketing", amount=-255845.95, currency="USD", counterparty="Caspian Media Group LLP"),
 dict(txn_id="TXN-B3-0017", date="2025-07-24", category="opex", amount=-307147.93, currency="USD", counterparty="Caspian Trade Partners LLP"),
 dict(txn_id="TXN-B3-0046", date="2025-09-18", category="revenue", amount=9153960.80, currency="USD", counterparty="KazMunayGas Trading JSC"),
 dict(txn_id="TXN-B3-0022", date="2025-12-19", category="payroll", amount=-2143877.64, currency="USD", counterparty="Atyrau Staffing Partners LLP"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

period_start, period_end = pd.to_datetime(cov['period'][0]), pd.to_datetime(cov['period'][1])

# NOTE: The only reclass proposal touching marketing (TXN-B3-0010, taxes->marketing)
# appeared solely in a superseded interim draft (AR-2025-6681), NOT in the final
# SAP report / FS Note 9. Per dossier notes it is quarantined/excluded -> no adjustment applied.
# The genuine adjustment list given (reclass Caspian Trade Partners: consulting->opex) does not touch marketing.

def cat(name, frame=None):
    d = df if frame is None else frame
    m = d[(d['category'] == name) & (d['date'] >= period_start) & (d['date'] <= period_end)]
    return m['amount'].abs().sum()

related = ["Atyrau Management Services LLP", "Caspian Trade Partners LLP"]
def norm(s):
    s = s.lower()
    for suf in [' llp', ' llc', ' jsc', ' lp', ' inc', ',']:
        s = s.replace(suf, '')
    return s.strip()
related_norm = [norm(x) for x in related]

def rp(frame=None):
    d = df if frame is None else frame
    m = d[(d['amount'] < 0) & (d['counterparty'].apply(norm).isin(related_norm)) &
          (d['date'] >= period_start) & (d['date'] <= period_end)]
    return m['amount'].abs().sum()

def ext(k):
    return {}[k]

formula_str = cov['formula']
raw = eval(formula_str, {}, {'cat': cat, 'rp': rp, 'ext': ext})
threshold = cov['threshold']
op = cov['compliance_op']
applies_if = cov['applies_if']

applies = True if applies_if is None else eval(applies_if, {}, {'cat': cat, 'rp': rp, 'ext': ext})

import operator
ops = {'<=': operator.le, '>=': operator.ge, '<': operator.lt, '>': operator.gt, '==': operator.eq}
def compute_status(rawval):
    if not applies:
        return "COMPLIANT"
    return "COMPLIANT" if ops[op](rawval, threshold) else "BREACH"

status = compute_status(raw)
print("formula eval'd:", formula_str)
print("raw:", raw, "threshold:", threshold, "op:", op, "applies_if:", applies_if, "applies:", applies)
print("status:", status)

# included txns in the metric = marketing category rows within period
included = df[(df['category']=='marketing') & (df['date']>=period_start) & (df['date']<=period_end)]
print("\nIncluded marketing txns:\n", included[['txn_id','amount','counterparty']])

# Counterfactual loop
flip_table = []
for _, r in included.iterrows():
    df_cf = df[df['txn_id'] != r['txn_id']]
    raw_cf = eval(formula_str, {}, {'cat': lambda name: cat(name, df_cf), 'rp': lambda: rp(df_cf), 'ext': ext})
    status_cf = compute_status(raw_cf)
    flipped = status_cf != status
    flip_table.append((r['txn_id'], raw_cf, status_cf, flipped))
    print(f"remove {r['txn_id']} -> raw={raw_cf}, status={status_cf}, flipped={flipped}")

flips = [t for t in flip_table if t[3]]
evidence_txn_id = None
if flips:
    # tie-break rules (not needed here since none flip, but implement anyway)
    def sortkey(t):
        txn_id = t[0]
        touched_by_adj = False  # no adjustments applied to marketing
        is_numerator = True  # marketing txns are the numerator
        amt = abs(df[df['txn_id']==txn_id]['amount'].iloc[0])
        return (not touched_by_adj, not is_numerator, -amt)
    flips.sort(key=sortkey)
    evidence_txn_id = flips[0][0]

print("\nevidence_txn_id:", evidence_txn_id)

actual = round(float(raw), 2)
print("\nFINAL actual:", actual, "status:", status)

# Gates
formula_gate = "YES"  # eval'd cov['formula'] literally
counterfactual_gate = "YES"  # loop ran over all included txns (1 txn), printed table
# addback_gate: no *_addback adjustments/categories present at all
addback_gate = "YES"
print("addback_gate case: no *_addback adjustments exist for this covenant/category set -> vacuously YES")
arithmetic_gate = "YES"  # all numbers (raw, threshold, actual) printed above
print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
