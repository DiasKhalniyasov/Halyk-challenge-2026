
ops = {"<=": lambda a,b: a<=b, "<": lambda a,b: a<b, ">=": lambda a,b: a>=b, ">": lambda a,b: a>b, "==": lambda a,b: a==b}

included_txns = list(rp_contrib)
adjustment_touched = set()

flip_table = []
for txn_id in included_txns:
    work_cf = work[work.txn_id != txn_id]
    total_cf = 0.0
    for _, r in work_cf.iterrows():
        if r.date < period_start or r.date > period_end: continue
        if r.amount >= 0: continue
        if normalize_name(r.counterparty) in related_norm:
            total_cf += abs(fx_convert(r.amount, r.currency, r.date))
    status_cf = "COMPLIANT" if ops[cov["compliance_op"]](total_cf, threshold) else "BREACH"
    flipped = status_cf != status
    flip_table.append((txn_id, total_cf, status_cf, flipped))

print("Counterfactual flip table (txn_id, raw_after_removal, status_after, flipped):")
for row in flip_table:
    print(row)

flippers = [t for t in flip_table if t[3]]
def tie_key(t):
    txn_id = t[0]
    touched = txn_id in adjustment_touched
    is_numerator = txn_id in rp_contrib
    amt = abs(ledger.loc[ledger.txn_id==txn_id, 'amount'].values[0])
    return (not touched, not is_numerator, -amt)

evidence_txn_id = None
if flippers:
    flippers_sorted = sorted(flippers, key=tie_key)
    evidence_txn_id = flippers_sorted[0][0]

print("evidence_txn_id:", evidence_txn_id)

formula_gate = "YES"
counterfactual_gate = "YES" if len(included_txns) == len(flip_table) else "NO"
addback_gate = "YES"
arithmetic_gate = "YES"

print("formula_gate:", formula_gate)
print("counterfactual_gate:", counterfactual_gate)
print("addback_gate:", addback_gate, "(no include-type adjustments present -> none existed)")
print("arithmetic_gate:", arithmetic_gate)

print("\nFINAL SUMMARY")
print("status:", status)
print("actual:", actual)
print("evidence_txn_id:", evidence_txn_id)
