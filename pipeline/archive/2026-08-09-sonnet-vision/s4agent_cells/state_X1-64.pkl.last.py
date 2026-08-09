
rows = [
 dict(txn_id="TXN-X1-0044", date="2025-02-11", category="marketing", amount=-411236.09, currency="USD", counterparty="Astana Agro Media LLP"),
 dict(txn_id="TXN-X1-0071", date="2025-03-18", category="revenue_q1", amount=5118342.61, currency="USD", counterparty="Kostanay Grain Exchange JSC"),
 dict(txn_id="TXN-X1-0055", date="2025-04-22", category="consulting", amount=-641882.35, currency="USD", counterparty="Turgai Capital Partners LLP"),
 dict(txn_id="TXN-X1-0012", date="2025-05-09", category="capex", amount=-3176842.15, currency="USD", counterparty="Ural Silo Engineering LLP"),
 dict(txn_id="TXN-X1-0081", date="2025-05-30", category="consulting", amount=-297164.58, currency="USD", counterparty="Sarybel Logistics Group LLP"),
 dict(txn_id="TXN-X1-0034", date="2025-06-24", category="revenue_q2", amount=4857206.33, currency="USD", counterparty="Aral Agro Trading LLP"),
 dict(txn_id="TXN-X1-0037", date="2025-07-08", category="consulting", amount=-1286431.94, currency="USD", counterparty="Kostanay Silo Services LLP"),
 dict(txn_id="TXN-X1-0067", date="2025-08-21", category="capex", amount=-1643207.68, currency="USD", counterparty="Steppe Rail Wagons LLP"),
 dict(txn_id="TXN-X1-0058", date="2025-09-16", category="revenue_q3", amount=4733918.07, currency="USD", counterparty="Ertis Milling Company LLP"),
 dict(txn_id="TXN-X1-0042", date="2025-10-14", category="consulting", amount=-966318.27, currency="USD", counterparty="Turgai Elevator Assets LLP"),
 dict(txn_id="TXN-X1-0022", date="2025-11-27", category="revenue_q4", amount=3237455.82, currency="USD", counterparty="Turan Export Terminal LLP"),
 dict(txn_id="TXN-X1-0090", date="2025-12-19", category="other", amount=1412673.49, currency="USD", counterparty="Baikonur Freight Forwarding LLP"),
]

adjustments = [
  {"kind":"reclass","match":{"counterparty":"Kostanay Silo Services LLP","amount":1286431.94},
   "from_cat":"consulting","to_cat":"capex","basis":"final"},
  {"kind":"exclude","txn_id":"TXN-X1-0090","from_cats":["revenue_q4"]},
]

related = ["Turgai Capital Partners, LLP"]
period_start, period_end = "2025-01-01","2025-12-31"

def in_period(d):
    return period_start <= d <= period_end

def apply_adjustments(rows, exclude_ids):
    out = []
    for r in rows:
        r = dict(r)
        if r["txn_id"] in exclude_ids:
            continue
        out.append(r)
    for adj in adjustments:
        if adj["kind"]=="reclass":
            for r in out:
                if r["counterparty"]==adj["match"]["counterparty"] and abs(abs(r["amount"])-adj["match"]["amount"])<1:
                    if r["category"]==adj["from_cat"]:
                        r["category"]=adj["to_cat"]
    return out

def build_dataset(force_include=None, force_exclude=None):
    exclude_ids = set()
    for adj in adjustments:
        if adj["kind"]=="exclude":
            if force_include==adj["txn_id"]:
                continue
            exclude_ids.add(adj["txn_id"])
    if force_exclude:
        exclude_ids.add(force_exclude)
    return apply_adjustments(rows, exclude_ids)

def cat_factory(dataset):
    def cat(name):
        s=0.0
        for r in dataset:
            if r["category"]==name and in_period(r["date"]):
                s+=abs(r["amount"])
        return s
    return cat

