
import pandas as pd

cov = {"name": "Minimum Quarterly Revenue", "formula": "min(cat('revenue_q1'), cat('revenue_q2'), cat('revenue_q3'), cat('revenue_q4'))", "compliance_op": ">=", "threshold": "4000000.0", "applies_if": None, "period": ["2025-01-01", "2025-12-31"]}

rows = [
("TXN-X1-0044","2025-02-11","marketing",-411236.09,"USD","Astana Agro Media LLP"),
("TXN-X1-0071","2025-03-18","revenue_q1",5118342.61,"USD","Kostanay Grain Exchange JSC"),
("TXN-X1-0055","2025-04-22","consulting",-641882.35,"USD","Turgai Capital Partners LLP"),
("TXN-X1-0012","2025-05-09","capex",-3176842.15,"USD","Ural Silo Engineering LLP"),
("TXN-X1-0081","2025-05-30","consulting",-297164.58,"USD","Sarybel Logistics Group LLP"),
("TXN-X1-0034","2025-06-24","revenue_q2",4857206.33,"USD","Aral Agro Trading LLP"),
("TXN-X1-0037","2025-07-08","consulting",-1286431.94,"USD","Kostanay Silo Services LLP"),
("TXN-X1-0067","2025-08-21","capex",-1643207.68,"USD","Steppe Rail Wagons LLP"),
("TXN-X1-0058","2025-09-16","revenue_q3",4733918.07,"USD","Ertis Milling Company LLP"),
("TXN-X1-0042","2025-10-14","consulting",-966318.27,"USD","Turgai Elevator Assets LLP"),
("TXN-X1-0022","2025-11-27","revenue_q4",3237455.82,"USD","Turan Export Terminal LLP"),
("TXN-X1-0090","2025-12-19","other",1412673.49,"USD","Baikonur Freight Forwarding LLP"),
]
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"] = pd.to_datetime(df["date"])

# adjustments
adjustments = [
 {"kind":"reclass","match":{"counterparty":"Kostanay Silo Services LLP","amount":1286431.94},"from_cat":"consulting","to_cat":"capex","basis":"final"},
 {"kind":"exclude","txn_id":"TXN-X1-0090","from_cats":["revenue_q4"],"actual_category_of_txn":"other","basis":"final"},
]

def apply_adjustments(df, excluded_ids=None):
    excluded_ids = excluded_ids or set()
    d = df.copy()
    d = d[~d["txn_id"].isin(excluded_ids)]
    for adj in adjustments:
        if adj["kind"]=="reclass":
            m = adj["match"]
            mask = (d["counterparty"]==m["counterparty"]) & (abs(d["amount"]-m["amount"])<1)
            d.loc[mask,"category"] = adj["to_cat"]
        elif adj["kind"]=="exclude":
            d = d[d["txn_id"]!=adj["txn_id"]]
    return d

period_start = pd.Timestamp(cov["period"][0])
period_end = pd.Timestamp(cov["period"][1])

def cat_factory(d):
    def cat(name):
        sub = d[(d["category"]==name) & (d["date"]>=period_start) & (d["date"]<=period_end)]
        return sub["amount"].abs().sum()
    return cat

def rp_factory(d):
    def rp(*args, **kwargs):
        return 0.0  # not used in this covenant
    return rp

def ext(k):
    return {}.get(k)

base_df = apply_adjustments(df)
cat = cat_factory(base_df)
rp = rp_factory(base_df)

raw_value = eval(cov["formula"], {}, {"cat":cat,"rp":rp,"ext":ext,"min":min,"max":max,"sum":sum,"abs":abs})
threshold = float(cov["threshold"])
op = cov["compliance_op"]
applies_if_val = True if cov["applies_if"] is None else eval(cov["applies_if"], {}, {"cat":cat,"rp":rp,"ext":ext})

def compare(v, op, t):
    if op==">=": return v>=t
    if op==">": return v>t
    if op=="<=": return v<=t
    if op=="<": return v<t
    if op=="==": return v==t

