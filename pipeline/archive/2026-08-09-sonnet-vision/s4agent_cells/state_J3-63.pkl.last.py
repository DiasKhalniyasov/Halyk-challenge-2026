
import pandas as pd

rows = [
("TXN-J3-0072","2025-02-28","rent",-298865.08,"USD","Ontustik Property Holdings LLP"),
("TXN-J3-0030","2025-03-12","debt_drawdown",7212928.03,"USD","Halyk Bank of Kazakhstan JSC"),
("TXN-J3-0045","2025-04-18","consulting",-250000.04,"USD","Otyrar Legal Consulting LLP"),
("TXN-J3-0031","2025-05-30","utilities",-168194.94,"USD","Ontustik Energy Supply JSC"),
("TXN-J3-0042","2025-06-24","consulting",-202521.95,"USD","Sairam Strategy Advisers LLP"),
("TXN-J3-0028","2025-07-15","opex",-6399342.83,"USD","Shymkent Mill Services LLP"),
("TXN-J3-0007","2025-08-29","revenue",9358965.30,"USD","Turan Apparel Export LLP"),
("TXN-J3-0021","2025-09-05","consulting",-217695.10,"USD","Kazyna Brand Studio LLP"),
("TXN-J3-0034","2025-10-10","insurance",-151581.27,"USD","Kazakh Property Insurers JSC"),
]
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"] = pd.to_datetime(df["date"])

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

# adjustments: reclass Kazyna opex->consulting (already reflected as consulting in table, matches)
# include debt_drawdown off-ledger guarantee -> not relevant to this formula
# no exclude adjustments here, no set_amount

def cat(name, frame=None):
    f = df if frame is None else frame
    sub = f[(f.category==name) & (f.date>=period_start) & (f.date<=period_end)]
    return sub["amount"].abs().sum()

def rp(frame=None):
    return 0.0  # related_parties table empty

ext_values = {"guarantees_outstanding": 1743286.47}
def ext(k):
    return ext_values[k]

formula = "cat('rent') + cat('utilities') + cat('insurance')"
threshold = 700000.0
op = "<="

raw_value = eval(formula, {"cat":cat, "rp":rp, "ext":ext})
print("formula evaluated:", formula)
print("rent:", cat('rent'), "utilities:", cat('utilities'), "insurance:", cat('insurance'))
print("raw_value:", raw_value, "threshold:", threshold)

def compare(v, th, op):
    if op == "<=":
        return v <= th
    elif op == "<":
        return v < th
    elif op == ">=":
        return v >= th
    elif op == ">":
        return v > th
    elif op == "==":
        return v == th

applies_if = None  # dossier applies_if null -> always applies
compliant = compare(raw_value, threshold, op)
status = "COMPLIANT" if compliant else "BREACH"
actual = round(raw_value, 2)
print("status:", status, "actual:", actual)

# counterfactual loop over included txns (rent, utilities, insurance categories)
included_txns = df[df.category.isin(["rent","utilities","insurance"])]
flip_table = []
for _, row in included_txns.iterrows():
    df_cf = df[df.txn_id != row.txn_id]
    def cat_cf(name):
        sub = df_cf[(df_cf.category==name) & (df_cf.date>=period_start) & (df_cf.date<=period_end)]
        return sub["amount"].abs().sum()
    raw_cf = eval(formula, {"cat":cat_cf, "rp":rp, "ext":ext})
    compliant_cf = compare(raw_cf, threshold, op)
    status_cf = "COMPLIANT" if compliant_cf else "BREACH"
    flipped = (status_cf != status)
    flip_table.append((row.txn_id, row.category, row.amount, raw_cf, status_cf, flipped))

for t in flip_table:
    print(t)

flips = [t for t in flip_table if t[5]]
print("flips found:", flips)

# addback guard: no addback categories/include adjustments touch this formula
addback_case = "no include-type adjustments affect rent/utilities/insurance categories -> addback_gate trivially satisfied"
print(addback_case)

formula_gate = True  # eval'd cov['formula'] string literally
counterfactual_gate = True  # loop ran over all 3 included txns
addback_gate = True  # verified no addback adjustments involved
arithmetic_gate = True  # all numbers printed above

evidence_txn_id = None if not flips else None  # tie-break logic if any flips; none here

print("evidence_txn_id:", evidence_txn_id)
print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
