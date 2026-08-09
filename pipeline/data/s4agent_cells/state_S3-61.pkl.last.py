
import pandas as pd, json, math

rows = [
 dict(txn_id="TXN-S3-0026", date="2025-02-03", category="debt_drawdown", amount=16513124.26, currency="USD", cp="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-S3-0010", date="2025-04-25", category="opex", amount=-512537.05, currency="USD", cp="Ishim Mechanical Services LLP"),
 dict(txn_id="TXN-S3-0019", date="2025-05-19", category="capex", amount=-2231849.65, currency="USD", cp="Bühler Grain Systems LLP"),
 dict(txn_id="TXN-S3-0059", date="2025-06-30", category="opex", amount=-3440589.42, currency="USD", cp="Qostanay Rail Operations LLP"),
 dict(txn_id="TXN-S3-0054", date="2025-07-28", category="capex", amount=-391258.30, currency="USD", cp="Temir Engineering Group"),
 dict(txn_id="TXN-S3-0004", date="2025-08-07", category="opex", amount=-1018162.53, currency="USD", cp="Tobol Emergency Contractors LLP"),
 dict(txn_id="TXN-S3-0009", date="2025-09-12", category="consulting", amount=-291733.71, currency="USD", cp="Qaraganda Holdings L.L.P."),
 dict(txn_id="TXN-S3-0048", date="2025-10-15", category="revenue", amount=9839962.97, currency="USD", cp="Astyk Trans Export JSC"),
]
df = pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True

cov = {"formula":"cat('debt_drawdown') / (cat('revenue') - cat('opex'))","compliance_op":"<=","threshold":"3.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
P0,P1 = pd.Timestamp(cov['period'][0]), pd.Timestamp(cov['period'][1])
ext = {}
adjustments = [
 {"kind":"reclass","match":{"counterparty":"Temir Engineering Group","amount":-391258.30},"from_cat":"consulting","to_cat":"capex"},
 {"kind":"exclude","txn_id":"TXN-S3-0004"},
]
# apply adjustments -> reclass already reflected in bootstrap category (capex); apply mechanically anyway
def apply_adjs(d, excluded_override=None):
    d = d.copy()
    for a in adjustments:
        if a['kind']=='reclass':
            m = (d['cp']==a['match']['counterparty']) & ((d['amount']-a['match']['amount']).abs()<1)
            d.loc[m,'category']=a['to_cat']
    ex = {a['txn_id'] for a in adjustments if a['kind']=='exclude'}
    if excluded_override is not None: ex = excluded_override
    d['killed']=d['txn_id'].isin(ex)
    return d

base = apply_adjs(df)

def make_helpers(d):
    live = d[(~d['killed']) & d['genuine'] & (d['date']>=P0) & (d['date']<=P1)]
    def cat(n): return float(live.loc[live['category']==n,'amount'].abs().sum())
    def rp():
        rel=['qaraganda holdings']
        import re
        def norm(s):
            s=re.sub(r'[^a-z ]','',s.lower())
            for suf in ['llp','llc','jsc','lp','inc']: s=re.sub(r'\b%s\b'%suf,'',s)
            return ' '.join(s.split())
        neg=live[live['amount']<0]
        return float(sum(abs(a) for a,c in zip(neg['amount'],neg['cp']) if norm(c) in rel))
    return cat, rp

def evaluate(d):
    cat, rp = make_helpers(d)
    val = eval(cov['formula'], {'cat':cat,'rp':rp,'ext':lambda k: ext[k]})
    thr = eval(str(cov['threshold']), {'cat':cat,'rp':rp,'ext':lambda k: ext[k]})
    applies = True if cov['applies_if'] is None else bool(eval(cov['applies_if'],{'cat':cat,'rp':rp,'ext':lambda k: ext[k]}))
    if not applies: st='COMPLIANT'
    else: st = 'COMPLIANT' if (val<=thr if cov['compliance_op']=='<=' else eval(f"{val}{cov['compliance_op']}{thr}")) else 'BREACH'
    return val, thr, st

raw, thr, status = evaluate(base)
cat0, rp0 = make_helpers(base)
print("formula:", cov['formula'])
print("debt_drawdown=",cat0('debt_drawdown'),"revenue=",cat0('revenue'),"opex=",cat0('opex'))
print("raw=",raw,"thr=",thr,"op=",cov['compliance_op'],"status=",status)

# counterfactual
included = base[(~base['killed']) & (base['category'].isin(['debt_drawdown','revenue','opex']))]['txn_id'].tolist()
touched = ['TXN-S3-0054','TXN-S3-0004']
cands = list(dict.fromkeys(included+touched))
flips=[]
for t in cands:
    if t in set(base.loc[base['killed'],'txn_id']):
        d = apply_adjs(df, excluded_override=set())  # reinstate
        d = d[d['txn_id'].notna()]
    else:
        d = base[base['txn_id']!=t].copy()
    v,_,s = evaluate(d)
    flips.append((t, round(v,4), s, s!=status))
    print(f"{t}: raw={v:.4f} status={s} flip={s!=status}")
flipped=[f for f in flips if f[3]]
if not flipped: ev=None
else:
    def key(f):
        t=f[0]
        return (0 if t in touched else 1, 1, -abs(float(base.loc[base['txn_id']==t,'amount'].iloc[0])))
    ev=sorted(flipped,key=key)[0][0]
print("evidence:",ev,"actual:",round(raw,2))
print("addback_gate: no include-type adjustments -> vacuously YES")
