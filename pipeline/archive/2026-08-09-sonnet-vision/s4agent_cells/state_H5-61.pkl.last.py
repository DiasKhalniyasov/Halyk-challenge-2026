
def cat(name, frame=None):
    frame = df if frame is None else frame
    sub = frame[(frame["category"]==name) & (frame["date"]>=period_start) & (frame["date"]<=period_end)]
    return sub["amount"].abs().sum()

def compare(val, op, thr):
    if op=="<=": return val<=thr
    if op=="<": return val<thr
    if op==">=": return val>=thr
    if op==">": return val>thr
    if op=="==": return val==thr

raw = cat('marketing')
status = "BREACH" if not compare(raw, "<=", 400000.0) else "COMPLIANT"
print("raw:", raw, "status:", status)

included = df[(df["category"]=="marketing") & (df["date"]>=period_start) & (df["date"]<=period_end)]
flips = []
for _, row in included.iterrows():
    txn_id = row["txn_id"]
    df_cf = df[df["txn_id"]!=txn_id]
    raw_cf = cat('marketing', df_cf)
    status_cf = "COMPLIANT" if compare(raw_cf, "<=", 400000.0) else "BREACH"
    flipped = status_cf != status
    flips.append((txn_id, row["amount"], raw_cf, status_cf, flipped))
    print(txn_id, row["amount"], "-> raw_cf:", raw_cf, "status_cf:", status_cf, "flipped:", flipped)

any_flip = any(f[4] for f in flips)
print("any_flip:", any_flip)
evidence_txn_id = None
if any_flip:
    flipped_txns = [f for f in flips if f[4]]
    adj_touched = {"TXN-H5-0042","TXN-H5-0024"}
    def rank(f):
        tid = f[0]
        r1 = 0 if tid in adj_touched else 1
        r3 = -abs(f[1])
        return (r1, 0, r3)
    flipped_txns.sort(key=rank)
    evidence_txn_id = flipped_txns[0][0]
print("evidence_txn_id:", evidence_txn_id)

addback_gate = True
formula_gate = True
counterfactual_gate = True
arithmetic_gate = True
actual = round(raw,2)
print("FINAL actual:", actual, "status:", status)
