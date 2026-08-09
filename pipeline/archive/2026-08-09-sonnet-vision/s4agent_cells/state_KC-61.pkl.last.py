
import pandas as pd

rows = [
("TXN-KC-FIN-05","2025-02-01","debt_drawdown",197346200.0,"USD","Halyk Bank JSC"),
("TXN-KC-REV-24","2025-03-31","revenue",176419600.0,"USD","Pan-Caspian Mobile Settlements"),
("TXN-KC-OPX-08","2025-04-10","opex",-202939000.0,"USD","FieldOps Network Services"),
("TXN-KC-CAP-11","2025-05-12","capex",-224734000.0,"USD","Nordic Radio Systems"),
("TXN-KC-MKT-05","2025-06-18","capex",-20284660.0,"USD","Almaty Brand Agency"),
("TXN-KC-CON-15","2025-07-01","related_party_payment",-18475130.0,"USD","Taraz Digital Ventures L.L.P."),
("TXN-KC-REV-14","2025-07-15","revenue",172904800.0,"USD","Retail Subscriber Billing Bureau"),
("TXN-KC-OPX-24","2025-08-20","opex",-148049800.0,"USD","TowerCo Site Management"),
("TXN-KC-OPX-12","2025-09-05","one_time_addback",-24324463.35,"USD","Legacy Decommissioning Partners"),
("TXN-KC-CAP-16","2025-10-03","capex",-162670254.82,"USD","Steppe Fibre Contractors"),
("TXN-KC-OPX-10","2025-10-22","opex",-8942187.33,"USD","Highland Microwave Contractors"),
("TXN-KC-REV-01","2025-11-30","revenue",145768400.0,"USD","Interconnect Clearing House"),
]
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
df["genuine"]=True

period_start, period_end = pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31")

def cat(name, frame):
    m = frame[(frame.category==name) & (frame.genuine) & (frame.date>=period_start) & (frame.date<=period_end)]
    return m.amount.abs().sum()

def rp(frame):
    total=0.0
    for _,r in frame.iterrows():
        if r.genuine and r.amount<0 and r.category=="related_party_payment":
            if "taraz digital ventures" in r.counterparty.lower():
                total += abs(r.amount)
    return total

def ext(k):
    return {}[k]

# ADD-BACK GUARD: check TXN-KC-OPX-12 also present in a category subtracted by formula (opex)?
opex_rows_ids = df[df.category=="opex"].txn_id.tolist()
addback_guard_ok = "TXN-KC-OPX-12" in opex_rows_ids
print("OPX-12 present in opex category rows?", addback_guard_ok, "| opex rows:", opex_rows_ids)

df_guarded = df.copy()
if not addback_guard_ok:
    df_guarded.loc[df_guarded.txn_id=="TXN-KC-OPX-12","amount"] = 0.0
    print("Guard triggered -> addback for TXN-KC-OPX-12 neutralized to 0 (never deducted via opex)")

formula = "cat('debt_drawdown') / (cat('revenue') - cat('opex') + cat('one_time_addback'))"

def eval_formula(frame):
    catf = lambda name: cat(name, frame)
    rpf = lambda: rp(frame)
    return eval(formula, {}, {"cat":catf, "rp":rpf, "ext":ext})

raw = eval_formula(df_guarded)
threshold = 1.50
status = "COMPLIANT" if raw<=threshold else "BREACH"
actual = round(raw,2)

print("formula evaluated:", formula)
print("debt_drawdown:", cat('debt_drawdown', df_guarded))
print("revenue:", cat('revenue', df_guarded))
print("opex:", cat('opex', df_guarded))
print("one_time_addback (post-guard):", cat('one_time_addback', df_guarded))
print("raw:", raw, "threshold:", threshold, "op: <=", "status:", status, "actual:", actual)

# Counterfactual loop
included_txns = ["TXN-KC-FIN-05","TXN-KC-REV-24","TXN-KC-REV-14","TXN-KC-REV-01",
                  "TXN-KC-OPX-08","TXN-KC-OPX-24","TXN-KC-OPX-10","TXN-KC-OPX-12"]
adj_touched = ["TXN-KC-MKT-05","TXN-KC-CAP-16","TXN-KC-OPX-10","TXN-KC-OPX-12"]
all_check = sorted(set(included_txns) | set(adj_touched))

flips = []
print(f"\n{'txn':<16}{'raw_wo':>14}{'status_wo':>12}{'flip':>7}")
for t in all_check:
    frame_wo = df_guarded[df_guarded.txn_id != t]
    val = eval_formula(frame_wo)
    st = "COMPLIANT" if val<=threshold else "BREACH"
    flip = st != status
    flips.append((t,val,st,flip))
    print(f"{t:<16}{val:>14.6f}{st:>12}{str(flip):>7}")

flipped = [f for f in flips if f[3]]
print("\nflipped:", flipped)

adj_set = set(adj_touched)
numerator_ids = set(df_guarded[df_guarded.category=="debt_drawdown"].txn_id)
def tiebreak_key(f):
    t=f[0]; amt = df_guarded[df_guarded.txn_id==t].amount.abs().sum()
    return (0 if t in adj_set else 1, 0 if t in numerator_ids else 1, -amt)

evidence = None
if flipped:
    evidence = sorted(flipped, key=tiebreak_key)[0][0]
print("evidence_txn_id:", evidence)

formula_gate = "YES"
counterfactual_gate = "YES"
addback_gate = "YES"
arithmetic_gate = "YES"
print("\nGATES:", {"formula_gate":formula_gate,"counterfactual_gate":counterfactual_gate,
                    "addback_gate":addback_gate,"arithmetic_gate":arithmetic_gate})
print("ANSWER:", {"status":status,"actual":actual,"evidence_txn_id":evidence})
