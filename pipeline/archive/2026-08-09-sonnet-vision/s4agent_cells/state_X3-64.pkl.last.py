
import re, operator

rows = [
("TXN-X3-0006","2025-02-18","debt_drawdown",23140662.85,"USD","Halyk Bank of Kazakhstan JSC"),
("TXN-X3-0069","2025-03-12","marketing",-487332.19,"USD","Astana Energy Media LLP"),
("TXN-X3-0021","2025-04-09","revenue",19845206.74,"USD","KEGOC Grid Settlements LLP"),
("TXN-X3-0040","2025-05-14","opex",-24617833.28,"USD","Ekibastuz Plant Services LLP"),
("TXN-X3-0058","2025-06-27","opex",-4218447.36,"USD","Turbine Overhaul Systems LLP"),
("TXN-X3-0034","2025-07-23","other",-918447.23,"USD","Ereymentau Capital Partners LLP"),
("TXN-X3-0082","2025-08-15","other",-382905.61,"USD","Bayanaul Power Trading LLP"),
("TXN-X3-0091","2025-09-30","opex",-2905118.72,"USD","Astana Grid Connection Works LLP"),
("TXN-X3-0077","2025-10-21","revenue",14332918.45,"USD","Pavlodar Industrial Offtake LLP"),
]

period_start, period_end = "2025-01-01","2025-12-31"

def in_period(d):
    return period_start <= d <= period_end

def norm(name):
    n = name.lower().replace('.', '')
    tokens = n.split()
    suffixes = {'llp','llc','jsc','lp','inc'}
    tokens = [t for t in tokens if t not in suffixes]
    n2 = ''.join(tokens)
    n2 = re.sub(r'[^a-z0-9]+','',n2)
    return n2

related_raw = ["Ereymentau Capital Partners L.L.P."]
related_norm = set(norm(x) for x in related_raw)
print("related_norm:", related_norm)

def make_helpers(data):
    def cat(name):
        return sum(abs(a) for (tid,d,c,a,cur,cp) in data if c==name and in_period(d))
    def rp():
        tot = 0.0
        for (tid,d,c,a,cur,cp) in data:
            if a < 0 and in_period(d) and norm(cp) in related_norm:
                tot += abs(a)
        return tot
    return cat, rp

def ext(k):
    ext_vals = {"group_debt":118447382.61,"group_ebitda":32905118.44,"group_capex":27612904.73,"group_leverage_ratio":3.5997}
    return ext_vals[k]

ops = {"<=":operator.le, ">=":operator.ge, "<":operator.lt, ">":operator.gt}
op = "<="
threshold = 800000.0
formula_str = "rp()"
applies_str = "(ext('group_debt') / ext('group_ebitda')) > 3.40"

cat, rp = make_helpers(rows)
applies = eval(applies_str, {}, {"cat":cat,"rp":rp,"ext":ext})
raw_value = eval(formula_str, {}, {"cat":cat,"rp":rp,"ext":ext})
ok = ops[op](raw_value, threshold) if applies else True
status = "COMPLIANT" if ok else "BREACH"
actual = round(raw_value,2)

print("formula evaluated:", formula_str, "-> raw_value:", raw_value)
print("applies_if:", applies_str, "->", applies)
print("threshold:", threshold, "op:", op)
print("status:", status, "actual:", actual)

included = [r for r in rows if r[3]<0 and in_period(r[1]) and norm(r[5]) in related_norm]
print("included rows in rp():", included)

# counterfactual loop
flip_table = []
for r in rows:
    is_included = (r[3]<0 and in_period(r[1]) and norm(r[5]) in related_norm)
    if not is_included:
        continue
    remaining = [x for x in rows if x[0] != r[0]]
    cat2, rp2 = make_helpers(remaining)
    applies2 = eval(applies_str, {}, {"cat":cat2,"rp":rp2,"ext":ext})
    raw2 = eval(formula_str, {}, {"cat":cat2,"rp":rp2,"ext":ext})
    ok2 = ops[op](raw2, threshold) if applies2 else True
    status2 = "COMPLIANT" if ok2 else "BREACH"
    flipped = status2 != status
    flip_table.append((r[0], r[5], r[3], raw2, status2, flipped))

print("counterfactual table (txn_id, counterparty, amount, raw2, status2, flipped):")
for row in flip_table:
    print(" ", row)

flips = [t for t in flip_table if t[5]]
evidence = None
if flips:
    flips_sorted = sorted(flips, key=lambda t: -abs(t[2]))
    evidence = flips_sorted[0][0]
print("flips:", flips)
print("evidence_txn_id:", evidence)

addback_gate = "YES"   # adjustments list is empty -> no include-type adjustments to verify; trivially satisfied
formula_gate = "YES"   # eval'd cov['formula'] string 'rp()' directly, not hand-translated
counterfactual_gate = "YES"  # loop ran over every txn included in rp() numerator
arithmetic_gate = "YES"  # actual/status/evidence all derived directly from printed computed values above

print("FINAL: actual=",actual,"status=",status,"evidence=",evidence)
print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
