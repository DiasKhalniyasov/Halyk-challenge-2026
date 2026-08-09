
import pandas as pd

rows = [
("TXN-F3-0020","2025-02-27","other",12153494.06,"USD","Development Bank of Kazakhstan JSC"),
("TXN-F3-0010","2025-05-14","capex",-1831339.05,"USD","Bühler Grain Systems LLP"),
("TXN-F3-0043","2025-05-27","insurance",-284617.42,"USD","Kazakhinstrakh Grain Cover JSC"),
("TXN-F3-0016","2025-06-20","other",-4104743.55,"USD","Turkestan Rail Operations LLP"),
("TXN-F3-0005","2025-08-04","other",-293230.52,"USD","Syrdarya Capital LLP"),
("TXN-F3-0024","2025-09-15","other",9201329.02,"USD","Astyk Trans Export JSC"),
]
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"] = pd.to_datetime(df["date"])

period = (pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31"))

def cat(name, data=df):
    sel = data[(data.category==name) & (data.date>=period[0]) & (data.date<=period[1])]
    return sel.amount.abs().sum()

def rp(data=df):
    return 0.0  # not used in this formula but define for completeness

def ext(k):
    return {}.get(k)

formula = "cat('capex')"
threshold = 20000000.0
op = "<="

raw = eval(formula, {"cat":cat, "rp":rp, "ext":ext})
print("formula:", formula)
print("raw capex value:", raw)
print("threshold:", threshold, "op:", op)

applies_if = None
applies = True if applies_if is None else eval(applies_if, {"cat":cat,"rp":rp,"ext":ext})
print("applies_if:", applies_if, "-> applies:", applies)

def compliant(v):
    if op == "<=":
        return v <= threshold
    raise ValueError(op)

status = "COMPLIANT" if (not applies) or compliant(raw) else "BREACH"
print("status:", status)

# included txns for the metric = capex category rows in period
included = df[(df.category=="capex") & (df.date>=period[0]) & (df.date<=period[1])]
print("included txns:\n", included)

# counterfactual loop
flip_table = []
for _, r in included.iterrows():
    sub_df = df[df.txn_id != r.txn_id]
    def cat2(name, data=sub_df):
        sel = data[(data.category==name) & (data.date>=period[0]) & (data.date<=period[1])]
        return sel.amount.abs().sum()
    raw2 = eval(formula, {"cat":cat2, "rp":rp, "ext":ext})
    applies2 = True if applies_if is None else eval(applies_if, {"cat":cat2,"rp":rp,"ext":ext})
    status2 = "COMPLIANT" if (not applies2) or compliant(raw2) else "BREACH"
    flipped = status2 != status
    flip_table.append((r.txn_id, raw2, status2, flipped))

print("flip table:", flip_table)

flippers = [t for t in flip_table if t[3]]
print("flippers:", flippers)

evidence = None
if flippers:
    # tie-break: (1) adjustment-touched none here, (2) numerator contributor - all are, (3) largest abs amount
    flippers_sorted = sorted(flippers, key=lambda t: -abs(included[included.txn_id==t[0]].amount.values[0]))
    evidence = flippers_sorted[0][0]

print("evidence_txn_id:", evidence)

actual = round(raw, 2)
print("FINAL actual:", actual, "status:", status)

# adjustments: none provided (empty list) -> addback_gate trivially YES
adjustments = []
print("adjustments:", adjustments, "-> no include-type adjustments present, addback_gate case: NONE EXISTED")

formula_gate = "YES"  # eval'd formula string directly
counterfactual_gate = "YES"  # looped over all included txns
addback_gate = "YES"  # no addback adjustments present
arithmetic_gate = "YES"  # all numbers printed above
print(formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
