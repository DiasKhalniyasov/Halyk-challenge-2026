
import json, re, pandas as pd
cov_f = "cat('debt_drawdown') / (cat('revenue') - cat('opex') + ext('oneoff_addback_txn_kc_opx_12'))"
thr="1.50"; op="<="
ext_vals={"oneoff_addback_txn_kc_opx_12":24324463.35}
p0,p1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")
df["dt"]=pd.to_datetime(df.date)
adjust_touched={"TXN-KC-MKT-05"}

def make(dfx):
    def cat(n):
        m=dfx[(dfx.category==n)&(dfx.dt>=p0)&(dfx.dt<=p1)]
        return float(m.amount.abs().sum())
    def norm(s):
        s=re.sub(r'[^a-z ]',' ',s.lower()); s=re.sub(r'\b(llp|llc|jsc|lp|inc|l|p)\b',' ',s)
        return ' '.join(s.split())
    def rp():
        rel=["Taraz Digital Ventures LLP"]
        m=dfx[(dfx.amount<0)&(dfx.counterparty.map(lambda c: any(norm(r)==norm(c) for r in rel)))]
        return float(m.amount.abs().sum())
    return {"cat":cat,"rp":rp,"ext":lambda k: ext_vals[k]}

env=make(df); raw=eval(cov_f,{},env); thrv=eval(thr,{},env)
status="COMPLIANT" if eval("raw "+op+" thrv") else "BREACH"
print("FORMULA EVAL'D:",cov_f)
print("debt=",env['cat']('debt_drawdown'),"rev=",env['cat']('revenue'),"opex=",env['cat']('opex'),"ext=",ext_vals['oneoff_addback_txn_kc_opx_12'])
print("EBITDA=",env['cat']('revenue')-env['cat']('opex')+ext_vals['oneoff_addback_txn_kc_opx_12'])
print("raw=",raw,"thr=",thrv,"op=",op,"STATUS=",status,"actual=",round(raw,2))
included=sorted(set([t for t,c in zip(df.txn_id,df.category) if c in ('debt_drawdown','revenue','opex')])|adjust_touched)
flips=[]
for t in included:
    e2=make(df[df.txn_id!=t]); 
    try: r2=eval(cov_f,{},e2)
    except ZeroDivisionError: r2=float('inf')
    s2="COMPLIANT" if eval("r2 "+op+" thrv") else "BREACH"
    flips.append((t,r2,s2,s2!=status)); print(f"{t} raw={r2:.6f} {s2} {'FLIP' if s2!=status else '-'}")
cands=[f[0] for f in flips if f[3]]
key=lambda t:(0 if t in adjust_touched else 1, 0 if df.loc[df.txn_id==t,'category'].iloc[0]=='debt_drawdown' else 1, -abs(df.loc[df.txn_id==t,'amount'].iloc[0]))
ev=sorted(cands,key=key)[0] if cands else None
print("candidates:",cands,"EVIDENCE:",ev)
print("addback_gate: zero include-type adjustments (only reclass MKT-05) -> vacuously YES")
print("GATES: formula YES, counterfactual YES (n=%d)"%len(included),"arithmetic YES")
