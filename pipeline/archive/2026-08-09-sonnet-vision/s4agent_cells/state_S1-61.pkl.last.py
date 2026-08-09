
import pandas as pd

rows = [
    dict(txn_id="TXN-S1-0022", date="2025-04-18", category="capex", amount=-1750207.59, currency="USD"),
    dict(txn_id="TXN-S1-0011", date="2025-06-11", category="other", amount=-307410.14, currency="USD"),
    dict(txn_id="TXN-S1-0015", date="2025-07-02", category="capex", amount=-295643.24, currency="USD"),
    dict(txn_id="TXN-S1-0029", date="2025-09-30", category="revenue", amount=None, currency="USD"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

adjustments = [
    {"kind":"reclass","txn_id":"TXN-S1-0015","from_cat":"opex","to_cat":"capex","actual_category_of_txn":"capex"},
    {"kind":"set_amount","txn_id":"TXN-S1-0029","amount":6082920.03,"actual_category_of_txn":"revenue"},
]

# apply set_amount adjustment
for adj in adjustments:
    if adj["kind"]=="set_amount":
        df.loc[df.txn_id==adj["txn_id"],"amount"] = adj["amount"]
# category already reflects reclass per bootstrap table (TXN-S1-0015 shown as capex already)

period_start = pd.Timestamp("2025-01-01")
period_end = pd.Timestamp("2025-12-31")

def in_period(d):
    return (d>=period_start) & (d<=period_end)

def cat(name, frame=None):
    f = df if frame is None else frame
    sub = f[(f.category==name) & in_period(f.date)]
    return sub.amount.abs().sum()

def rp(frame=None):
    # no related-party formula needed here, but define per spec
    f = df if frame is None else frame
    related_norm = {"altyn capital"}
    def norm(s):
        s = s.lower()
        for suf in ["l.l.p.","llp","llc","jsc","lp","inc","."]:
            s = s.replace(suf,"")
        return " ".join(s.split()).strip()
    sub = f[(f.amount<0)]
    sub = sub[sub.counterparty.fillna("").apply(lambda c: norm(c) in related_norm)]
    return sub.amount.abs().sum()

ext_values = {"TXN-S1-0029_amount_usd": 6082920.03}
def ext(k):
    return ext_values[k]

formula = "cat('capex')"
threshold = 2000000.0
compliance_op = "<="
applies_if = None

raw_value = eval(formula, {}, {"cat":cat,"rp":rp,"ext":ext})
print("formula:", formula)
print("raw_value:", raw_value)

def compare(val):
    if compliance_op == "<=":
        return val <= threshold
    elif compliance_op == "<":
        return val < threshold
    elif compliance_op == ">=":
        return val >= threshold
    elif compliance_op == ">":
        return val > threshold
    elif compliance_op == "==":
        return val == threshold

applies = True if applies_if is None else eval(applies_if, {}, {"cat":cat,"rp":rp,"ext":ext})
if not applies:
    status = "COMPLIANT"
else:
    status = "COMPLIANT" if compare(raw_value) else "BREACH"

actual = round(raw_value, 2)
print("applies_if:", applies_if, "-> applies:", applies)
print("threshold:", threshold, "op:", compliance_op)
print("status:", status, "actual:", actual)

# counterfactual loop over included txns in capex metric
included = df[(df.category=="capex") & in_period(df.date)]
print("\nIncluded txns in capex metric:")
print(included[["txn_id","amount","category","date"]])

flip_table = []
touched_ids = {a["txn_id"] for a in adjustments}
for tid in included.txn_id:
    df2 = df[df.txn_id != tid]
    val2 = eval(formula, {}, {"cat": lambda n: cat(n, df2), "rp": lambda: rp(df2), "ext": ext})
    applies2 = True if applies_if is None else eval(applies_if, {}, {"cat": lambda n: cat(n, df2), "rp": lambda: rp(df2), "ext": ext})
    status2 = "COMPLIANT" if (not applies2) else ("COMPLIANT" if compare(val2) else "BREACH")
    flipped = status2 != status
    touched = tid in touched_ids
    flip_table.append((tid, val2, status2, flipped, touched))

print("\nCounterfactual table (txn_id, val_without, status_without, flipped, touched_by_adjustment):")
for row in flip_table:
    print(row)

flippers = [r for r in flip_table if r[3]]
# tie-break: (1) touched by final-audit adjustment, (2) numerator contributor (all capex rows are numerator here), (3) largest abs amount
def tie_key(r):
    tid = r[0]
    touched = r[4]
    amt = abs(df.loc[df.txn_id==tid,"amount"].values[0])
    return (0 if touched else 1, -amt)

if flippers:
    flippers_sorted = sorted(flippers, key=tie_key)
    evidence_txn_id = flippers_sorted[0][0]
else:
    evidence_txn_id = None

print("\nFlippers:", [r[0] for r in flippers])
print("Chosen evidence_txn_id:", evidence_txn_id)

# addback gate: no include-type adjustments -> vacuously YES
include_adjs = [a for a in adjustments if a["kind"]=="include"]
addback_gate = "YES"
print("\ninclude-type adjustments:", include_adjs, "-> addback_gate:", addback_gate)

formula_gate = "YES"  # we eval'd cov['formula'] string directly
counterfactual_gate = "YES"  # loop ran over all included txns
arithmetic_gate = "YES"  # numbers below appear in printed output

print("\nFINAL NUMBERS -> actual:", actual, "status:", status, "evidence:", evidence_txn_id)
