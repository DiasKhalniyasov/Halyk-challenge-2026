
import pandas as pd, json
rows = [
 dict(txn_id="TXN-S1-0022", date="2025-04-18", category="capex", amount=-1750207.59, currency="USD", counterparty="Tselina Materials Handling LLP"),
 dict(txn_id="TXN-S1-0011", date="2025-06-11", category="other", amount=-307410.14, currency="USD", counterparty="Altyn Capital LLP"),
 dict(txn_id="TXN-S1-0015", date="2025-07-02", category="capex", amount=-295643.24, currency="USD", counterparty="Aral Construction Bureau LLP"),
 dict(txn_id="TXN-S1-0029", date="2025-09-30", category="revenue", amount=float('nan'), currency="USD", counterparty="KTZ Freight Services JSC"),
]
df = pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['genuine']=True; df['excluded']=False
cov = {"formula":"cat('revenue')","compliance_op":">=","threshold":"5750000.0","applies_if":None,"period":["2025-01-01","2025-12-31"]}
adjs = [{"kind":"reclass","txn_id":"TXN-S1-0015","actual_category_of_txn":"capex"},
        {"kind":"set_amount","txn_id":"TXN-S1-0029","amount":6082920.03,"actual_category_of_txn":"revenue"}]
for a in adjs:
    i = df.index[df.txn_id==a['txn_id']][0]
    df.at[i,'category']=a['actual_category_of_txn']
    if a['kind']=='set_amount': df.at[i,'amount']=a['amount']
    if a['kind']=='exclude': df.at[i,'excluded']=True
p0,p1 = pd.Timestamp(cov['period'][0]), pd.Timestamp(cov['period'][1])
ext_vals={}
def mk(d):
    def cat(n):
        m=d[(d.category==n)&d.genuine&~d.excluded&(d.date>=p0)&(d.date<=p1)]
        return float(m.amount.abs().sum())
    def rp():
        rel={'altyn capital'}
        def norm(s):
            s=s.lower().replace('.','').replace(',','')
            for suf in [' llp',' llc',' jsc',' lp',' inc']: 
                if s.endswith(suf): s=s[:-len(suf)]
            return s.strip()
        m=d[d.genuine&~d.excluded&(d.amount<0)&(d.date>=p0)&(d.date<=p1)&d.counterparty.map(lambda c: norm(c) in rel)]
        return float(m.amount.abs().sum())
    return dict(cat=cat, rp=rp, ext=lambda k: ext_vals[k])
def evaluate(d):
    h=mk(d); v=eval(cov['formula'],{},h); thr=eval(str(cov['threshold']),{},h)
    ap = True if not cov['applies_if'] else bool(eval(cov['applies_if'],{},h))
    import operator
    op={'>=':operator.ge,'<=':operator.le,'>':operator.gt,'<':operator.lt,'==':operator.eq}[cov['compliance_op']]
    st = "COMPLIANT" if (not ap or op(v,thr)) else "BREACH"
    return v,thr,st
raw,thr,status = evaluate(df)
print("formula eval'd:",cov['formula'],"raw=",raw,"thr=",thr,"op",cov['compliance_op'],"status",status)
touched={a['txn_id'] for a in adjs}
incl=set(df[(df.category=='revenue')&df.genuine&~df.excluded&(df.date>=p0)&(df.date<=p1)].txn_id)|touched
flips=[]
for t in sorted(incl):
    d2=df.copy()
    i=d2.index[d2.txn_id==t][0]
    if d2.at[i,'excluded']: d2.at[i,'excluded']=False
    else: d2=d2.drop(i)
    v2,_,s2=evaluate(d2); flips.append((t,v2,s2,s2!=status))
    print("CF",t,round(v2,2),s2,"FLIP" if s2!=status else "-")
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    def key(t):
        r=df[df.txn_id==t].iloc[0]
        return (0 if t in touched else 1, 0 if r.category=='revenue' else 1, -abs(r.amount))
    ev=sorted(cands,key=key)[0]
addback_gate="YES (no include-type adjustments)"
print("actual=",round(raw,2),"evidence=",ev,"addback:",addback_gate,"cf_gate ran over",len(incl))
