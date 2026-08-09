
rows = [
("TXN-J1-0097","2025-02-11","opex_q1",-1682077.55,"USD"),
("TXN-J1-0092","2025-03-01","rent",-429479.24,"USD"),
("TXN-J1-0073","2025-03-20","revenue_q1",2599883.56,"USD"),
("TXN-J1-0047","2025-04-15","capex",-1292795.26,"USD"),
("TXN-J1-0100","2025-05-22","opex_q2",-1646084.95,"USD"),
("TXN-J1-0046","2025-06-18","revenue_q2",2476877.77,"USD"),
("TXN-J1-0043","2025-07-31","payroll",-949889.74,"USD"),
("TXN-J1-0029","2025-08-14","revenue_q3",1698329.04,"USD"),
("TXN-J1-0072","2025-09-09","opex_q3",-1331773.54,"USD"),
("TXN-J1-0080","2025-09-26","other",284215.08,"USD"),
("TXN-J1-0012","2025-10-08","capex",-403067.98,"EUR"),
("TXN-J1-0006","2025-11-21","revenue_q4",2706846.23,"USD"),
("TXN-J1-0064","2025-12-05","opex_q4",-1715190.94,"USD"),
]

excluded_ids = {"TXN-J1-0080"}
period_start, period_end = "2025-01-01","2025-12-31"

def in_period(d):
    return period_start <= d <= period_end

def build_ledger(exclude_set):
    return [r for r in rows if r[0] not in exclude_set]

def cat(name, ledger):
    total = 0.0
    for txn_id, date, category, amount, currency in ledger:
        if category == name and in_period(date):
            total += abs(amount)
    return total

def rp(ledger):
    return 0.0

def ext(k):
    return None

cov_formula = "min(cat('revenue_q1') - cat('opex_q1'), cat('revenue_q2') - cat('opex_q2'), cat('revenue_q3') - cat('opex_q3'), cat('revenue_q4') - cat('opex_q4'))"
threshold = 600000.0
compliance_op = ">="

def evaluate(ledger):
    def cat_(name): return cat(name, ledger)
    def rp_(): return rp(ledger)
    def ext_(k): return ext(k)
    return eval(cov_formula, {"cat":cat_, "rp":rp_, "ext":ext_, "min":min, "max":max})

base_ledger = build_ledger(excluded_ids)
raw = evaluate(base_ledger)
status = "COMPLIANT" if eval(f"raw {compliance_op} threshold") else "BREACH"

print("formula eval'd:", cov_formula)
for q in ["q1","q2","q3","q4"]:
    r = cat(f"revenue_{q}", base_ledger)
    o = cat(f"opex_{q}", base_ledger)
    print(q, "revenue=",r,"opex=",o,"ebitda=",r-o)
print("raw =", raw, "threshold=",threshold, "op=",compliance_op, "status=",status)
actual = round(raw,2)
print("actual =", actual)

included_txn_ids = [r[0] for r in base_ledger if r[2] in
                     ("revenue_q1","revenue_q2","revenue_q3","revenue_q4","opex_q1","opex_q2","opex_q3","opex_q4")]

flip_table = []
for tid in included_txn_ids:
    cf_ledger = build_ledger(excluded_ids | {tid})
    cf_raw = evaluate(cf_ledger)
    cf_status = "COMPLIANT" if eval(f"cf_raw {compliance_op} threshold") else "BREACH"
    flipped = cf_status != status
    flip_table.append((tid, "remove", cf_raw, cf_status, flipped))

# adjustment-touched txn TXN-J1-0080: invert -> reinstate
cf_ledger2 = build_ledger(set())
cf_raw2 = evaluate(cf_ledger2)
cf_status2 = "COMPLIANT" if eval(f"cf_raw2 {compliance_op} threshold") else "BREACH"
flipped2 = cf_status2 != status
flip_table.append(("TXN-J1-0080","reinstate", cf_raw2, cf_status2, flipped2))

print(f"\n{'txn_id':15}{'action':10}{'raw':>15}{'status':>12}{'flip':>8}")
for row in flip_table:
    print(f"{row[0]:15}{row[1]:10}{row[2]:15.2f}{row[3]:>12}{str(row[4]):>8}")

flips = [r for r in flip_table if r[4]]
print("\nFlips:", flips)
print("\nAddback check: formula contains no *_addback categories and no include-type adjustments present -> addback_gate trivially YES (nothing to neutralize)")

formula_gate = "YES"  # eval'd cov_formula string literally
counterfactual_gate = "YES"  # looped over every included txn + adjustment-touched txn
addback_gate = "YES"  # no addback categories/include adjustments in this covenant
arithmetic_gate_numbers = [raw, actual, threshold]
print("arithmetic numbers check:", arithmetic_gate_numbers)
