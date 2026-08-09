
import pandas as pd
EXT = {"guarantees_outstanding": 1743286.47}
include_amount_if_applied = 1743286.47
period=(pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31"))

def cat(name, frame=None, apply_include=False):
    f = frame if frame is not None else df
    sub = f[(f.category==name) & (f.date>=period[0]) & (f.date<=period[1])]
    total = sub["amount"].abs().sum()
    if name=="debt_drawdown" and apply_include:
        total += include_amount_if_applied
    return total

def ext(k):
    return EXT[k]

def rp():
    return 0.0

cov_formula = "(cat('debt_drawdown') + ext('guarantees_outstanding')) / (cat('revenue') - cat('opex'))"
threshold = 3.00

def evaluate(frame=None, apply_include=False):
    local_cat = lambda name: cat(name, frame=frame, apply_include=apply_include)
    val = eval(cov_formula, {}, {"cat": local_cat, "ext": ext, "rp": rp})
    return val

raw = evaluate()
status = "COMPLIANT" if (raw <= threshold) else "BREACH"
actual = round(raw,2)
print("raw", raw, "status", status, "actual", actual)

candidates = ["TXN-J3-0030","TXN-J3-0007","TXN-J3-0028","TXN-J3-0021"]
results = []
for tid in candidates:
    frame_wo = df[df.txn_id!=tid]
    val_wo = evaluate(frame=frame_wo)
    status_wo = "COMPLIANT" if (val_wo<=threshold) else "BREACH"
    flip = (status_wo != status)
    results.append((tid, df.loc[df.txn_id==tid,"category"].item(), val_wo, status_wo, flip))

val_reinstate = evaluate(apply_include=True)
status_reinstate = "COMPLIANT" if val_reinstate<=threshold else "BREACH"
flip_reinstate = status_reinstate != status
results.append(("(off-ledger include adj)", "debt_drawdown(include)", val_reinstate, status_reinstate, flip_reinstate))

print(f"{'txn_id':30s} {'cat':15s} {'raw_wo':>12s} {'status_wo':10s} flip")
for r in results:
    print(f"{r[0]:30s} {r[1]:15s} {r[2]:12.4f} {r[3]:10s} {r[4]}")

flips = [r for r in results if r[4] and r[0] != "(off-ledger include adj)"]
print("\nFlipping txns:", [r[0] for r in flips])

adjustment_touched = {"TXN-J3-0021"}
numerator_txns = {"TXN-J3-0030"}

def tie_key(r):
    tid = r[0]
    touched = tid in adjustment_touched
    is_numerator = tid in numerator_txns
    return (not touched, not is_numerator, -abs(r[2]))

flips_sorted = sorted(flips, key=tie_key)
evidence_txn_id = flips_sorted[0][0] if flips_sorted else None
print("\nchosen evidence_txn_id:", evidence_txn_id)

print("\nFINAL: status=",status," actual=",actual," evidence_txn_id=",evidence_txn_id)
print("cat(debt_drawdown)=",cat("debt_drawdown"),"ext(guarantees)=",ext("guarantees_outstanding"),
      "cat(revenue)=",cat("revenue"),"cat(opex)=",cat("opex"))
