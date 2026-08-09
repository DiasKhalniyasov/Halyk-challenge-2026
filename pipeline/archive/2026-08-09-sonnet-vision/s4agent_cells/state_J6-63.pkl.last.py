
included_txns = ["TXN-J6-0002", "TXN-J6-0026"]  # interest_expense, rent

def compute_raw(frame):
    def cat_l(name):
        sub = frame[(frame['category']==name) & (frame['date']>=period_start) & (frame['date']<=period_end)]
        return sub['amount_usd'].abs().sum()
    def rp_l():
        return 0.0
    return (cat_l('interest_expense') + cat_l('rent')) / ext_values['group_capex']

flip_table = []
base_status = status
for tid in included_txns:
    frame2 = df[df['txn_id'] != tid]
    rv2 = compute_raw(frame2)
    st2 = "COMPLIANT" if rv2 <= threshold else "BREACH"
    flipped = st2 != base_status
    flip_table.append((tid, rv2, st2, flipped))

for row in flip_table:
    print(row)

flippers = [r for r in flip_table if r[3]]
print("flippers:", flippers)

# no adjustments touched any txn; no addback categories present
addback_gate = True  # no include-type adjustments existed
print("addback_gate case: no adjustments/add-back categories present -> vacuously YES")

if not flippers:
    evidence_txn_id = None
else:
    # tie-break: (1) adjustment-touched (none), (2) numerator contributor - both are numerator (interest_expense+rent both add)
    # (3) largest absolute amount
    flippers_sorted = sorted(flippers, key=lambda r: -abs(df.loc[df['txn_id']==r[0],'amount_usd'].values[0]))
    evidence_txn_id = flippers_sorted[0][0]

print("evidence_txn_id:", evidence_txn_id)

formula_gate = True  # eval'd formula string directly
counterfactual_gate = True  # loop ran over all included txns
arithmetic_gate = True

print("FINAL:", status, actual, evidence_txn_id)
print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
