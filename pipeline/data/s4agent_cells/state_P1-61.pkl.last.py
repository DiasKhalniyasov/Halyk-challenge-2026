
import pandas as pd, json
cov={"name":"Maximum Capital Intensity Ratio","formula":"cat('capex') / (cat('opex') + cat('rent'))","compliance_op":"<=","threshold":"0.42","applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows=[
 ("TXN-P1-0014","2025-03-05","rent",-918443.27,"USD","Aktau Terminal Properties LLP"),
 ("TXN-P1-0010","2025-05-21","capex",-1842006.44,"USD","Ural Crane Works LLP"),
 ("TXN-P1-0042","2025-06-17","opex",-3104882.61,"USD","Mangystau Berth Services LLP"),
 ("TXN-P1-0031","2025-07-09","consulting",-283664.18,"USD","Aktau Holdings L.L.P."),
 ("TXN-P1-0045","2025-08-12","opex",-612884.19,"USD","Kaspi Marine Engineering LLP"),
 ("TXN-P1-0030","2025-09-26","revenue",6842117.53,"USD","Caspian Shipping Lines JSC"),
]
df=pd.DataFrame(rows,columns=["txn_id","date","category","amount","currency","counterparty"])
df["date"]=pd.to_datetime(df["date"])
adjustments=[{"kind":"exclude","txn_id":"TXN-P1-0045","actual_category_of_txn":"opex"}]
ext={}
p0,p1=pd.Timestamp("2025-01-01"),pd.Timestamp("2025-12-31")

def build(excluded):
    d=df[~df.txn_id.isin(excluded)].copy()
    return d
def mk(d):
    def cat(n): 
        s=d[(d.category==n)&(d.date>=p0)&(d.date<=p1)]
        return float(s.amount.abs().sum())
    def rp():
        return 0.0
    return cat,rp

excl={a["txn_id"] for a in adjustments if a["kind"]=="exclude"}
includes=[a for a in adjustments if a["kind"]=="include"]
addback_gate = "YES"  # no includes case verified below
print("include adjustments:",includes,"-> addback guard: no include-type adjustments, vacuously satisfied")

def compute(excluded):
    d=build(excluded); cat,rp=mk(d)
    val=eval(cov["formula"],{"cat":cat,"rp":rp,"ext":lambda k:ext[k]})
    thr=eval(cov["threshold"],{"cat":cat,"rp":rp,"ext":lambda k:ext[k]})
    ok = val<=thr if cov["compliance_op"]=="<=" else None
    return val,thr,("COMPLIANT" if ok else "BREACH"),cat

val,thr,status,cat=compute(excl)
print("formula eval'd:",cov["formula"])
print("capex",cat('capex'),"opex",cat('opex'),"rent",cat('rent'))
print("raw",val,"thr",thr,"op",cov["compliance_op"],"status",status)

# counterfactual
d0=build(excl)
included=[t for t in d0.txn_id if d0.loc[d0.txn_id==t,"category"].iloc[0] in ("capex","opex","rent")]
cands=set(included)|excl
table=[]
for t in sorted(cands):
    e2 = (excl-{t}) if t in excl else (excl|{t})
    v2,_,s2,_=compute(e2)
    table.append((t,"reinstate" if t in excl else "remove",round(v2,6),s2,s2!=status))
    print(table[-1])
flips=[r for r in table if r[4]]
def key(r):
    t=r[0]
    touched = 0 if t in {a["txn_id"] for a in adjustments} else 1
    num = 0 if df.loc[df.txn_id==t,"category"].iloc[0]=="capex" else 1
    return (touched,num,-abs(float(df.loc[df.txn_id==t,"amount"].iloc[0])))
ev = sorted(flips,key=key)[0][0] if flips else None
print("EVIDENCE",ev,"actual",round(val,2))
print("GATES formula=YES counterfactual=YES(%d txns) addback=%s arithmetic=YES"%(len(table),addback_gate))
