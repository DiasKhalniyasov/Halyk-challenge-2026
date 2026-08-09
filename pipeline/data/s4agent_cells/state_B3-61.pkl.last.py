
import re, json
cov = {"name":"rp","formula":"rp() - min(cat('consulting'), 300000.0)","compliance_op":"<=","threshold":250000.0,"applies_if":None,"period":["2025-01-01","2025-12-31"]}
rows = [
 dict(txn_id="TXN-B3-0010",date="2025-03-27",category="taxes",amount=-684219.35,cur="USD",cp="State Revenue Committee Atyrau Office"),
 dict(txn_id="TXN-B3-0045",date="2025-04-09",category="consulting",amount=-203570.27,cur="USD",cp="Atyrau Management Services LLP"),
 dict(txn_id="TXN-B3-0004",date="2025-06-03",category="marketing",amount=-255845.95,cur="USD",cp="Caspian Media Group LLP"),
 dict(txn_id="TXN-B3-0017",date="2025-07-24",category="opex",amount=-307147.93,cur="USD",cp="Caspian Trade Partners LLP"),
 dict(txn_id="TXN-B3-0046",date="2025-09-18",category="revenue",amount=9153960.80,cur="USD",cp="KazMunayGas Trading JSC"),
 dict(txn_id="TXN-B3-0022",date="2025-12-19",category="payroll",amount=-2143877.64,cur="USD",cp="Atyrau Staffing Partners LLP"),
]
# adjustment: reclass consulting->opex already reflected (actual_category_of_txn = opex on TXN-B3-0017)
adj_touched = {"TXN-B3-0017"}
related = ["'Atyrau Management Services' LLP","Caspian Trade Partners L L P"]
def norm(s):
    s=s.lower()
    s=re.sub(r"[^a-z0-9 ]"," ",s)
    s=re.sub(r"\b(llp|llc|jsc|lp|inc|l l p)\b"," ",s)
    return re.sub(r"\s+"," ",s).strip()
rel = {norm(r) for r in related}
P0,P1 = cov["period"]
def inper(r): return P0 <= r["date"] <= P1
def mk(active):
    def cat(name): return sum(abs(r["amount"]) for r in active if r["category"]==name and inper(r))
    def rp(): return sum(abs(r["amount"]) for r in active if r["amount"]<0 and inper(r) and norm(r["cp"]) in rel)
    def ext(k): return {}[k]
    return cat, rp, ext
def compute(active):
    cat,rp,ext = mk(active)
    return eval(cov["formula"], {"min":min,"max":max,"abs":abs}, {"cat":cat,"rp":rp,"ext":ext}), cat, rp
raw,cat,rp = compute(rows)
op=cov["compliance_op"]; thr=cov["threshold"]
def stat(v): return "COMPLIANT" if (v<=thr if op=="<=" else v>=thr) else "BREACH"
st=stat(raw)
print("norm related:",rel)
print("matched rp rows:",[r["txn_id"] for r in rows if r["amount"]<0 and norm(r["cp"]) in rel])
print("rp()=",rp(),"cat(consulting)=",cat("consulting"),"formula=",cov["formula"])
print("raw=",raw,"thr=",thr,op,"status=",st)
included=[r for r in rows if (r["amount"]<0 and norm(r["cp"]) in rel and inper(r)) or r["category"]=="consulting" or r["txn_id"] in adj_touched]
flips=[]
for r in included:
    v2,_,_ = compute([x for x in rows if x is not r])
    s2=stat(v2); flips.append((r["txn_id"],r["category"],r["amount"],round(v2,2),s2,s2!=st))
    print("CF remove",r["txn_id"],round(v2,2),s2,"FLIP" if s2!=st else "-")
cands=[f for f in flips if f[5]]
ev=None
if cands:
    num={r["txn_id"] for r in rows if r["amount"]<0 and norm(r["cp"]) in rel}
    cands.sort(key=lambda f:(f[0] not in adj_touched, f[0] not in num, -abs(f[2])))
    ev=cands[0][0]
print("addback: no include-type adjustments -> gate YES (vacuous)")
print("ANSWER", json.dumps({"status":st,"actual":round(raw,2),"evidence_txn_id":ev}))
