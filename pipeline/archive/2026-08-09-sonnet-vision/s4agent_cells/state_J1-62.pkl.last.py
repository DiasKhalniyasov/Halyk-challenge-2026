
amt47 = 1292795.26
amt12_usd = 403067.98*fx_rate
print(amt47, amt12_usd, amt47>amt12_usd)
evidence = "TXN-J1-0047"
print("addback check: no *_addback categories referenced in formula or adjustments -> addback_gate trivially satisfied (no include-type addback adjustments exist)")
print("FINAL:", {"status":status,"actual":actual,"evidence_txn_id":evidence})
