
import pandas as pd, re

rows = [
 dict(txn_id="TXN-G2-0007", date="2025-03-12", category="financing_proceeds", amount=5264338.19, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-G2-0017", date="2025-04-17", category="other", amount=-1180442.55, currency="USD", counterparty="Semey Logistics Assets LLP"),
 dict(txn_id="TXN-G2-0003", date="2025-06-11", category="other", amount=-268204.55, currency="USD", counterparty="Alatau Advisory Partners LLP"),
 dict(txn_id="TXN-G2-0030", date="2025-06-26", category="opex", amount=-3482116.73, currency="USD", counterparty="Semey Plant Services LLP"),
 dict(txn_id="TXN-G2-0024", date="2025-07-29", category="unrestricted_transfers", amount=-2409317.86, currency="USD", counterparty="Irtysh Brand Holdings LLP"),
 dict(txn_id="TXN-G2-0046", date="2025-09-05", category="revenue", amount=7612884.41, currency="USD", counterparty="East Kazakhstan Trading JSC"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])
period = (pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31"))

adjustments = []  # none given

def apply_adjustments(df):
    return df.copy()

active = apply_adjustments(df)

def cat(name, frame=active):
    sub = frame[(frame['category']==name) & (frame['date']>=period[0]) & (frame['date']<=period[1])]
    return sub['amount'].abs().sum()

def rp(frame=active):
    related = ["Alatau Advisory Partners, LLP"]
    def norm(s):
        s = s.lower()
        s = re.sub(r'\b(llp|llc|jsc|lp|inc)\b','', s)
        s = re.sub(r'[^\w\s]','', s)
        return re.sub(r'\s+',' ', s).strip()
    rel_norm = {norm(x) for x in related}
    sub = frame[(frame['amount']<0) & (frame['date']>=period[0]) & (frame['date']<=period[1])]
    sub = sub[sub['counterparty'].apply(lambda c: norm(c) in rel_norm)]
    return sub['amount'].abs().sum()

def ext(k):
    return {}.get(k)

formula = "cat('revenue') - cat('opex') + cat('financing_proceeds')"
threshold = 8000000.0
op = ">="

def evalf(frame):
    local_cat = lambda name: cat(name, frame)
    return eval(formula, {}, {"cat": local_cat, "rp": lambda: rp(frame), "ext": ext})

raw = evalf(active)
status = "COMPLIANT" if (raw >= threshold) else "BREACH"
print("formula:", formula)
print("raw value:", raw, "threshold:", threshold, "op:", op, "status:", status)

# counterfactual loop over included txns (those with category in revenue/opex/financing_proceeds)
included = active[active['category'].isin(['revenue','opex','financing_proceeds'])]
flip_table = []
for _, r in included.iterrows():
    cf_frame = active[active['txn_id'] != r['txn_id']]
    cf_raw = evalf(cf_frame)
    cf_status = "COMPLIANT" if (cf_raw >= threshold) else "BREACH"
    flipped = cf_status != status
    flip_table.append((r['txn_id'], r['category'], r['amount'], cf_raw, cf_status, flipped))

print("\nCounterfactual table (txn_id, category, amount, cf_raw, cf_status, flipped):")
for t in flip_table:
    print(t)

flippers = [t for t in flip_table if t[5]]
print("\nFlippers:", flippers)

# tie-break: (1) adjustment-touched -> none since adjustments empty
# (2) numerator contribution: revenue & financing_proceeds are added (numerator), opex subtracted
# (3) largest absolute amount among numerator flippers
numerator_flippers = [t for t in flippers if t[1] in ('revenue','financing_proceeds')]
candidates = numerator_flippers if numerator_flippers else flippers
chosen = max(candidates, key=lambda t: abs(t[2]))
print("\nChosen evidence txn:", chosen)

actual = round(raw, 2)
print("\nFINAL actual:", actual, "status:", status, "evidence:", chosen[0])
