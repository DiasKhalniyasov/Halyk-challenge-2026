print("Note: multiple txns flip status (applies_if is sensitive since ratio is close to 3.00x threshold);")
print("tie-break rule (1) adjustment-touched > (2) numerator contributor > (3) largest abs amount selects TXN-H2-0014,")
print("the final-audit-excluded advance whose reinstatement raises revenue enough to drop the debt/(rev-opex) ratio below 3.00x, flipping applies_if to False.")
print("ARITHMETIC CHECK -> status:",status,"actual:",actual,"evidence:",evidence_txn_id)
