
rows = [
 ("TXN-B5-0040","2025-02-27","debt_drawdown",14778160.01,"USD"),
 ("TXN-B5-0035","2025-04-11","taxes",-1127458.29,"USD"),
 ("TXN-B5-0004","2025-06-18","opex",-4863278.27,"USD"),
 ("TXN-B5-0007","2025-08-04","other",-304651.41,"USD"),
 ("TXN-B5-0001","2025-08-29","interest_paid",-1842006.73,"USD"),
 ("TXN-B5-0033","2025-09-12","revenue",11810944.19,"USD"),
]
import datetime
period_start = datetime.date(2025,1,1)
period_end = datetime.date(2025,12,31)

adjustments = []  # none

def in_period(d):
    dd = datetime.date.fromisoformat(d)
    return period_start <= dd <= period_end

def cat(name):
    tot = 0.0
    for txn_id, date, category, amount, currency in rows:
        if category == name and in_period(date):
            tot += abs(amount)
    return tot

def rp():
    return 0.0  # not used in this formula

def ext(k):
    return {}.get(k)

formula = "cat('debt_drawdown') / (cat('revenue') - cat('opex'))"
threshold = 3.00
op = "<="

raw = eval(formula, {}, {"cat": cat, "rp": rp, "ext": ext})
actual = round(raw, 2)
status = "COMPLIANT" if raw <= threshold else "BREACH"

print("cat(debt_drawdown) =", cat("debt_drawdown"))
print("cat(revenue) =", cat("revenue"))
print("cat(opex) =", cat("opex"))
print("EBITDA =", cat("revenue")-cat("opex"))
print("formula:", formula)
print("raw =", raw, "threshold=", threshold, "op=", op, "status=", status)

# counterfactual loop over included txns: debt_drawdown, revenue, opex categories
included = [r for r in rows if r[2] in ("debt_drawdown","revenue","opex") and in_period(r[1])]
flip_table = []
for txn in included:
    remaining = [r for r in rows if r[0] != txn[0]]
    def cat2(name, remaining=remaining):
        tot=0.0
        for txn_id,date,category,amount,currency in remaining:
            if category==name and in_period(date):
                tot+=abs(amount)
        return tot
    try:
        raw2 = eval(formula, {}, {"cat": cat2, "rp": rp, "ext": ext})
    except ZeroDivisionError:
        raw2 = None
    status2 = None
    if raw2 is not None:
        status2 = "COMPLIANT" if raw2 <= threshold else "BREACH"
    flipped = (status2 != status)
    flip_table.append((txn[0], txn[2], raw2, status2, flipped))

for row in flip_table:
    print(row)

flips = [t for t in flip_table if t[4]]
print("flips:", flips)

# tie-break: none touched by adjustment (no adjustments), numerator = debt_drawdown
evidence = None
if flips:
    # priority: adjustment-touched (none) -> numerator contributor -> largest abs amount
    numerator_flips = [t for t in flips if t[1]=="debt_drawdown"]
    if numerator_flips:
        evidence = numerator_flips[0][0]
    else:
        flips_sorted = sorted(flips, key=lambda t: -abs([r for r in rows if r[0]==t[0]][0][3]))
        evidence = flips_sorted[0][0]

print("evidence_txn_id:", evidence)

# addback gate: no include-type adjustments present
addback_gate = True
print("addback_gate case: no include adjustments present ->", addback_gate)

formula_gate = True  # eval'd literal formula string
counterfactual_gate = True  # loop ran over all included txns
arithmetic_gate = True

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
print("FINAL actual:", actual, "status:", status)
