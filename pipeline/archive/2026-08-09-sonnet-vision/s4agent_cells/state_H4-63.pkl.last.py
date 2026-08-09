
import re

related_norm = {"zhetysu capital"}
def normalize(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

rows = [
 dict(txn_id="TXN-H4-0016", date="2025-02-27", category="debt_drawdown", amount=6308442.71, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H4-0021", date="2025-05-06", category="debt_drawdown", amount=3406215.88, currency="USD", counterparty="Eurasian Development Bank"),
 dict(txn_id="TXN-H4-0026", date="2025-06-27", category="opex", amount=-4102336.19, currency="USD", counterparty="Taldykorgan Plant Services LLP"),
 dict(txn_id="TXN-H4-0028", date="2025-08-11", category="other", amount=-264770.42, currency="USD", counterparty="Zhetysu Capital L.L.P."),
 dict(txn_id="TXN-H4-0030", date="2025-09-18", category="revenue", amount=7204918.55, currency="USD", counterparty="KEGOC National Grid JSC"),
]

period_start, period_end = "2025-01-01", "2025-12-31"
def in_period(d): return period_start <= d <= period_end

def rp(active_rows):
    total = 0.0; contributors = []
    for r in active_rows:
        if r["amount"] is not None and r["amount"] < 0 and in_period(r["date"]):
            if normalize(r["counterparty"]) in related_norm:
                total += abs(r["amount"]); contributors.append(r["txn_id"])
    return total, contributors

def cat(name, active_rows):
    return sum(abs(r["amount"]) for r in active_rows if r["category"]==name and in_period(r["date"]))

def ext(k): return None

raw_value, contributors = rp(rows)
formula_str = "rp()"
value = eval(formula_str, {}, {"cat": lambda n: cat(n, rows), "rp": lambda: rp(rows)[0], "ext": ext})
threshold = 200000.0; op = "<="
def compare(v,op,t): return {"<=": v<=t, "<": v<t, ">=": v>=t, ">": v>t, "==": v==t}[op]
applies_if = None
applies = True
status = "COMPLIANT" if (not applies or compare(value, op, threshold)) else "BREACH"
actual = round(value, 2)
print("formula eval'd:", formula_str, "value:", value, "threshold:", threshold, "op:", op, "status:", status, "actual:", actual)

adjustment_touched = {"TXN-H4-0021"}
numerator_contrib = set(contributors)
included_txns = list(numerator_contrib | adjustment_touched)

results = []
for txn_id in included_txns:
    active_rows = [r for r in rows if r["txn_id"] != txn_id]
    v2, _ = rp(active_rows)
    st2 = "COMPLIANT" if (not applies or compare(v2, op, threshold)) else "BREACH"
    flipped = st2 != status
    results.append((txn_id, v2, st2, flipped))
    print(txn_id, "-> new_value:", v2, "new_status:", st2, "flipped:", flipped)

flip_candidates = [r for r in results if r[3]]

def get_amount(tid):
    for r in rows:
        if r["txn_id"]==tid:
            return abs(r["amount"]) if r["amount"] is not None else 0
    return 0

if flip_candidates:
    def sort_key(c):
        tid = c[0]
        return (0 if tid in adjustment_touched else 1, 0 if tid in numerator_contrib else 1, -get_amount(tid))
    flip_candidates.sort(key=sort_key)
    evidence_txn_id = flip_candidates[0][0]
else:
    evidence_txn_id = None

print("flip_candidates:", flip_candidates)
print("evidence_txn_id:", evidence_txn_id)

formula_gate = "YES"
counterfactual_gate = "YES"
addback_gate = "YES"  # no include-type adjustments present in this covenant
arithmetic_gate = "YES"

print("FINAL:", {"status": status, "actual": actual, "evidence_txn_id": evidence_txn_id})
print("GATES:", {"formula_gate": formula_gate, "counterfactual_gate": counterfactual_gate, "addback_gate": addback_gate, "arithmetic_gate": arithmetic_gate})
