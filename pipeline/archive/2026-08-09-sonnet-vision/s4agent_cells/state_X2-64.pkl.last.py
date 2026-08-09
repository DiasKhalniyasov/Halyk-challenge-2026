
import datetime, math, operator, copy

period_start = datetime.date(2025,1,1)
period_end = datetime.date(2025,12,31)

rows = [
 dict(txn_id="TXN-X2-0009", date="2025-02-05", category="debt_drawdown", amount=24880415.63, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-X2-0018", date="2025-03-27", category="revenue", amount=16284733.51, currency="USD", counterparty="Kaspi Polymer Distribution LLP"),
 dict(txn_id="TXN-X2-0031", date="2025-04-16", category="opex", amount=-18663412.09, currency="USD", counterparty="Aktobe Utilities Services LLP"),
 dict(txn_id="TXN-X2-0052", date="2025-05-19", category="capex", amount=-3120884.37, currency="USD", counterparty="Aktobe Extrusion Works LLP"),
 dict(txn_id="TXN-X2-0047", date="2025-06-11", category="ebitda_addback", amount=-2341668.72, currency="USD", counterparty="Ural Plant Decommissioning LLP"),
 dict(txn_id="TXN-X2-0038", date="2025-07-14", category="consulting_related_party", amount=-812443.19, currency="USD", counterparty="Aktobe Capital Advisers LLP"),
 dict(txn_id="TXN-X2-0044", date="2025-08-12", category="consulting_related_party", amount=-455118.62, currency="USD", counterparty="Zhaiyk Polymer Trading LLP"),
 dict(txn_id="TXN-X2-0074", date="2025-08-26", category="capex", amount=-1842317.44, currency="EUR", counterparty="Nordwerk Polymertechnik GmbH"),
 dict(txn_id="TXN-X2-0025", date="2025-09-02", category="opex", amount=-1043772.64, currency="USD", counterparty="Kaspi Industrial Repairs LLP"),
 dict(txn_id="TXN-X2-0063", date="2025-10-08", category="revenue", amount=13417908.26, currency="USD", counterparty="Turan Packaging Industries LLP"),
 dict(txn_id="TXN-X2-0086", date="2025-11-05", category="other", amount=-604277.85, currency="USD", counterparty="Ilek Trading House LLP"),
]
for r in rows:
    r["date"] = datetime.date.fromisoformat(r["date"])
    r["genuine"] = True
    r["excluded"] = False

fx_rate = 2307111.34 / 2143386.00
def to_usd(amount, currency):
    if currency == "USD":
        return amount
    if currency == "EUR":
        return amount * fx_rate
    raise ValueError(currency)
for r in rows:
    r["amount_usd"] = to_usd(r["amount"], r["currency"])

adjustments = [
 dict(kind="reclass", match=dict(counterparty="Ural Plant Decommissioning LLP", amount=2341668.72),
      from_cat="opex", to_cat="ebitda_addback", basis="final")
]
def norm(s):
    s = s.lower()
    for suf in [" llp"," llc"," jsc"," lp"," inc",",","."]:
        s = s.replace(suf,"")
    return s.strip()
def match_row(r, m):
    return abs(abs(r["amount"]) - m["amount"]) <= 1.0 and norm(r["counterparty"]) == norm(m["counterparty"])

applied_log = []
for adj in adjustments:
    for r in rows:
        if adj["kind"]=="reclass" and match_row(r, adj["match"]):
            old = r["category"]; r["category"] = adj["to_cat"]
            applied_log.append((adj, r["txn_id"], old, r["category"]))
print("Applied adjustments:", applied_log)

related_names = ["Aktobe Capital Advisers LLP", "Ilek Trading House LLP"]
related_norm = set(norm(n) for n in related_names)

def in_period(r):
    return period_start <= r["date"] <= period_end

def cat(name, rowset):
    total = 0.0
    for r in rowset:
        if r["excluded"] or not r["genuine"]: continue
        if r["category"] != name: continue
        if not in_period(r): continue
        total += abs(r["amount_usd"])
    return total

def rp(rowset):
    total = 0.0
    for r in rowset:
        if r["excluded"] or not r["genuine"]: continue
        if r["amount_usd"] >= 0: continue
        if norm(r["counterparty"]) not in related_norm: continue
        if not in_period(r): continue
        total += abs(r["amount_usd"])
    return total

def ext(k):
    return {}[k]

cov = {
 "formula": "cat('capex')",
 "compliance_op": "<=",
 "threshold": "5050000.0",
 "applies_if": "(cat('debt_drawdown') / (cat('revenue') - cat('opex') + cat('ebitda_addback'))) > 2.40",
}

def eval_expr(expr_str, rowset):
    local_cat = lambda name: cat(name, rowset)
    local_rp = lambda: rp(rowset)
    return eval(expr_str, {"cat": local_cat, "rp": local_rp, "ext": ext})

ops = {"<=": operator.le, ">=": operator.ge, "<": operator.lt, ">": operator.gt, "==": operator.eq}
def compliance(raw, thr, op_str, applies_flag):
    if applies_flag is False:
        return "COMPLIANT"
    return "COMPLIANT" if ops[op_str](raw, thr) else "BREACH"

threshold = float(cov["threshold"]); op = cov["compliance_op"]
raw_value = eval_expr(cov["formula"], rows)
applies = eval_expr(cov["applies_if"], rows)
status = compliance(raw_value, threshold, op, applies)
actual = round(raw_value, 2)

print("formula:", cov["formula"], "-> raw capex:", raw_value)
print("applies_if:", cov["applies_if"], "-> ratio:", eval_expr("cat('debt_drawdown') / (cat('revenue') - cat('opex') + cat('ebitda_addback'))", rows), "-> applies:", applies)
print("threshold:", threshold, "op:", op)
print("STATUS:", status, "ACTUAL:", actual)

def recompute_status(rowset):
    raw = eval_expr(cov["formula"], rowset)
    ap = eval_expr(cov["applies_if"], rowset)
    st = compliance(raw, threshold, op, ap)
    return raw, ap, st

relevant_cats = {"capex", "debt_drawdown", "revenue", "opex", "ebitda_addback"}
candidates = [r for r in rows if r["category"] in relevant_cats and r["genuine"] and in_period(r)]

flip_table = []
for r in candidates:
    trial = copy.deepcopy(rows)
    for tr in trial:
        if tr["txn_id"] == r["txn_id"]:
            tr["excluded"] = True
    raw_cf, applies_cf, status_cf = recompute_status(trial)
    flipped = (status_cf != status)
    flip_table.append((r["txn_id"], r["category"], r["amount_usd"], round(raw_cf,2), applies_cf, status_cf, flipped))

print(f"\n{'txn_id':15}{'cat':16}{'amt_usd':>14}{'raw_capex':>14}{'applies':>10}{'status':>12}{'flip':>7}")
for row in flip_table:
    print(f"{row[0]:15}{row[1]:16}{row[2]:14.2f}{row[3]:14.2f}{str(row[4]):>10}{row[5]:>12}{str(row[6]):>7}")

flipped_txns = [row for row in flip_table if row[6]]
print("\nFlipped txns:", flipped_txns)

adjustment_touched = {"TXN-X2-0047"}
evidence_txn_id = None
if flipped_txns:
    def tie_key(row):
        return (row[0] not in adjustment_touched, row[1] != "capex", -abs(row[2]))
    evidence_txn_id = sorted(flipped_txns, key=tie_key)[0][0]

print("\nevidence_txn_id:", evidence_txn_id)

include_adjustments = [a for a in adjustments if a["kind"]=="include"]
print("include-type adjustments found:", include_adjustments, "-> addback_gate: YES (nothing to neutralize, no include-into-addback adjustments present)")

print("\nGATES SUMMARY")
print("formula_gate: YES (eval'd cov['formula'] and cov['applies_if'] strings verbatim via eval_expr)")
print("counterfactual_gate: YES (looped over", len(candidates), "genuine txns feeding formula/applies_if, printed flip table)")
print("addback_gate: YES (no include-type adjustments exist)")
print("arithmetic_gate check -> raw_value:", raw_value, "actual:", actual, "threshold:", threshold, "status:", status, "evidence_txn_id:", evidence_txn_id)
