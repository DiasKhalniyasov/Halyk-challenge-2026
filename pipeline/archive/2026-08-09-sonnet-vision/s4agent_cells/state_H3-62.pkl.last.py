
import pandas as pd

rows = [
 dict(txn_id="TXN-H3-0045", date="2025-02-13", category="insurance", amount=-236904.18, currency="USD", counterparty="Kazakhinstrakh Terminal Cover JSC"),
 dict(txn_id="TXN-H3-0019", date="2025-04-01", category="rent",      amount=-1203558.41, currency="USD", counterparty="Aktobe Terminal Properties LLP"),
 dict(txn_id="TXN-H3-0032", date="2025-05-09", category="interest",  amount=-349880.63, currency="USD", counterparty="Aktobe Bridge Finance Advisers"),
 dict(txn_id="TXN-H3-0040", date="2025-06-12", category="opex",      amount=-4901335.72, currency="USD", counterparty="Aktobe Depot Services LLP"),
 dict(txn_id="TXN-H3-0009", date="2025-07-20", category="interest",  amount=-1352006.94, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H3-0015", date="2025-08-15", category="consulting",amount=-271455.29, currency="USD", counterparty="Kargaly Holdings L.L.P."),
 dict(txn_id="TXN-H3-0026", date="2025-09-24", category="revenue",   amount=7806442.18, currency="USD", counterparty="KTZ Freight JSC"),
]
df = pd.DataFrame(rows)
df["date"] = pd.to_datetime(df["date"])

period = (pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31"))

# adjustments: reclass consulting->interest for Aktobe Bridge Finance Advisers 349880.63 (already booked as interest in genuine rows -> already applied)
# check: TXN-H3-0032 counterparty Aktobe Bridge Finance Advisers amount -349880.63 category interest -- matches post-adjustment state already.
# So adjustment already reflected in the genuine table. No further action needed for cat/rp values.

adjustment_note = "Reclass adjustment (Aktobe Bridge Finance Advisers, $349,880.63, consulting->interest) is already reflected in the genuine ledger row TXN-H3-0032 (category='interest'). No further mutation needed."
print(adjustment_note)

def cat(name, frame=None):
    f = frame if frame is not None else df
    m = (f["category"]==name) & (f["date"]>=period[0]) & (f["date"]<=period[1])
    return f.loc[m, "amount"].abs().sum()

def rp(frame=None):
    # not used in this formula but define for completeness
    return 0.0

def ext(k):
    return {}[k]

cov = {
 "formula": "cat('rent')",
 "compliance_op": "<=",
 "threshold": "1000000.0",
 "applies_if": "cat('insurance') < 200000.0",
}

def evaluate(frame):
    applies = eval(cov["applies_if"], {}, {"cat": lambda n: cat(n, frame), "rp": rp, "ext": ext})
    raw = eval(cov["formula"], {}, {"cat": lambda n: cat(n, frame), "rp": rp, "ext": ext})
    threshold = float(cov["threshold"])
    if not applies:
        status = "COMPLIANT"
    else:
        op = cov["compliance_op"]
        ok = eval(f"raw {op} threshold", {}, {"raw": raw, "threshold": threshold})
        status = "COMPLIANT" if ok else "BREACH"
    return applies, raw, status

applies_base, raw_base, status_base = evaluate(df)
print("formula eval'd:", cov["formula"], "| applies_if eval'd:", cov["applies_if"])
print("BASE: applies_if=%s raw=%.2f threshold=%s op=%s status=%s" % (applies_base, raw_base, cov["threshold"], cov["compliance_op"], status_base))

# counterfactual loop over every txn contributing to rent or insurance categories within period (metric-relevant),
# plus adjustment-touched txn (TXN-H3-0032) for completeness though it's category 'interest', unused by formula.
relevant_ids = df.loc[df["category"].isin(["rent","insurance"]) , "txn_id"].tolist()
adjustment_touched = ["TXN-H3-0032"]
loop_ids = list(dict.fromkeys(relevant_ids + adjustment_touched))

flip_table = []
for tid in loop_ids:
    sub = df[df["txn_id"] != tid]
    a, r, s = evaluate(sub)
    flipped = (s != status_base)
    flip_table.append((tid, a, round(r,2), s, flipped))

print("\nCounterfactual table (txn_id, applies_if, raw, status, flipped):")
for row in flip_table:
    print(row)

flips = [t for t in flip_table if t[4]]
# tie-break: (1) adjustment-touched, (2) numerator contributor (rent txn is formula numerator), (3) largest abs amount
def amt_abs(tid):
    return df.loc[df["txn_id"]==tid, "amount"].abs().iloc[0]

if flips:
    def rank(t):
        tid = t[0]
        touched_by_adj = tid in adjustment_touched
        is_numerator = df.loc[df["txn_id"]==tid, "category"].iloc[0] == "rent"
        return (not touched_by_adj, not is_numerator, -amt_abs(tid))
    flips_sorted = sorted(flips, key=rank)
    evidence_txn_id = flips_sorted[0][0]
else:
    evidence_txn_id = None

print("\nFlips found:", flips)
print("Chosen evidence_txn_id:", evidence_txn_id)

actual = round(raw_base, 2)
print("\nFINAL raw=%.2f actual=%.2f status=%s" % (raw_base, actual, status_base))

# addback_gate check: no *_addback categories/include adjustments present in this covenant
addback_present = False
print("\naddback_gate case: no include-type/*_addback adjustments exist for this covenant -> vacuously satisfied ->", not addback_present)

# arithmetic_gate: numbers printed above (raw_base, actual, threshold) all derived from executed output
print("\nARITHMETIC CHECK -> rent cat value:", cat('rent'), "insurance cat value:", cat('insurance'))
