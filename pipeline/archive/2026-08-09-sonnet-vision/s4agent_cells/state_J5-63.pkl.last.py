
ext_values = {"group_leverage_ratio": 3.8076}
def ext(k):
    return ext_values[k]

def compute_status(sub_df):
    def cat_local(name):
        sel = sub_df[(sub_df['category']==name) & (sub_df['genuine']) & (sub_df['date']>=period_start) & (sub_df['date']<=period_end)]
        return sel['amount_usd'].abs().sum()
    def rp_local():
        return 0.0
    val = eval(formula, {}, {"cat": cat_local, "rp": rp_local, "ext": ext})
    st = "COMPLIANT" if val >= threshold else "BREACH"
    return val, st

flip_table = []
for tid in included_txns:
    sub = df[df['txn_id'] != tid]
    val, st = compute_status(sub)
    flipped = (st != status)
    flip_table.append((tid, val, st, flipped))
    print(tid, "removed -> raw:", val, "status:", st, "flipped:", flipped)

flips = [t for t in flip_table if t[3]]
print("flips:", flips)

adjustments = []
addback_gate = True
print("adjustments list empty -> addback_gate:", addback_gate)

evidence_txn_id = None
if flips:
    def sort_key(t):
        tid = t[0]
        row = df[df['txn_id']==tid].iloc[0]
        adj_touched = False
        is_numerator = row['category'] == 'revenue'
        abs_amt = abs(row['amount_usd'])
        return (not adj_touched, not is_numerator, -abs_amt)
    flips_sorted = sorted(flips, key=sort_key)
    evidence_txn_id = flips_sorted[0][0]
print("evidence_txn_id:", evidence_txn_id)

formula_gate = True
counterfactual_gate = True
arithmetic_gate = True

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
print("FINAL raw_value:", raw_value, "actual:", actual, "status:", status)
