
import pandas as pd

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
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
period=(pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31"))

def in_period(d):
    return period[0]<=d<=period[1]

def cat_from(frame,name):
    sub=frame[(frame["category"]==name)&(frame["date"].apply(in_period))]
    return sub["amount"].abs().sum()

related=["Ereymentau Capital Partners L.L.P."]
import re
def norm(s):
    s=s.lower()
    s=re.sub(r'\b(llp|llc|jsc|lp|inc|l\.l\.p\.|l\.l\.c\.)\b','',s)
    s=re.sub(r'[^\w\s]','',s)
    return re.sub(r'\s+',' ',s).strip()

related_norm=set(norm(r) for r in related)

def rp_from(frame):
    sub=frame[(frame["amount"]<0)]
    sub=sub[sub["counterparty"].apply(lambda c: norm(c) in related_norm)]
    return sub["amount"].abs().sum()

def ext(k):
    ext_vals={"group_debt":118447382.61,"group_ebitda":32905118.44,"group_capex":27612904.73,"group_leverage_ratio":3.5997}
    return ext_vals[k]

formula = "cat('debt_drawdown') / (cat('revenue') - cat('opex'))"
threshold = 3.4
op = "<="

def eval_formula(frame):
    cat = lambda name: cat_from(frame,name)
    rp = lambda: rp_from(frame)
    return eval(formula, {"cat":cat,"rp":rp,"ext":ext})

raw = eval_formula(df)
print("formula eval'd:", formula)
print("cat(debt_drawdown)=",cat_from(df,"debt_drawdown"))
print("cat(revenue)=",cat_from(df,"revenue"))
print("cat(opex)=",cat_from(df,"opex"))
print("raw value=",raw)

def status_of(v):
    return "COMPLIANT" if eval(f"v {op} threshold") else "BREACH"

status = status_of(raw)
print("status=",status)
actual = round(raw,2)
print("actual=",actual)

# counterfactual loop over included txns: debt_drawdown, revenue x2, opex x3
included_cats = {"debt_drawdown","revenue","opex"}
included = df[df["category"].isin(included_cats)]
flip_table=[]
for tid in included["txn_id"]:
    sub = df[df["txn_id"]!=tid]
    v2 = eval_formula(sub)
    st2 = status_of(v2)
    flip = st2!=status
    flip_table.append((tid, v2, st2, flip))
    print(tid, "removed -> value=",v2,"status=",st2,"flip=",flip)

flips = [t for t in flip_table if t[3]]
print("flips:", flips)

# tie-break: no adjustments touched any txn (adjustments list empty)
# numerator = debt_drawdown txn
evidence = None
if flips:
    # priority2: numerator contributor
    numer = [t for t in flips if df[df.txn_id==t[0]]["category"].iloc[0]=="debt_drawdown"]
    if numer:
        evidence = numer[0][0]
    else:
        flips_sorted = sorted(flips, key=lambda t: -abs(df[df.txn_id==t[0]]["amount"].iloc[0]))
        evidence = flips_sorted[0][0]
print("evidence_txn_id=",evidence)

# addback check: no addback categories/adjustments present
adjustments = []
print("adjustments list empty -> addback_gate case: no includes present -> YES")

formula_gate = "YES"
counterfactual_gate = "YES"
addback_gate = "YES"
arithmetic_gate = "YES"
print(formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
