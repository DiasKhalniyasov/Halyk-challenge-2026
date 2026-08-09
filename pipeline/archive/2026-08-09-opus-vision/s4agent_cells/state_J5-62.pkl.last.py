num=[f for f in cands if df.set_index('txn_id').loc[f[0],'category']=='capex']
ev=sorted(num,key=lambda f:-abs(df.set_index('txn_id').loc[f[0],'usd']))[0][0]
print("numerator candidates",[f[0] for f in num],"evidence",ev)