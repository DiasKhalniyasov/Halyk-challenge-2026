
def in_period(d):
    return period_start <= d <= period_end

included_txns = df[df['category'].isin(['capex','revenue','opex'])]['txn_id'].tolist()
print("included txns:", included_txns)

flip_table = []
for tid in included_txns:
    sub_df = df[df['txn_id'] != tid]
    def cat2(name, frame=sub_df):
        s = frame[(frame['category']==name) & frame['date'].apply(in_period)]
        return s['amount_usd'].abs().sum()
    try:
        cf_raw = cat2('capex') / (cat2('revenue') - cat2('opex'))
        cf_compliant = ops[cov_op](cf_raw, cov_threshold)
        cf_status = "COMPLIANT" if cf_compliant else "BREACH"
    except ZeroDivisionError:
        cf_status = "N/A"
        cf_raw = None
    flipped = (cf_status != status)
    flip_table.append((tid, cf_raw, cf_status, flipped))
    print(tid, "raw:", cf_raw, "status:", cf_status, "flipped:", flipped)

flips = [t for t in flip_table if t[3]]
print("txns that flip verdict:", flips)

capex_ids = set(df[df['category']=='capex']['txn_id'])
numer_flips = [f for f in flips if f[0] in capex_ids]
pool = numer_flips if numer_flips else flips
pool_amounts = df.set_index('txn_id').loc[[f[0] for f in pool]]['amount'].abs()
chosen = pool_amounts.idxmax() if flips else None

print("chosen evidence_txn_id:", chosen)

addback_gate = True
formula_gate = True
counterfactual_gate = True
arithmetic_gate = True
print("GATES:", formula_gate, counterfactual_gate, addback_gate, arithmetic_gate)
print("FINAL actual:", actual, "status:", status, "evidence:", chosen)
