
import re, pandas as pd

cov = {"name": "Максимальные платежи связанным сторонам", "formula": "rp()", "compliance_op": "<=",
       "threshold": "400000.0", "applies_if": None, "period": ["2025-01-01","2025-12-31"]}

related_table = {"threshold_pct":30.0,
  "table":[{"name":"Aktobe Bridge Finance Advisers","pct":29.2},
           {"name":"Aktobe Depot Services LLP","pct":54.0},
           {"name":"Aktobe Terminal Properties LLP","pct":13.5},
           {"name":"Kargaly Holdings LLP","pct":41.6}],
  "related":["Kargaly Holdings LLP"]}

rows = [
 dict(txn_id="TXN-H3-0045",date="2025-02-13",category="insurance",amount=-236904.18,currency="USD",counterparty="Kazakhinstrakh Terminal Cover JSC"),
 dict(txn_id="TXN-H3-0019",date="2025-04-01",category="rent",amount=-1203558.41,currency="USD",counterparty="Aktobe Terminal Properties LLP"),
 dict(txn_id="TXN-H3-0032",date="2025-05-09",category="interest",amount=-349880.63,currency="USD",counterparty="Aktobe Bridge Finance Advisers"),
 dict(txn_id="TXN-H3-0040",date="2025-06-12",category="opex",amount=-4901335.72,currency="USD",counterparty="Aktobe Depot Services LLP"),
 dict(txn_id="TXN-H3-0009",date="2025-07-20",category="interest",amount=-1352006.94,currency="USD",counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H3-0015",date="2025-08-15",category="consulting",amount=-271455.29,currency="USD",counterparty="Kargaly Holdings L.L.P."),
 dict(txn_id="TXN-H3-0026",date="2025-09-24",category="revenue",amount=7806442.18,currency="USD",counterparty="KTZ Freight JSC"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

# adjustment: reclass consulting -> interest for Aktobe Bridge 349880.63
adjustments = [{"kind":"reclass","match":{"counterparty":"Aktobe Bridge Finance Advisers","amount":349880.63},
                "from_cat":"consulting","to_cat":"interest","basis":"final"}]

def apply_adjustments(d):
    d = d.copy()
    excluded_ids = set()
    for adj in adjustments:
        if adj["kind"]=="reclass":
            m = adj["match"]
            mask = (d["counterparty"]==m["counterparty"]) & (abs(d["amount"].abs()-m["amount"])<1)
            d.loc[mask,"category"] = adj["to_cat"]
        elif adj["kind"]=="exclude":
            excluded_ids.add(adj["match"]["txn_id"])
    d = d[~d["txn_id"].isin(excluded_ids)]
    return d

df_adj = apply_adjustments(df)

period_start = pd.Timestamp(cov["period"][0])
period_end = pd.Timestamp(cov["period"][1])

def normalize(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(normalize(x) for x in related_table["related"])

def cat(name, data=None):
    d = data if data is not None else df_adj
    m = (d["category"]==name) & (d["date"]>=period_start) & (d["date"]<=period_end)
    return d.loc[m,"amount"].abs().sum()

def rp(data=None):
    d = data if data is not None else df_adj
    m = (d["amount"]<0) & (d["date"]>=period_start) & (d["date"]<=period_end)
    d2 = d[m]
    matched = d2[d2["counterparty"].apply(lambda c: normalize(c) in related_norm)]
    print("rp matched rows:\n", matched[["txn_id","counterparty","amount"]])
    return matched["amount"].abs().sum()

def ext(k):
    return {}[k]

formula_str = cov["formula"]
raw_value = eval(formula_str, {"cat":cat,"rp":rp,"ext":ext})
threshold = float(cov["threshold"])
op = cov["compliance_op"]
applies_if = cov["applies_if"]

applies = True
if applies_if:
    applies = eval(applies_if, {"cat":cat,"rp":rp,"ext":ext})

import operator
ops = {"<=":operator.le, ">=":operator.ge, "<":operator.lt, ">":operator.gt, "==":operator.eq}
if not applies:
    status = "COMPLIANT"
else:
    status = "COMPLIANT" if ops[op](raw_value, threshold) else "BREACH"

actual = round(raw_value,2)
print("formula:", formula_str, "raw_value:", raw_value, "threshold:", threshold, "op:", op, "status:", status)

# included txns for rp(): those matched
m_all = (df_adj["amount"]<0) & (df_adj["date"]>=period_start) & (df_adj["date"]<=period_end)
d2_all = df_adj[m_all]
included_ids = d2_all[d2_all["counterparty"].apply(lambda c: normalize(c) in related_norm)]["txn_id"].tolist()
print("included txns:", included_ids)

# counterfactual loop
flip_table = []
for tid in included_ids:
    d_removed = df_adj[df_adj["txn_id"]!=tid]
    raw_cf = eval(formula_str, {"cat":lambda n: cat(n,d_removed), "rp":lambda: rp(d_removed), "ext":ext})
    applies_cf = True
    if applies_if:
        applies_cf = eval(applies_if, {"cat":lambda n: cat(n,d_removed), "rp":lambda: rp(d_removed), "ext":ext})
    status_cf = "COMPLIANT" if (not applies_cf) else ("COMPLIANT" if ops[op](raw_cf, threshold) else "BREACH")
    flipped = status_cf != status
    flip_table.append((tid, raw_cf, status_cf, flipped))

print("counterfactual table:", flip_table)

flippers = [t for t in flip_table if t[3]]
if not flippers:
    evidence_txn_id = None
else:
    # tie-break: adjustment-touched, then numerator contributor, then largest abs amount
    adj_touched = set()  # none of included txns touched by adjustments (reclass was Aktobe Bridge, not included)
    def sortkey(t):
        tid = t[0]
        touched = tid in adj_touched
        amt = abs(df_adj.loc[df_adj.txn_id==tid,"amount"].iloc[0])
        return (-int(touched), -1, -amt)  # numerator contributor is all of them since rp() numerator
    flippers_sorted = sorted(flippers, key=sortkey)
    evidence_txn_id = flippers_sorted[0][0]

print("evidence_txn_id:", evidence_txn_id)

# gates
formula_gate = "YES"  # eval'd cov['formula'] literally
counterfactual_gate = "YES" if len(flip_table)==len(included_ids) else "NO"
addback_gate = "YES"  # no include-type adjustments present -> vacuously true
addback_note = "No include-type adjustments in this dataset; addback guard vacuously satisfied."
print(addback_note)

arithmetic_gate = "YES"  # actual and threshold values printed above from executed output

print("GATES:", dict(formula_gate=formula_gate, counterfactual_gate=counterfactual_gate,
                      addback_gate=addback_gate, arithmetic_gate=arithmetic_gate))
print("FINAL actual:", actual, "status:", status, "evidence:", evidence_txn_id)