if not applies_if_val:
    status = "COMPLIANT"
else:
    status = "COMPLIANT" if compare(raw_value, op, threshold) else "BREACH"

print("formula:", cov["formula"])
print("Q1:", cat("revenue_q1"), "Q2:", cat("revenue_q2"), "Q3:", cat("revenue_q3"), "Q4:", cat("revenue_q4"))
print("raw_value:", raw_value, "threshold:", threshold, "op:", op, "status:", status)

# counterfactual loop
# included txns: all txns in base_df with category in revenue_q1..q4 (contributing to metric)
# plus adjustment-touched txns (TXN-X1-0090 exclude, TXN-X1-0037 reclass) even if not directly in formula categories
included = base_df[base_df["category"].isin(["revenue_q1","revenue_q2","revenue_q3","revenue_q4"])]["txn_id"].tolist()
adjustment_touched = ["TXN-X1-0090","TXN-X1-0037"]

flip_table = []
for tid in set(included):
    d2 = apply_adjustments(df, excluded_ids={tid})
    cat2 = cat_factory(d2)
    v2 = eval(cov["formula"], {}, {"cat":cat2,"rp":rp,"ext":ext,"min":min,"max":max,"sum":sum,"abs":abs})
    ai2 = True if cov["applies_if"] is None else eval(cov["applies_if"], {}, {"cat":cat2,"rp":rp,"ext":ext})
    st2 = "COMPLIANT" if (not ai2) else ("COMPLIANT" if compare(v2, op, threshold) else "BREACH")
    flipped = st2 != status
    flip_table.append((tid,"remove",v2,st2,flipped))

# for adjustment-touched exclude txn, invert = reinstate it
d3 = df.copy()
# reinstate TXN-X1-0090: apply reclass adjustment only, skip exclude
d3_adj = [a for a in adjustments if a["txn_id"] != "TXN-X1-0090"] if False else None
def apply_adjustments_reinstate(df):
    d = df.copy()
    for adj in adjustments:
        if adj["kind"]=="reclass":
            m = adj["match"]
            mask = (d["counterparty"]==m["counterparty"]) & (abs(d["amount"]-m["amount"])<1)
            d.loc[mask,"category"] = adj["to_cat"]
        # skip exclude -> reinstate
    return d

d3 = apply_adjustments_reinstate(df)
cat3 = cat_factory(d3)
v3 = eval(cov["formula"], {}, {"cat":cat3,"rp":rp,"ext":ext,"min":min,"max":max,"sum":sum,"abs":abs})
ai3 = True if cov["applies_if"] is None else eval(cov["applies_if"], {}, {"cat":cat3,"rp":rp,"ext":ext})
st3 = "COMPLIANT" if (not ai3) else ("COMPLIANT" if compare(v3, op, threshold) else "BREACH")
flip3 = st3 != status
flip_table.append(("TXN-X1-0090","reinstate",v3,st3,flip3))

print("\nCounterfactual flip table:")
for row in flip_table:
    print(row)

flips = [r for r in flip_table if r[4]]
print("\nFlipping txns:", flips)

evidence_txn_id = None
if flips:
    # tie-break: (1) adjustment-touched, (2) numerator contributor, (3) largest abs amount
    def sortkey(r):
        tid = r[0]
        touched = tid in adjustment_touched
        # numerator contribution = amount of txn
        amt = df.loc[df["txn_id"]==tid,"amount"].abs().values[0]
        return (not touched, -amt)
    flips_sorted = sorted(flips, key=sortkey)
    evidence_txn_id = flips_sorted[0][0]

print("evidence_txn_id:", evidence_txn_id)

# addback gate: no include-type adjustments present
include_adjs = [a for a in adjustments if a["kind"]=="include"]
addback_gate = "YES" if len(include_adjs)==0 else "CHECK"
print("include adjustments:", include_adjs, "-> addback_gate:", addback_gate)

actual = round(raw_value, 2)
print("\nFINAL actual:", actual, "status:", status)
