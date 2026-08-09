
import pandas as pd, re, json

rows = [
 dict(txn_id="TXN-B3-0010", date="2025-03-27", category="taxes",      amount=-684219.35, currency="USD", counterparty="State Revenue Committee Atyrau Office"),
 dict(txn_id="TXN-B3-0045", date="2025-04-09", category="consulting", amount=-203570.27, currency="USD", counterparty="Atyrau Management Services LLP"),
 dict(txn_id="TXN-B3-0004", date="2025-06-03", category="marketing",  amount=-255845.95, currency="USD", counterparty="Caspian Media Group LLP"),
 dict(txn_id="TXN-B3-0017", date="2025-07-24", category="opex",       amount=-307147.93, currency="USD", counterparty="Caspian Trade Partners LLP"),
 dict(txn_id="TXN-B3-0046", date="2025-09-18", category="revenue",    amount=9153960.80, currency="USD", counterparty="KazMunayGas Trading JSC"),
 dict(txn_id="TXN-B3-0022", date="2025-12-19", category="payroll",    amount=-2143877.64,currency="USD", counterparty="Atyrau Staffing Partners LLP"),
]
df = pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['alive']=True

cov = {"formula":"cat('marketing')","compliance_op":"<=","threshold":400000.0,
       "applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjustments = [dict(kind="reclass", counterparty="Caspian Trade Partners LLP", amount=307147.93,
                    from_cat="consulting", to_cat="opex", basis="final")]
ext_vals = {}
P0,P1 = pd.Timestamp(cov['period'][0]), pd.Timestamp(cov['period'][1])

# apply reclass (already reflected in bootstrap categories -> verify)
for a in adjustments:
    m = df[(df.counterparty==a['counterparty']) & ((df.amount.abs()-a['amount']).abs()<1)]
    for i in m.index:
        print("reclass applied:", df.at[i,'txn_id'], df.at[i,'category'], "->", a['to_cat'])
        df.at[i,'category']=a['to_cat']

includes = [a for a in adjustments if a['kind']=="include"]
addback_gate = "YES"; print("addback_gate: no include-type adjustments ->", includes)

def norm(s):
    s=re.sub(r'[^a-z0-9 ]','',s.lower())
    return re.sub(r'\b(llp|llc|jsc|lp|inc|l l p)\b','',s).strip()
related=[norm(x) for x in ["'Atyrau Management Services' LLP","Caspian Trade Partners L L P"]]

def cat(name, d=None):
    d = df if d is None else d
    m = d[d.alive & (d.category==name) & (d.date>=P0) & (d.date<=P1)]
    return float(m.amount.abs().sum())
def rp(d=None):
    d = df if d is None else d
    m = d[d.alive & (d.amount<0) & (d.date>=P0)&(d.date<=P1) & d.counterparty.map(lambda c: norm(c) in related)]
    return float(m.amount.abs().sum())
def ext(k): return ext_vals[k]

env = {'cat':cat,'rp':rp,'ext':ext}
raw = eval(cov['formula'], env); print("FORMULA EVAL'D:", repr(cov['formula']), "=", raw)
formula_gate="YES"
applies = True if cov['applies_if'] is None else bool(eval(cov['applies_if'], env))
import operator
OPS={'<=':operator.le,'>=':operator.ge,'<':operator.lt,'>':operator.gt,'==':operator.eq}
def status_of(v): return "COMPLIANT" if (not applies or OPS[cov['compliance_op']](v, cov['threshold'])) else "BREACH"
status = status_of(raw); actual = round(raw,2)
print("threshold",cov['threshold'],"op",cov['compliance_op'],"status",status,"actual",actual)

# counterfactual
included = df[df.alive & (df.category=='marketing') & (df.date>=P0)&(df.date<=P1)].txn_id.tolist()
touched = ["TXN-B3-0017"]
cands = list(dict.fromkeys(included+touched))
flips=[]
for t in cands:
    d2=df.copy(); d2.loc[d2.txn_id==t,'alive']=False
    env2={'cat':lambda n,d=d2: cat(n,d),'rp':lambda d=d2: rp(d),'ext':ext}
    v2=eval(cov['formula'],env2); s2=status_of(v2)
    flips.append((t,v2,s2,s2!=status)); print("CF",t,round(v2,2),s2,"FLIP" if s2!=status else "-")
ev=[f for f in flips if f[3]]
if not ev: evidence=None
elif len(ev)==1: evidence=ev[0][0]
else:
    def key(f):
        t=f[0]; amt=abs(float(df.loc[df.txn_id==t,'amount'].iloc[0]))
        return (0 if t in touched else 1, 0 if t in included else 1, -amt)
    evidence=sorted(ev,key=key)[0][0]
print("evidence:",evidence,"cf_gate: YES, loop over",cands)
print("ANSWER",{"status":status,"actual":actual,"evidence_txn_id":evidence})
