
import pandas as pd
cov = {"name":"Минимальный запас покрытия постоянных расходов","formula":"(cat('revenue_q1') + cat('revenue_q2') + cat('revenue_q3') + cat('revenue_q4')) - (cat('opex_q1') + cat('opex_q2') + cat('opex_q3') + cat('opex_q4') + cat('payroll') + cat('rent'))","compliance_op":">=","threshold":1200000.0,"applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows = [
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
df = pd.DataFrame(rows, columns=["txn_id","date","category","amount","currency","counterparty"])
FX={"USD":1.0,"EUR":1.10295}
df["usd"]=df.apply(lambda r: r.amount*FX[r.currency],axis=1)
df["date"]=pd.to_datetime(df["date"])
p0,p1=pd.Timestamp(cov["period"][0]),pd.Timestamp(cov["period"][1])

excluded={"TXN-J1-0080"}   # mechanical exclude
includes=[]  # none
adj_touched={"TXN-J1-0080"}

def make_env(killed=frozenset(), reinstated=frozenset()):
    def cat(name):
        m=(df.category==name)&(df.date>=p0)&(df.date<=p1)
        s=0.0
        for _,r in df[m].iterrows():
            if r.txn_id in killed: continue
            if r.txn_id in excluded and r.txn_id not in reinstated: continue
            s+=abs(r.usd)
        return s
    rp=lambda: 0.0
    ext=lambda k: None
    return {"cat":cat,"rp":rp,"ext":ext}

def raw(killed=frozenset(),reinstated=frozenset()):
    return eval(cov["formula"], {}, make_env(killed,reinstated))

import operator
OPS={">=":operator.ge,"<=":operator.le,">":operator.gt,"<":operator.lt,"==":operator.eq}
def status_of(v): return "COMPLIANT" if OPS[cov["compliance_op"]](v,cov["threshold"]) else "BREACH"

base=raw(); base_status=status_of(base)
env=make_env()
for c in ["revenue_q1","revenue_q2","revenue_q3","revenue_q4","opex_q1","opex_q2","opex_q3","opex_q4","payroll","rent"]:
    print(c, round(env["cat"](c),2))
print("FORMULA EVAL'D:",cov["formula"])
print("raw",base,"threshold",cov["threshold"],"op",cov["compliance_op"],"status",base_status)

# counterfactual
cats_in_formula=set(["revenue_q1","revenue_q2","revenue_q3","revenue_q4","opex_q1","opex_q2","opex_q3","opex_q4","payroll","rent"])
included=[r.txn_id for _,r in df.iterrows() if r.category in cats_in_formula and r.txn_id not in excluded]
cands=included+sorted(adj_touched)
flips=[]
print("\ntxn | mode | raw | status | flip")
for t in cands:
    if t in excluded:
        v=raw(reinstated=frozenset([t])); mode="reinstate"
    else:
        v=raw(killed=frozenset([t])); mode="remove"
    st=status_of(v); f=(st!=base_status)
    print(t,mode,round(v,2),st,f)
    if f: flips.append(t)
print("\nflips:",flips)
def amt(t): return abs(float(df.loc[df.txn_id==t,"usd"].iloc[0]))
ev=None
if flips:
    ev=sorted(flips,key=lambda t:(0 if t in adj_touched else 1, -amt(t)))[0]
print("evidence:",ev,"actual:",round(base,2))
print("addback_gate: no include-type adjustments -> vacuously YES")
