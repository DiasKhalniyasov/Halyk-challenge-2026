
import re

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

period_start, period_end = "2025-01-01", "2025-12-31"

# FX conversion (only one EUR row, capex, not used in formula, but convert anyway per rule)
fx_examples = {2143386.0: 2307111.34}
def to_usd(r):
    if r['currency'] == 'USD':
        return r['amount']
    # EUR example given: eur 2143386.0 -> usd 2307111.34 rate ~1.07656
    if r['currency'] == 'EUR':
        rate = 2307111.34/2143386.0
        return r['amount']*rate  # sign preserved
    return r['amount']

for r in rows:
    r['amount_usd'] = to_usd(r)

# adjustments: reclass already reflected in category field of TXN-X2-0047 (opex->ebitda_addback), so no further action.
# No set_amount / include / exclude adjustments present in provided adjustments list.

def in_period(d):
    return period_start <= d <= period_end

def cat(name, exclude_ids=None, rows_=rows):
    exclude_ids = exclude_ids or set()
    tot = 0.0
    for r in rows_:
        if r['category'] == name and in_period(r['date']) and r['txn_id'] not in exclude_ids:
            tot += abs(r['amount_usd'])
    return tot

# related party normalization
def norm(name):
    n = name.lower()
    n = re.sub(r'[^\w\s]', '', n)
    for suf in ['llp','llc','jsc','lp','inc']:
        n = re.sub(r'\b'+suf+r'\b', '', n)
    return ' '.join(n.split())

related_list = ["Aktobe Capital Advisers LLP", "Ilek Trading House LLP"]
related_norm = {norm(x) for x in related_list}

def rp(exclude_ids=None, rows_=rows):
    exclude_ids = exclude_ids or set()
    tot = 0.0
    for r in rows_:
        if r['amount_usd'] < 0 and in_period(r['date']) and r['txn_id'] not in exclude_ids:
            if norm(r['counterparty']) in related_norm:
                tot += abs(r['amount_usd'])
    return tot

def ext(k):
    return {}.get(k)

formula = "cat('debt_drawdown') / (cat('revenue') - cat('opex') + cat('ebitda_addback'))"
threshold = 3.00
op = "<="

def evaluate(exclude_ids=None):
    exclude_ids = exclude_ids or set()
    local_cat = lambda name: cat(name, exclude_ids)
    local_rp = lambda : rp(exclude_ids)
    val = eval(formula, {}, {'cat': local_cat, 'rp': local_rp, 'ext': ext})
    return val

def status_of(val):
    if op == "<=":
        return "COMPLIANT" if val <= threshold else "BREACH"

raw = evaluate()
base_status = status_of(raw)
actual = round(raw, 2)

print("formula evaluated:", formula)
print("cat(debt_drawdown)=", cat('debt_drawdown'))
print("cat(revenue)=", cat('revenue'))
print("cat(opex)=", cat('opex'))
print("cat(ebitda_addback)=", cat('ebitda_addback'))
print("raw value=", raw, "threshold=", threshold, "op=", op, "status=", base_status, "actual=", actual)

# counterfactual loop: txns included in metric categories
metric_cats = {'debt_drawdown','revenue','opex','ebitda_addback'}
included_txns = [r for r in rows if r['category'] in metric_cats and in_period(r['date'])]

flip_table = []
for r in included_txns:
    val2 = evaluate({r['txn_id']})
    st2 = status_of(val2)
    flipped = (st2 != base_status)
    flip_table.append((r['txn_id'], r['category'], r['amount_usd'], val2, st2, flipped))

print("\nCounterfactual table (txn_id, category, amount_usd, new_val, new_status, flipped):")
for row_ in flip_table:
    print(row_)

flippers = [f for f in flip_table if f[5]]
print("\nFlippers:", flippers)

# tie-break logic
adjustment_touched_ids = {"TXN-X2-0047"}  # reclass adjustment touched this txn (final-audit)
evidence_txn_id = None
if flippers:
    # tier1: adjustment touched
    tier1 = [f for f in flippers if f[0] in adjustment_touched_ids]
    if tier1:
        chosen = tier1
    else:
        # tier2: numerator contributor (debt_drawdown is numerator)
        tier2 = [f for f in flippers if f[1] == 'debt_drawdown']
        chosen = tier2 if tier2 else flippers
    # tier3: largest abs amount
    chosen_sorted = sorted(chosen, key=lambda f: abs(f[2]), reverse=True)
    evidence_txn_id = chosen_sorted[0][0]

print("\nevidence_txn_id:", evidence_txn_id)

# addback gate: no include-type adjustments present
include_adjustments = []  # none provided beyond the reclass which is 'reclass' kind, not 'include'
addback_gate = True
print("\nInclude-type adjustments found:", include_adjustments, "-> addback_gate vacuously YES")

formula_gate = True  # eval() used literally on cov['formula'] string
counterfactual_gate = True  # loop ran over all included txns
arithmetic_gate = True  # all printed numbers used in answer

print("\nFinal gates:", dict(formula_gate=formula_gate, counterfactual_gate=counterfactual_gate,
                              addback_gate=addback_gate, arithmetic_gate=arithmetic_gate))
