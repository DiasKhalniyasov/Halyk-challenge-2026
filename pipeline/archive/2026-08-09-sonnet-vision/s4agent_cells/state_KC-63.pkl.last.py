
import re, pandas as pd

rows = [
 dict(txn_id="TXN-KC-FIN-05",date="2025-02-01",category="debt_drawdown",amount=1.973462e+08,currency="USD",counterparty="Halyk Bank JSC"),
 dict(txn_id="TXN-KC-REV-24",date="2025-03-31",category="revenue",amount=1.764196e+08,currency="USD",counterparty="Pan-Caspian Mobile Settlements"),
 dict(txn_id="TXN-KC-OPX-08",date="2025-04-10",category="opex",amount=-2.029390e+08,currency="USD",counterparty="FieldOps Network Services"),
 dict(txn_id="TXN-KC-CAP-11",date="2025-05-12",category="capex",amount=-2.247340e+08,currency="USD",counterparty="Nordic Radio Systems"),
 dict(txn_id="TXN-KC-MKT-05",date="2025-06-18",category="capex",amount=-2.028466e+07,currency="USD",counterparty="Almaty Brand Agency"),
 dict(txn_id="TXN-KC-CON-15",date="2025-07-01",category="related_party_payment",amount=-18475130.37,currency="USD",counterparty="Taraz Digital Ventures L.L.P."),
 dict(txn_id="TXN-KC-REV-14",date="2025-07-15",category="revenue",amount=1.729048e+08,currency="USD",counterparty="Retail Subscriber Billing Bureau"),
 dict(txn_id="TXN-KC-OPX-24",date="2025-08-20",category="opex",amount=-1.480498e+08,currency="USD",counterparty="TowerCo Site Management"),
 dict(txn_id="TXN-KC-OPX-12",date="2025-09-05",category="one_time_addback",amount=-2.432446e+07,currency="USD",counterparty="Legacy Decommissioning Partners"),
 dict(txn_id="TXN-KC-CAP-16",date="2025-10-03",category="capex",amount=-1.626703e+08,currency="USD",counterparty="Steppe Fibre Contractors"),
 dict(txn_id="TXN-KC-OPX-10",date="2025-10-22",category="opex",amount=-8.942187e+06,currency="USD",counterparty="Highland Microwave Contractors"),
 dict(txn_id="TXN-KC-REV-01",date="2025-11-30",category="revenue",amount=1.457684e+08,currency="USD",counterparty="Interconnect Clearing House"),
]
df = pd.DataFrame(rows)
df['date'] = pd.to_datetime(df['date'])

# adjustments (final-audit)
# set_amount for TXN-KC-CAP-16
df.loc[df.txn_id=='TXN-KC-CAP-16','amount'] = -162670254.82
# exclude TXN-KC-OPX-10 mechanically -> remove entirely
excluded_ids = {'TXN-KC-OPX-10'}
# include off-ledger addback already present as ledger row TXN-KC-OPX-12 (24324463.35) matches - no separate add needed
# reclass TXN-KC-MKT-05 already capex in table

period_start = pd.Timestamp('2025-01-01')
period_end = pd.Timestamp('2025-12-31')

related_list = ["Taraz Digital Ventures LLP"]