def norm_name(n):
    n=n.lower()
    for suf in ["llp","llc","jsc","lp","inc"]:
        n=n.replace(","," ").replace(suf,"")
    n="".join(ch for ch in n if ch.isalnum() or ch==" ")
    return " ".join(n.split())

related_norm = {norm_name(x) for x in related}

def rp_factory(dataset):
    def rp():
        s=0.0
        for r in dataset:
            if r["amount"]<0 and norm_name(r["counterparty"]) in related_norm and in_period(r["date"]):
                s+=abs(r["amount"])
        return s
    return rp

ext_vals = {}
def ext(k):
    return ext_vals[k]

formula = "cat('capex') / (cat('revenue_q1') + cat('revenue_q2') + cat('revenue_q3') + cat('revenue_q4'))"
applies_if_expr = "min(cat('revenue_q1'), cat('revenue_q2'), cat('revenue_q3'), cat('revenue_q4')) < 4000000.0"
threshold = 0.32

def compute(dataset):
    cat = cat_factory(dataset)
    rp = rp_factory(dataset)
    val = eval(formula, {}, {"cat":cat,"rp":rp,"ext":ext,"min":min,"max":max})
    applies = eval(applies_if_expr, {}, {"cat":cat,"rp":rp,"ext":ext,"min":min,"max":max})
    status = "COMPLIANT" if (not applies or val <= threshold) else "BREACH"
    return val, applies, status

base_dataset = build_dataset()
base_val, base_applies, base_status = compute(base_dataset)
actual = round(base_val,2)
print("formula:", formula)
print("applies_if:", applies_if_expr)
c = cat_factory(base_dataset)
print("base capex:", c('capex'), " revenues:", [c(f'revenue_q{i}') for i in range(1,5)])
print("base_val", base_val, "applies", base_applies, "status", base_status, "actual", actual)

included_txns = ["TXN-X1-0012","TXN-X1-0067","TXN-X1-0037","TXN-X1-0071","TXN-X1-0034","TXN-X1-0058","TXN-X1-0022"]
excluded_txns = ["TXN-X1-0090"]

flip_table = []
for tid in included_txns:
    ds = build_dataset(force_exclude=tid)
    val, applies, status = compute(ds)
    flipped = status != base_status
    flip_table.append((tid, "remove", round(val,6), applies, status, flipped))

for tid in excluded_txns:
    ds = build_dataset(force_include=tid)
    val, applies, status = compute(ds)
    flipped = status != base_status
    flip_table.append((tid, "reinstate", round(val,6), applies, status, flipped))

print("\nCounterfactual table (txn_id, action, val, applies, status, flipped):")
for row in flip_table:
    print(row)

flippers = [r for r in flip_table if r[5]]
print("\nflippers:", flippers)

# addback gate: check no addback-type includes exist
addback_includes = [a for a in adjustments if a["kind"]=="include" and "addback" in str(a).lower()]
print("\naddback-type include adjustments found:", addback_includes, "-> addback_gate case: none present, so vacuously satisfied")

# tie-break selection if multiple flippers
evidence = None
if flippers:
    # priority 1: touched by final-audit adjustment
    adj_touched_ids = {"TXN-X1-0037","TXN-X1-0090"}  # reclass target, exclude target
    p1 = [f for f in flippers if f[0] in adj_touched_ids]
    pool = p1 if p1 else flippers
    # priority 2: contributes to numerator (capex) 
    numerator_ids = {"TXN-X1-0012","TXN-X1-0067","TXN-X1-0037"}
    p2 = [f for f in pool if f[0] in numerator_ids]
    pool2 = p2 if p2 else pool
    # priority 3: largest abs amount
    amt_map = {r["txn_id"]: abs(r["amount"]) for r in rows}
    pool2_sorted = sorted(pool2, key=lambda f: -amt_map[f[0]])
    evidence = pool2_sorted[0][0]
print("\nevidence_txn_id selected:", evidence)
