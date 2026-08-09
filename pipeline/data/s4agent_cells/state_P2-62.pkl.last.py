
import pandas as pd
rows=[
 dict(txn_id="TXN-P2-0028",date="2025-02-19",category="financing_inflows",amount=4882117.46,currency="USD",counterparty="Development Bank of Kazakhstan JSC"),
 dict(txn_id="TXN-P2-0036",date="2025-04-23",category="capex",amount=-3204881.55,currency="USD",counterparty="Ural Refrigeration Works LLP"),
 dict(txn_id="TXN-P2-0009",date="2025-06-30",category="opex",amount=-5918004.37,currency="USD",counterparty="Almaty Chill Logistics LLP"),
 dict(txn_id="TXN-P2-0040",date="2025-07-15",category="opex",amount=-1104663.28,currency="USD",counterparty="Tien Shan Advisory Bureau"),
 dict(txn_id="TXN-P2-0012",date="2025-08-27",category="consulting",amount=-271884.36,currency="USD",counterparty="Zhetysu Capital Partners LLP"),
 dict(txn_id="TXN-P2-0034",date="2025-10-08",category="revenue",amount=7214663.82,currency="USD",counterparty="Magnum Distribution JSC"),
]
df=pd.DataFrame(rows); df['date']=pd.to_datetime(df['date']); df['alive']=True
cov={"formula":"cat('capex')","compliance_op":"<=","threshold":"3000000.00","applies_if":None,"period":["2025-01-01","2025-12-31"]}
p0,p1=pd.Timestamp(cov['period'][0]),pd.Timestamp(cov['period'][1])
# adjustment: reclass Tien Shan consulting->opex ; already booked opex in ledger -> apply mechanically
d=df.copy()
m=(d.counterparty=="Tien Shan Advisory Bureau")&((d.amount+1104663.28).abs()<1)
d.loc[m,'category']='opex'
adj_txns=list(d.loc[m,'txn_id'])
def make(dd):
    def cat(n): 
        s=dd[(dd.alive)&(dd.category==n)&(dd.date>=p0)&(dd.date<=p1)]
        return float(s.amount.abs().sum())
    def rp(): return 0.0
    def ext(k): return {}[k]
    return cat,rp,ext
def raw(dd):
    cat,rp,ext=make(dd)
    return eval(cov['formula'],{},{'cat':cat,'rp':rp,'ext':ext})
def status(v):
    thr=eval(cov['threshold'],{},{'cat':make(d)[0],'rp':make(d)[1],'ext':make(d)[2]})
    return ("COMPLIANT" if eval(f"v {cov['compliance_op']} thr",{},{'v':v,'thr':thr}) else "BREACH"),thr
v=raw(d); st,thr=status(v)
print("formula:",cov['formula'],"raw:",v,"thr:",thr,"op:",cov['compliance_op'],"status:",st)
included=[t for t in d[(d.alive)&(d.category=='capex')&(d.date>=p0)&(d.date<=p1)].txn_id]+adj_txns
included=list(dict.fromkeys(included))
flips=[]
for t in included:
    dd=d.copy(); dd.loc[dd.txn_id==t,'alive']=False
    v2=raw(dd); s2,_=status(v2)
    flips.append((t,v2,s2,s2!=st)); print("CF",t,round(v2,2),s2,"FLIP" if s2!=st else "")
cands=[f[0] for f in flips if f[3]]
ev=None
if cands:
    cands.sort(key=lambda t:(0 if t in adj_txns else 1, 0 if t in set(d[(d.category=='capex')].txn_id) else 1, -abs(float(d.loc[d.txn_id==t,'amount'].iloc[0]))))
    ev=cands[0]
print("ADDBACK: no include-type adjustments -> gate YES")
print("ANSWER",st,round(v,2),ev)