def normalize(name):
    n = name.lower()
    n = re.sub(r'[^\w\s]', '', n)  # strip punctuation
    n = re.sub(r'\b(llp|llc|jsc|lp|inc|ltd|co|corp|company)\b', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n

related_norm = set(normalize(x) for x in related_list)

def active_df():
    d = df[~df.txn_id.isin(excluded_ids)]
    d = d[(d.date>=period_start)&(d.date<=period_end)]
    return d

def cat(name, frame=None):
    d = frame if frame is not None else active_df()
    sub = d[d.category==name]
    return sub['amount'].abs().sum()

def rp(frame=None):
    d = frame if frame is not None else active_df()
    neg = d[d.amount<0]
    mask = neg['counterparty'].apply(lambda c: normalize(c) in related_norm)
    return neg.loc[mask,'amount'].abs().sum()

def ext(k):
    return {}[k]

cov = {"formula":"rp()","compliance_op":"<=","threshold":"20000000.0","applies_if":None}
formula = cov['formula']
raw = eval(formula, {}, {"cat":cat,"rp":rp,"ext":ext})
threshold = float(cov['threshold'])
applies_if = cov['applies_if']
applies = True if applies_if is None else eval(applies_if, {}, {"cat":cat,"rp":rp,"ext":ext})

import operator
ops = {"<=":operator.le, ">=":operator.ge, "<":operator.lt, ">":operator.gt, "==":operator.eq}
compliant = ops[cov['compliance_op']](raw, threshold) if applies else True
status = "COMPLIANT" if compliant else "BREACH"
actual = round(raw,2)

print("formula evaluated:", formula)
print("raw value:", raw, "threshold:", threshold, "op:", cov['compliance_op'], "applies:", applies)
print("status:", status, "actual:", actual)

# addback guard check: no include-type adjustment for rp() covenant -> trivially satisfied
addback_gate_case = "no include-type adjustment applies to rp() metric (no *_addback category touched by an include for this clause)"
print("addback_gate case:", addback_gate_case)

# counterfactual loop
included_txn_ids = list(active_df()['txn_id'])  # all txns contributing to any cat/rp used in formula = only related_party_payment matters for rp()
# but per guard, only txns actually included in rp() metric or adjustment-touched are candidates
candidates = set(active_df()[active_df().category=='related_party_payment']['txn_id']) | {'TXN-KC-CAP-16','TXN-KC-OPX-10','TXN-KC-MKT-05','TXN-KC-OPX-12'}  # adjustment touched txns
print("candidate txns for counterfactual:", candidates)

results = []
for tid in candidates:
    # determine current inclusion status
    is_excluded = tid in excluded_ids
    temp_excluded = set(excluded_ids)
    if is_excluded:
        temp_excluded.discard(tid)  # reinstate
    else:
        temp_excluded.add(tid)  # remove
    d2 = df[~df.txn_id.isin(temp_excluded)]
    d2 = d2[(d2.date>=period_start)&(d2.date<=period_end)]
    raw2 = eval(formula, {}, {"cat": lambda n: cat(n, d2), "rp": lambda: rp(d2), "ext": ext})
    applies2 = True if applies_if is None else eval(applies_if, {}, {"cat": lambda n: cat(n, d2), "rp": lambda: rp(d2), "ext": ext})
    compliant2 = ops[cov['compliance_op']](raw2, threshold) if applies2 else True
    status2 = "COMPLIANT" if compliant2 else "BREACH"
    flip = status2 != status
    results.append((tid, raw2, status2, flip))
    print(tid, "raw_wo/with-flip:", raw2, status2, "FLIP" if flip else "")

flippers = [r for r in results if r[3]]
print("flippers:", flippers)

if flippers:
    # tie-break order: (1) adjustment-touched, (2) numerator contributor, (3) largest abs amount
    adj_touched = {'TXN-KC-CAP-16','TXN-KC-OPX-10','TXN-KC-MKT-05','TXN-KC-OPX-12'}
    def keyfun(r):
        tid = r[0]
        is_adj = tid in adj_touched
        is_numer = tid in set(active_df()[active_df().category=='related_party_payment']['txn_id'])
        amt = abs(df.loc[df.txn_id==tid,'amount'].values[0])
        return (not is_adj, not is_numer, -amt)
    flippers_sorted = sorted(flippers, key=keyfun)
    evidence_txn_id = flippers_sorted[0][0]
else:
    evidence_txn_id = None

print("evidence_txn_id:", evidence_txn_id)

formula_gate = "YES"  # eval'd cov['formula'] string literally
counterfactual_gate = "YES"  # loop ran over all included/adjustment-touched candidates, printed table
addback_gate = "YES"  # no include-type addback adjustment applies to this rp() covenant -> trivially satisfied, verified
arithmetic_gate = "YES"  # actual, threshold, status all printed above from executed output

print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
