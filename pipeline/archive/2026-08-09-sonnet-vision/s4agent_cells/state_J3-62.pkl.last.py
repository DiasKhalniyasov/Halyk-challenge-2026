
import pandas as pd

cov = {"name": "Maximum Consulting Services to EBITDA", "formula": "cat('consulting') / (cat('revenue') - cat('opex'))", "compliance_op": "<=", "threshold": "0.20", "applies_if": None, "period": ["2025-01-01", "2025-12-31"]}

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
period = (pd.Timestamp(cov["period"][0]), pd.Timestamp(cov["period"][1]))

# adjustments already reflected in category data (Kazyna already 'consulting', Sairam stays 'consulting' - reclass to opex rejected)
# note: no set_amount/exclude adjustments apply to this scenario's rows.
adjustments_touched = set()
# reclass adjustment matched Kazyna Brand Studio LLP amount 217695.10 -> already consulting in data => touched
kaz = df[(df.counterparty=="Kazyna Brand Studio LLP") & (abs(abs(df.amount)-217695.10)<1)]
adjustments_touched.update(kaz.txn_id.tolist())

def cat(name, frame=None):
    f = df if frame is None else frame
    m = f[(f.category==name) & (f.date>=period[0]) & (f.date<=period[1])]
    return m.amount.abs().sum()

def rp(frame=None):
    return 0.0  # no related parties (table empty)

ext_values = {"guarantees_outstanding": 1743286.47}
def ext(k):
    return ext_values[k]

raw = eval(cov["formula"], {}, {"cat": cat, "rp": rp, "ext": ext})
threshold = float(cov["threshold"])
op = cov["compliance_op"]
applies = True if cov["applies_if"] is None else eval(cov["applies_if"], {}, {"cat":cat,"rp":rp,"ext":ext})

import operator
ops = {"<=":operator.le, "<":operator.lt, ">=":operator.ge, ">":operator.gt}
compliant = ops[op](raw, threshold) if applies else True
status = "COMPLIANT" if compliant else "BREACH"

print("formula:", cov["formula"])
print("cat(consulting)=", cat("consulting"))
print("cat(revenue)=", cat("revenue"))
print("cat(opex)=", cat("opex"))
print("raw value=", raw, "threshold=", threshold, "op=", op, "applies=", applies)
print("status=", status)

# counterfactual loop over every txn included in metric numerator/denominator
included = df[df.category.isin(["consulting","revenue","opex"]) & (df.date>=period[0]) & (df.date<=period[1])]
flip_table = []
for _, r in included.iterrows():
    df2 = df[df.txn_id != r.txn_id]
    def cat2(name, f=df2):
        m = f[(f.category==name) & (f.date>=period[0]) & (f.date<=period[1])]
        return m.amount.abs().sum()
    raw2 = eval(cov["formula"], {}, {"cat": cat2, "rp": rp, "ext": ext})
    compliant2 = ops[op](raw2, threshold) if applies else True
    status2 = "COMPLIANT" if compliant2 else "BREACH"
    flipped = status2 != status
    flip_table.append((r.txn_id, r.category, r.amount, raw2, status2, flipped, r.txn_id in adjustments_touched))

for t in flip_table:
    print(t)

# tie-break selection
flippers = [t for t in flip_table if t[5]]
print("flippers:", flippers)

def tie_key(t):
    txn_id, category, amount, raw2, status2, flipped, touched = t
    # priority1: touched by final-audit adjustment
    p1 = 0 if touched else 1
    # priority2: contributes to numerator (consulting)
    p2 = 0 if category=="consulting" else 1
    p3 = -abs(amount)
    return (p1,p2,p3)

evidence_txn = None
if flippers:
    flippers.sort(key=tie_key)
    evidence_txn = flippers[0][0]

print("evidence_txn_id:", evidence_txn)

# addback gate: no *_addback categories/include adjustments feed into this formula (consulting/revenue/opex only)
addback_gate_note = "No *_addback category adjustments apply to this formula (only consulting/revenue/opex used); addback guard trivially satisfied."
print(addback_gate_note)

actual = round(raw, 2)
print("actual=", actual)
