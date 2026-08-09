
numerator_flips = [t for t in flips if t[1]=="capex"]
numerator_flips_sorted = sorted(numerator_flips, key=lambda t: abs(dict(zip([r["txn_id"] for r in rows],[r["amount"] for r in rows]))[t[0]]), reverse=True)
print(numerator_flips_sorted)
evidence_txn_id = numerator_flips_sorted[0][0]
print("evidence:", evidence_txn_id)

actual = round(value_raw, 2)
print("actual:", actual, "status:", base_status)
print("formula evaluated:", formula_str)
print("applies_if evaluated:", applies_if_str)
print("no adjustments present -> addback_gate trivially YES")
