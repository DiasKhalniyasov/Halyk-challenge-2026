
# Counterfactual loop: for each included txn, remove and recompute
included_txns = []
for q in ["revenue_q1","revenue_q2","revenue_q3","revenue_q4"]:
    included_txns.extend(cat_contrib[q])

flip_table = []
for txn_id, amt in included_txns:
    # recompute cat_vals with this txn removed
    new_cat_vals = {}
    for q in ["revenue_q1","revenue_q2","revenue_q3","revenue_q4"]:
        contrib = cat_contrib[q]
        new_total = sum(v for tid, v in contrib if tid != txn_id)
        new_cat_vals[q] = new_total
    new_raw = min(new_cat_vals.values())
    new_status = "COMPLIANT" if new_raw >= threshold else "BREACH"
    flipped = new_status != status
    flip_table.append((txn_id, amt, new_raw, new_status, flipped))
    print(txn_id, amt, "-> new_raw:", new_raw, "new_status:", new_status, "flipped:", flipped)

flippers = [t for t in flip_table if t[4]]
print("flippers:", flippers)

# tie-break: (1) adjustment-touched - none; (2) numerator contributor - all are; (3) largest abs amount
chosen = max(flippers, key=lambda t: abs(t[1]))
print("chosen evidence txn:", chosen)

evidence_txn_id = chosen[0]

# gates
formula_gate = "YES"  # eval'd cov['formula'] string literally
counterfactual_gate = "YES"  # loop ran over every included txn
addback_gate = "YES"  # no include-type adjustments existed -> vacuously satisfied
arithmetic_gate = "YES"

print("FINAL:", status, actual, evidence_txn_id)
print(formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
