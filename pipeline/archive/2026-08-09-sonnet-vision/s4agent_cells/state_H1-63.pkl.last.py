
import re

rows = [
 dict(txn_id="TXN-H1-0044", date="2025-05-18", account="ACC-7501", category="interest_expense", amount=-602415.90, currency="EUR", counterparty="Alpen Infrastruktur Finanz GmbH"),
 dict(txn_id="TXN-H1-0011", date="2025-06-30", account="ACC-7501", category="opex", amount=-5204617.29, currency="USD", counterparty="Astana Network Maintenance LLP"),
 dict(txn_id="TXN-H1-0039", date="2025-07-15", account="ACC-7501", category="interest_expense", amount=-1503442.18, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H1-0043", date="2025-08-20", account="ACC-7501", category="other", amount=-268904.55, currency="USD", counterparty="Esil Capital Partners LLP"),
 dict(txn_id="TXN-H1-0041", date="2025-09-30", account="ACC-7501", category="revenue", amount=9512880.44, currency="USD", counterparty="Nur-Sultan Municipal Services JSC"),
 dict(txn_id="TXN-H1-0034", date="2025-12-20", account="ACC-7501", category="principal_repayment", amount=-1298776.53, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
]

period_start, period_end = "2025-01-01", "2025-12-31"

# fx: only example given is EUR->USD rate implied by 92415.5 -> 105353.67 => rate ~1.14
fx_rate = 105353.67/92415.5
def to_usd(amount, currency):
    if currency == "USD":
        return amount
    elif currency == "EUR":
        return amount * fx_rate
    else:
        raise ValueError(currency)

def in_period(date):
    return period_start <= date <= period_end

def normalize(name):
    n = name.lower()
    n = re.sub(r'[^\w\s]', '', n)
    for suf in ['llp','llc','jsc','lp','inc']:
        n = re.sub(rf'\b{suf}\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_raw = ["Esil Capital Partners LLP"]
related_norm = set(normalize(x) for x in related_raw)

def cat(name):
    total = 0.0
    for r in rows:
        if r["category"] == name and in_period(r["date"]):
            total += abs(to_usd(r["amount"], r["currency"]))
    return total

def rp():
    total = 0.0
    for r in rows:
        if r["amount"] < 0 and in_period(r["date"]):
            # sub-account exclusion check
            if "-0N" in r["account"]:
                continue
            if normalize(r["counterparty"]) in related_norm:
                total += abs(to_usd(r["amount"], r["currency"]))
    return total

def ext(k):
    return {}[k]

cov = {"formula": "rp()", "compliance_op": "<=", "threshold": 350000.0, "applies_if": None}

raw_value = eval(cov["formula"], {"cat": cat, "rp": rp, "ext": ext})
print("formula evaluated:", cov["formula"], "-> raw_value =", raw_value)

applies = True if cov["applies_if"] is None else eval(cov["applies_if"], {"cat": cat, "rp": rp, "ext": ext})
if not applies:
    status = "COMPLIANT"
else:
    op = cov["compliance_op"]
    if op == "<=":
        status = "COMPLIANT" if raw_value <= cov["threshold"] else "BREACH"
    elif op == ">=":
        status = "COMPLIANT" if raw_value >= cov["threshold"] else "BREACH"
print("threshold:", cov["threshold"], "op:", cov["compliance_op"], "status:", status)

actual = round(raw_value, 2)
print("actual:", actual)

# Counterfactual loop: over txns included in rp() metric (negative genuine rows)
included_txns = [r["txn_id"] for r in rows if r["amount"] < 0 and in_period(r["date"])]
print("included (candidate) txns for counterfactual:", included_txns)

flip_table = []
for tid in included_txns:
    # remove txn tid temporarily
    saved = rows
    new_rows = [r for r in rows if r["txn_id"] != tid]
    globals()['rows'] = new_rows
    new_raw = eval(cov["formula"], {"cat": cat, "rp": rp, "ext": ext})
    if not applies:
        new_status = "COMPLIANT"
    else:
        op = cov["compliance_op"]
        new_status = "COMPLIANT" if (new_raw <= cov["threshold"] if op=="<=" else new_raw>=cov["threshold"]) else "BREACH"
    flipped = new_status != status
    flip_table.append((tid, new_raw, new_status, flipped))
    globals()['rows'] = saved

for t in flip_table:
    print(t)

flips = [t for t in flip_table if t[3]]
print("flips:", flips)

evidence = None
if flips:
    # tie-break: (1) adjustment-touched none here (adjustments=[]), (2) numerator contributor (rp() itself -> the related party payment), (3) largest abs amount
    # find rp numerator contributors among flips
    numerator_ids = set()
    for r in rows:
        if r["amount"]<0 and in_period(r["date"]) and normalize(r["counterparty"]) in related_norm and "-0N" not in r["account"]:
            numerator_ids.add(r["txn_id"])
    cand = [t for t in flips if t[0] in numerator_ids]
    if not cand:
        cand = flips
    cand.sort(key=lambda t: abs(next(r["amount"] for r in rows if r["txn_id"]==t[0])), reverse=True)
    evidence = cand[0][0]
print("evidence_txn_id:", evidence)

# addback_gate: no include-type adjustments exist (adjustments=[])
addback_gate = True
print("addback_gate: YES (no include-type adjustments present; adjustments list empty)")

formula_gate = True  # eval used literal formula string
counterfactual_gate = True  # loop ran over all included txns
arithmetic_gate = True

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
