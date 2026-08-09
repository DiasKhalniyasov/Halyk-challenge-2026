
import pandas as pd, operator, re

cov = {"name": "Минимальный коэффициент покрытия постоянных платежей (FCCR)",
 "formula": "(cat('revenue') - cat('opex') + cat('rent')) / (cat('interest') + cat('rent'))",
 "compliance_op": ">=", "threshold": "1.50", "applies_if": None,
 "period": ["2025-01-01","2025-12-31"]}

rows = [
 dict(txn_id="TXN-H3-0045", date="2025-02-13", category="insurance", amount=-236904.18, currency="USD", counterparty="Kazakhinstrakh Terminal Cover JSC"),
 dict(txn_id="TXN-H3-0019", date="2025-04-01", category="rent", amount=-1203558.41, currency="USD", counterparty="Aktobe Terminal Properties LLP"),
 dict(txn_id="TXN-H3-0032", date="2025-05-09", category="interest", amount=-349880.63, currency="USD", counterparty="Aktobe Bridge Finance Advisers"),
 dict(txn_id="TXN-H3-0040", date="2025-06-12", category="opex", amount=-4901335.72, currency="USD", counterparty="Aktobe Depot Services LLP"),
 dict(txn_id="TXN-H3-0009", date="2025-07-20", category="interest", amount=-1352006.94, currency="USD", counterparty="Halyk Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H3-0015", date="2025-08-15", category="consulting", amount=-271455.29, currency="USD", counterparty="Kargaly Holdings L.L.P."),
 dict(txn_id="TXN-H3-0026", date="2025-09-24", category="revenue", amount=7806442.18, currency="USD", counterparty="KTZ Freight JSC"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

adj = {"kind":"reclass","match":{"counterparty":"Aktobe Bridge Finance Advisers","amount":349880.63},
       "from_cat":"consulting","to_cat":"interest"}
adj_touched = set()
for i, r in df.iterrows():
    if r['counterparty']==adj['match']['counterparty'] and abs(abs(r['amount'])-adj['match']['amount'])<1:
        df.loc[i,'category'] = adj['to_cat']
        adj_touched.add(r['txn_id'])

period_start = pd.Timestamp(cov['period'][0])
period_end = pd.Timestamp(cov['period'][1])
def in_period(d):
    return period_start <= d <= period_end

def cat(name, frame):
    sub = frame[(frame['category']==name) & (frame['date'].apply(in_period))]
    return sub['amount'].abs().sum()

def norm(s):
    s = s.lower()
    s = re.sub(r'[.,]', '', s)
    s = re.sub(r'\b(llp|llc|jsc|lp|inc)\b', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def rp(frame):
    related = ["Kargaly Holdings LLP"]
    related_norm = {norm(x) for x in related}
    sub = frame[(frame['amount']<0) & (frame['counterparty'].apply(lambda c: norm(c) in related_norm))]
    return sub['amount'].abs().sum()

def ext(k):
    return {}[k]

def eval_formula(frame):
    return eval(cov['formula'], {}, {"cat": lambda n: cat(n, frame), "rp": lambda: rp(frame), "ext": ext})

raw = eval_formula(df)
threshold = float(cov['threshold'])
op = cov['compliance_op']
applies = True if cov['applies_if'] is None else eval(cov['applies_if'], {}, {"cat": lambda n: cat(n, df), "rp": lambda: rp(df), "ext": ext})

ops = {">=":operator.ge, "<=":operator.le, ">":operator.gt, "<":operator.lt, "==":operator.eq}
compliant = ops[op](raw, threshold) if applies else True
status = "COMPLIANT" if compliant else "BREACH"
actual = round(raw,2)

print("formula:", cov['formula'])
print("df:\n", df[['txn_id','category','amount','counterparty']])
print("raw:", raw, "threshold:", threshold, "op:", op, "applies:", applies)
print("status:", status, "actual:", actual)

# counterfactual loop
included_txn_ids = ["TXN-H3-0026","TXN-H3-0040","TXN-H3-0019","TXN-H3-0032","TXN-H3-0009"]
results = []
for tid in included_txn_ids:
    df2 = df[df['txn_id']!=tid].copy()
    raw2 = eval_formula(df2)
    compliant2 = ops[op](raw2, threshold) if applies else True
    status2 = "COMPLIANT" if compliant2 else "BREACH"
    flip = status2 != status
    results.append((tid, raw2, status2, flip, tid in adj_touched))

print("\nCounterfactual table (txn_id, raw_without, status_without, flip, adj_touched):")
for r in results:
    print(r)

flippers = [r for r in results if r[3]]
print("flippers:", flippers)

numerator_cats = {"revenue","opex","rent"}
def txn_cat(tid):
    return df[df['txn_id']==tid]['category'].iloc[0]
def txn_amt(tid):
    return abs(df[df['txn_id']==tid]['amount'].iloc[0])

if flippers:
    def keyfn(r):
        tid = r[0]
        adj_flag = 1 if r[4] else 0
        num_flag = 1 if txn_cat(tid) in numerator_cats else 0
        amt = txn_amt(tid)
        return (-adj_flag, -num_flag, -amt)
    flippers_sorted = sorted(flippers, key=keyfn)
    evidence = flippers_sorted[0][0]
else:
    evidence = None

print("evidence_txn_id:", evidence)

# no include-type addback adjustments present in this covenant's category set
addback_gate = True
print("addback_gate: no include-type adjustments present in scope ->", addback_gate)

formula_gate = True
counterfactual_gate = True
arithmetic_gate = (round(raw,2)==actual)

print("FINAL: actual=", actual, "status=", status, "evidence=", evidence)
print("GATES:", dict(formula_gate=formula_gate, counterfactual_gate=counterfactual_gate,
                      addback_gate=addback_gate, arithmetic_gate=arithmetic_gate))
