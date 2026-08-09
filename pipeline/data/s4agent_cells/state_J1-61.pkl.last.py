
import pandas as pd
rows=[
 ("TXN-J1-0097","2025-02-11","opex_q1",-1682077.55,"USD","Almaty Facility Services LLP"),
 ("TXN-J1-0092","2025-03-01","rent",-429479.24,"USD","Alatau Industrial Park LLP"),
 ("TXN-J1-0073","2025-03-20","revenue_q1",2599883.56,"USD","Almaty Retail Distribution LLP"),
 ("TXN-J1-0047","2025-04-15","capex",-1292795.26,"USD","Kazakh Industrial Systems LLP"),
 ("TXN-J1-0100","2025-05-22","opex_q2",-1646084.95,"USD","Almaty Facility Services LLP"),
 ("TXN-J1-0046","2025-06-18","revenue_q2",2476877.77,"USD","Kaspi Food Retail JSC"),
 ("TXN-J1-0043","2025-07-31","payroll",-949889.74,"USD","Almaty Cold Chain Logistics JSC Payroll"),
 ("TXN-J1-0029","2025-08-14","revenue_q3",1698329.04,"USD","Zhetysu Agro Trading LLP"),
 ("TXN-J1-0072","2025-09-09","opex_q3",-1331773.54,"USD","Talgar Logistics Support LLP"),
 ("TXN-J1-0080","2025-09-26","other",284215.08,"USD","Turkestan Fresh Produce LLP"),
 ("TXN-J1-0012","2025-10-08","capex",-403067.98,"EUR","Alpen Kaeltetechnik GmbH"),
 ("TXN-J1-0006","2025-11-21","revenue_q4",2706846.23,"USD","Almaty Retail Distribution LLP"),
 ("TXN-J1-0064","2025-12-05","opex_q4",-1715190.94,"USD","Almaty Facility Services LLP"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","cp"])
df["date"]=pd.to_datetime(df["date"]); FX=1.10295
df["usd"]=df.apply(lambda r: r.amount*FX if r.currency=="EUR" else r.amount,axis=1)
cov={"formula":"min(cat('revenue_q1') - cat('opex_q1'), cat('revenue_q2') - cat('opex_q2'), cat('revenue_q3') - cat('opex_q3'), cat('revenue_q4') - cat('opex_q4'))","compliance_op":">=","threshold":600000.0,"applies_if":None}
P0,P1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31"); EXCL={"TXN-J1-0080"}
def make_env(excl):
    d=df[(~df.txn_id.isin(excl))&(df.date>=P0)&(df.date<=P1)]
    return {"cat":lambda n: d.loc[d.category==n,"usd"].abs().sum(),"rp":lambda:0.0,"ext":lambda k:None,"min":min,"max":max,"abs":abs}
raw=lambda excl: eval(cov["formula"],make_env(excl))
stat=lambda v:"COMPLIANT" if v>=cov["threshold"] else "BREACH"
base=raw(EXCL); bs=stat(base); env=make_env(EXCL)
for q in "1234": print("Q"+q,"rev",env["cat"]("revenue_q"+q),"opex",env["cat"]("opex_q"+q),"ebitda",env["cat"]("revenue_q"+q)-env["cat"]("opex_q"+q))
print("FORMULA:",cov["formula"]); print("raw",base,"thr",cov["threshold"],cov["compliance_op"],"status",bs)
idx=df.set_index("txn_id")
cats=[f"{p}_q{q}" for p in("revenue","opex") for q in "1234"]
included=[t for t in df.txn_id if t not in EXCL and idx.loc[t,"category"] in cats]
flips=[(t,round(raw(EXCL|{t}),2),stat(raw(EXCL|{t})),stat(raw(EXCL|{t}))!=bs) for t in included]
flips+= [(t+"(reinstate)",round(raw(set()),2),stat(raw(set())),stat(raw(set()))!=bs) for t in EXCL]
for f in flips: print(f)
cands=[f for f in flips if f[3]]
ev=sorted(cands,key=lambda f:(0 if f[0].replace("(reinstate)","") in EXCL else 1,-abs(idx.loc[f[0].replace("(reinstate)",""),"usd"])))[0][0].replace("(reinstate)","") if cands else None
print("evidence",ev,"actual",round(base,2),"status",bs,"cf_txns",len(flips),"addback: none -> YES")
