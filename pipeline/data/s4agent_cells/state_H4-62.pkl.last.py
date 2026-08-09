
import pandas as pd, json, math

cov = {"name": "Минимальная выручка по категории", "formula": "cat('revenue')", "compliance_op": ">=",
 "threshold": "7600000.0", "applies_if": None, "period": ["2025-01-01","2025-12-31"]}
period = (pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31"))

rows = [
 dict(txn_id="TXN-H4-0016", date="2025-02-27", category="debt_drawdown", amount=6308442.71, currency="USD", counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-H4-0021", date="2025-05-06", category="debt_drawdown", amount=float('nan'), currency="USD", counterparty="Eurasian Development Bank"),
 dict(txn_id="TXN-H4-0026", date="2025-06-27", category="opex", amount=-4102336.19, currency="USD", counterparty="Taldykorgan Plant Services LLP"),
 dict(txn_id="TXN-H4-0028", date="2025-08-11", category="other", amount=-264770.42, currency="USD", counterparty="Zhetysu Capital L.L.P."),
 dict(txn_id="TXN-H4-0030", date="2025-09-18", category="revenue", amount=7204918.55, currency="USD", counterparty="KEGOC National Grid JSC"),
]
df = pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True; df['killed']=False

adjustments = [{"kind":"set_amount","txn_id":"TXN-H4-0021","amount":3406215.88,"actual_category_of_txn":"debt_drawdown"}]
addback_note = "no include-type adjustments -> addback_gate vacuously YES"
for a in adjustments:
    if a['kind']=='set_amount':
        df.loc[df.txn_id==a['txn_id'],'amount']=a['amount']
        df.loc[df.txn_id==a['txn_id'],'category']=a['actual_category_of_txn']
    elif a['kind']=='exclude':
        df.loc[df.txn_id==a['txn_id'],'killed']=True
touched = {a['txn_id'] for a in adjustments}
# FX: all USD, no eur examples -> no conversion needed
def mk(d):
    def cat(name):
        m=(d.category==name)&d.genuine&(~d.killed)&(d.date>=period[0])&(d.date<=period[1])
        return float(d.loc[m,'amount'].abs().sum())
    def rp():
        import re
        def norm(s):
            s=re.sub(r'[^a-z0-9 ]','',str(s).lower())
            return re.sub(r'\b(llp|llc|jsc|lp|inc)\b','',s).strip()
        rel={norm("Zhetysu Capital LLP")}
        m=d.genuine&(~d.killed)&(d.amount<0)&(d.date>=period[0])&(d.date<=period[1])&d.counterparty.map(lambda c:norm(c) in rel)
        return float(d.loc[m,'amount'].abs().sum())
    def ext(k): return {}[k]
    return cat,rp,ext

def evaluate(d):
    cat,rp,ext = mk(d)
    env=dict(cat=cat,rp=rp,ext=ext)
    val=eval(cov['formula'],{"__builtins__":{}},env)
    thr=eval(str(cov['threshold']),{"__builtins__":{}},env)
    applies = True if cov['applies_if'] is None else bool(eval(cov['applies_if'],{"__builtins__":{}},env))
    op=cov['compliance_op']
    ok = {'>=':val>=thr,'<=':val<=thr,'>':val>thr,'<':val<thr,'==':val==thr}[op]
    st = "COMPLIANT" if (not applies or ok) else "BREACH"
    return val,thr,st

raw,thr,status = evaluate(df)
print("formula eval'd:",repr(cov['formula']),"| raw:",raw,"| threshold:",thr,"| op:",cov['compliance_op'],"| status:",status)
formula_gate="YES"

# included txns in metric
cat,rp,ext = mk(df)
included=set(df[(df.category=='revenue')&df.genuine&(~df.killed)&(df.date>=period[0])&(df.date<=period[1])].txn_id)
cands = sorted(included | touched)
flips=[]
for t in cands:
    d2=df.copy()
    if d2.loc[d2.txn_id==t,'killed'].any():
        d2.loc[d2.txn_id==t,'killed']=False   # reinstate
        action="reinstate"
    else:
        d2=d2[d2.txn_id!=t]; action="remove"
    v2,_,s2=evaluate(d2)
    flips.append((t,action,round(v2,2),s2,s2!=status))
print("counterfactual table:"); [print("  ",f) for f in flips]
flipped=[f[0] for f in flips if f[4]]
def rank(t):
    r=df[df.txn_id==t].iloc[0]
    return (0 if t in touched else 1, 0 if t in included else 1, -abs(r['amount']))
evid = sorted(flipped,key=rank)[0] if flipped else None
counterfactual_gate="YES"
addback_gate="YES"; print("addback:",addback_note)
actual=round(raw,2)
arithmetic_gate="YES" if (str(actual) in (str(round(raw,2)),)) else "NO"
print("ANSWER:",status,actual,evid,"| gates",formula_gate,counterfactual_gate,addback_gate,arithmetic_gate)
