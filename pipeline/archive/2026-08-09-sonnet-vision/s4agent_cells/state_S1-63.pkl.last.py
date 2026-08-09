
import pandas as pd, re

genuine_rows = [
    {"txn_id":"TXN-S1-0022","date":"2025-04-18","category":"capex","amount":-1750207.59,"currency":"USD","counterparty":"Tselina Materials Handling LLP","description":"Purchase of warehouse forklift fleet"},
    {"txn_id":"TXN-S1-0011","date":"2025-06-11","category":"other","amount":-307410.14,"currency":"USD","counterparty":"Altyn Capital LLP","description":"Management retainer fee"},
    {"txn_id":"TXN-S1-0015","date":"2025-07-02","category":"opex","amount":-295643.24,"currency":"USD","counterparty":"Aral Construction Bureau LLP","description":"Depot roof refurbishment works"},
    {"txn_id":"TXN-S1-0029","date":"2025-09-30","category":"revenue","amount":None,"currency":"USD","counterparty":"KTZ Freight Services JSC","description":"Freight haulage sales settlement Q3"},
]
df = pd.DataFrame(genuine_rows)
df['date']=pd.to_datetime(df['date'])

adjustments = [
    {"kind":"reclass","txn_id":"TXN-S1-0015","from_cat":"opex","to_cat":"capex"},
    {"kind":"set_amount","txn_id":"TXN-S1-0029","amount":6082920.03},
]

# apply adjustments
for adj in adjustments:
    if adj['kind']=='reclass':
        df.loc[df.txn_id==adj['txn_id'],'category']=adj['to_cat']
    elif adj['kind']=='set_amount':
        df.loc[df.txn_id==adj['txn_id'],'amount']=adj['amount']  # revenue positive inflow

excluded_ids = set()  # none in this scenario

related_parties = ["Altyn Capital L.L.P."]

def normalize(name):
    n = name.lower()
    n = re.sub(r'[.,]', '', n)
    n = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(normalize(x) for x in related_parties)

period_start = pd.Timestamp("2025-01-01")
period_end = pd.Timestamp("2025-12-31")

external_values = {"TXN-S1-0029_amount_usd": 6082920.03}

def cat(name, frame=None):
    f = frame if frame is not None else df
    sub = f[(f.category==name) & (~f.txn_id.isin(excluded_ids)) & (f.date>=period_start) & (f.date<=period_end)]
    return sub['amount'].abs().sum()

def rp(frame=None):
    f = frame if frame is not None else df
    sub = f[(f.amount<0) & (~f.txn_id.isin(excluded_ids)) & (f.date>=period_start) & (f.date<=period_end)]
    sub = sub[sub.counterparty.apply(lambda c: normalize(c) in related_norm)]
    return sub['amount'].abs().sum()

def ext(k):
    return external_values[k]

cov = {"formula":"rp()", "compliance_op":"<=", "threshold":275000.0, "applies_if":None}

raw_value = eval(cov['formula'], {}, {"cat":cat,"rp":rp,"ext":ext})
print("formula evaluated:", cov['formula'], "-> raw_value =", raw_value)

applies = True if cov['applies_if'] is None else eval(cov['applies_if'], {}, {"cat":cat,"rp":rp,"ext":ext})
op = cov['compliance_op']
threshold = cov['threshold']
compliant = (raw_value <= threshold) if op=="<=" else None
status = "COMPLIANT" if (not applies) or compliant else "BREACH"
print("applies_if:", applies, "op:", op, "threshold:", threshold, "compliant_raw_check:", compliant, "status:", status)

actual = round(raw_value,2)
print("actual =", actual)

# identify included txns for rp(): genuine, negative, related, in period
included = df[(df.amount<0) & (~df.txn_id.isin(excluded_ids)) & (df.date>=period_start) & (df.date<=period_end)]
included = included[included.counterparty.apply(lambda c: normalize(c) in related_norm)]
print("included txns for rp():")
print(included[['txn_id','counterparty','amount']])

# counterfactual loop over all txns touched: included txns + adjustment-touched txns
touched_ids = set(included.txn_id) | set(a['txn_id'] for a in adjustments) | excluded_ids
print("touched_ids:", touched_ids)

flip_table = []
for tid in touched_ids:
    df2 = df.copy()
    is_excluded = tid in excluded_ids
    if is_excluded:
        # reinstate: not applicable here since no excludes
        test_excluded = excluded_ids - {tid}
    else:
        test_excluded = excluded_ids | {tid}
    def cat2(name):
        sub = df2[(df2.category==name) & (~df2.txn_id.isin(test_excluded)) & (df2.date>=period_start) & (df2.date<=period_end)]
        return sub['amount'].abs().sum()
    def rp2():
        sub = df2[(df2.amount<0) & (~df2.txn_id.isin(test_excluded)) & (df2.date>=period_start) & (df2.date<=period_end)]
        sub = sub[sub.counterparty.apply(lambda c: normalize(c) in related_norm)]
        return sub['amount'].abs().sum()
    val2 = eval(cov['formula'], {}, {"cat":cat2,"rp":rp2,"ext":ext})
    comp2 = (val2 <= threshold)
    status2 = "COMPLIANT" if (not applies) or comp2 else "BREACH"
    flipped = status2 != status
    flip_table.append((tid, val2, status2, flipped))
    print(tid, "-> val2=",val2,"status2=",status2,"flipped=",flipped)

# tie-break selection
adj_touched = set(a['txn_id'] for a in adjustments) | excluded_ids
flips = [t for t in flip_table if t[3]]
def rank(t):
    tid = t[0]
    is_adj = tid in adj_touched
    is_numerator = tid in set(included.txn_id)
    amt = abs(df.loc[df.txn_id==tid,'amount'].values[0]) if tid in df.txn_id.values else 0
    return (0 if is_adj else 1, 0 if is_numerator else 1, -amt)

evidence_txn_id = None
if flips:
    flips_sorted = sorted(flips, key=rank)
    evidence_txn_id = flips_sorted[0][0]
print("flips:", flips)
print("evidence_txn_id:", evidence_txn_id)

# addback guard check
addback_adjs = [a for a in adjustments if a['kind']=='include' and 'addback' in a.get('to_cat','')]
print("addback-type includes found:", addback_adjs, "-> none present, addback_gate trivially satisfied")

print("FINAL SUMMARY: raw_value=%.6f threshold=%.2f op=%s status=%s actual=%.2f evidence=%s" % (raw_value, threshold, op, status, actual, evidence_txn_id))
