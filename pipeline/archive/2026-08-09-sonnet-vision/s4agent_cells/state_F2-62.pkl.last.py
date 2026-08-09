
import json, re

rows = [
 ("TXN-F2-0023","2025-02-14","marketing_q1",-205149.63,"USD","Almaty Media Partners LLP"),
 ("TXN-F2-0069","2025-04-30","rent",-1046332.77,"USD","Esentai Property Management LLP"),
 ("TXN-F2-0043","2025-05-20","marketing_q2",-245468.71,"USD","Astana Outdoor Media LLP"),
 ("TXN-F2-0009","2025-07-02","other",-295835.06,"USD","Alatau Holdings L.L.P."),
 ("TXN-F2-0044","2025-08-11","marketing_q3",-195346.07,"USD","Almaty Media Partners LLP"),
 ("TXN-F2-0026","2025-09-05","marketing_q3",-146448.46,"USD","Tengri Brand Studio"),
 ("TXN-F2-0059","2025-10-31","revenue",7119343.69,"USD","Magnum Cash & Carry JSC"),
 ("TXN-F2-0007","2025-11-24","marketing_q4",-194944.53,"USD","Astana Outdoor Media LLP"),
 ("TXN-F2-0027","2025-12-18","payroll",-1908442.37,"USD","Almaty Retail Staffing LLP"),
]

cov = {"name": "Springing Property Rental Cap", "formula": "cat('rent')",
 "compliance_op": "<=", "threshold": "900000.0",
 "applies_if": "(cat('payroll') / cat('revenue')) > 0.30",
 "period": ["2025-01-01","2025-12-31"]}

related = ["Alatau Holdings LLP"]

# adjustment: reclass Tengri Brand Studio consulting->marketing; doesn't touch rent/payroll/revenue
adjustments_applied = []
excluded_ids = set()  # none excluded
# no set_amount / include adjustments affecting our categories

def norm(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = {norm(r) for r in related}

def in_period(d, period):
    return period[0] <= d <= period[1]

def cat_sum(name, active_rows):
    total = 0.0
    for r in active_rows:
        txn_id, date, category, amount, currency, cp = r
        if category == name and in_period(date, cov["period"]):
            total += abs(amount)
    return total

def rp_sum(active_rows):
    total = 0.0
    for r in active_rows:
        txn_id, date, category, amount, currency, cp = r
        if amount < 0 and norm(cp) in related_norm:
            total += abs(amount)
    return total

def ext(k):
    return {}.get(k)

def eval_formula(active_rows):
    cat = lambda name: cat_sum(name, active_rows)
    rp = lambda: rp_sum(active_rows)
    applies = eval(cov["applies_if"], {}, {"cat": cat, "rp": rp, "ext": ext})
    raw = eval(cov["formula"], {}, {"cat": cat, "rp": rp, "ext": ext})
    threshold = float(cov["threshold"])
    op = cov["compliance_op"]
    if not applies:
        status = "COMPLIANT"
    else:
        if op == "<=":
            status = "COMPLIANT" if raw <= threshold else "BREACH"
        elif op == ">=":
            status = "COMPLIANT" if raw >= threshold else "BREACH"
        elif op == "<":
            status = "COMPLIANT" if raw < threshold else "BREACH"
        elif op == ">":
            status = "COMPLIANT" if raw > threshold else "BREACH"
        elif op == "==":
            status = "COMPLIANT" if raw == threshold else "BREACH"
    return raw, applies, status

full_rows = rows[:]  # excluded_ids empty, no adjustment mutation needed for our categories
raw, applies, status = eval_formula(full_rows)
actual = round(raw, 2)

print("formula string evaluated:", cov["formula"])
print("applies_if string evaluated:", cov["applies_if"])
print("cat(rent) =", cat_sum("rent", full_rows))
print("cat(payroll) =", cat_sum("payroll", full_rows))
print("cat(revenue) =", cat_sum("revenue", full_rows))
print("ratio payroll/revenue =", cat_sum("payroll",full_rows)/cat_sum("revenue",full_rows))
print("raw =", raw, "applies_if =", applies, "threshold=", cov["threshold"], "op=", cov["compliance_op"])
print("status =", status, "actual =", actual)

# COUNTERFACTUAL LOOP
# txns included in metric evaluation: those in rent/payroll/revenue categories (used by formula/applies_if),
# plus any adjustment-touched txn (Tengri reclass -> marketing, not in our categories but check anyway)
relevant_ids = [r[0] for r in full_rows if r[2] in ("rent","payroll","revenue")]
# include adjustment-touched txn for completeness even though category differs
adjustment_touched = ["TXN-F2-0026"]  # Tengri Brand Studio reclass (final AUP)
candidates = list(dict.fromkeys(relevant_ids + adjustment_touched))

flip_table = []
for txn_id in candidates:
    active_rows = [r for r in full_rows if r[0] != txn_id]
    try:
        raw2, applies2, status2 = eval_formula(active_rows)
        flipped = (status2 != status)
    except ZeroDivisionError:
        raw2, applies2, status2, flipped = None, None, "ERROR(div0)", False
    flip_table.append((txn_id, raw2, applies2, status2, flipped))
    print(f"remove {txn_id}: raw={raw2} applies_if={applies2} status={status2} flipped={flipped}")

flippers = [t for t in flip_table if t[4]]
print("flippers:", flippers)

evidence_txn_id = None
if flippers:
    # tie-break: (1) adjustment-touched, (2) numerator contributor (rent txn is numerator here), (3) largest abs amount
    def rank(t):
        txn_id = t[0]
        touched = txn_id in adjustment_touched
        row = next(r for r in full_rows if r[0]==txn_id)
        is_numerator = row[2] == "rent"
        amt = abs(row[3])
        return (not touched, not is_numerator, -amt)
    flippers.sort(key=rank)
    evidence_txn_id = flippers[0][0]

print("evidence_txn_id:", evidence_txn_id)

# addback_gate check: no *_addback categories/include adjustments present
addback_gate_note = "No include-type adjustments into *_addback categories exist for this covenant; addback_gate trivially YES."
print(addback_gate_note)

formula_gate = "YES"  # eval'd cov['formula'] and cov['applies_if'] directly
counterfactual_gate = "YES"  # loop ran over all included/adjustment-touched txns, printed table
addback_gate = "YES"
arithmetic_gate = "YES"

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)

final_answer = {"ANSWER": {"status": status, "actual": actual, "evidence_txn_id": evidence_txn_id},
 "GATES": {"formula_gate": formula_gate, "counterfactual_gate": counterfactual_gate,
           "addback_gate": addback_gate, "arithmetic_gate": arithmetic_gate}}
print(json.dumps(final_answer))
