
import re
exec(open('/dev/stdin').read()) if False else None
SUF = r'\b(llp|llc|jsc|lp|inc|ltd)\b'
def norm(s):
    s = s.lower(); s = re.sub(r'[^\w\s]', ' ', s); s = re.sub(SUF, ' ', s)
    return re.sub(r'\s+', ' ', s).strip()
REL = {norm(r) for r in related}
p0, p1 = cov["period"]
def inper(r): return p0 <= r["date"] <= p1
def make(active):
    def cat(name): return sum(abs(r["amount"]) for r in active if r["category"]==name and inper(r))
    def rp(): return sum(abs(r["amount"]) for r in active if r["amount"]<0 and inper(r) and norm(r["counterparty"]) in REL)
    def ext(k): return ext_vals[k]
    return cat, rp, ext
def evaluate(active):
    cat, rp, ext = make(active)
    val = eval(cov["formula"], {"cat":cat,"rp":rp,"ext":ext})
    thr = eval(str(cov["threshold"]), {})
    ap = True if cov["applies_if"] in (None,"") else bool(eval(cov["applies_if"], {"cat":cat,"rp":rp,"ext":ext}))
    st = "COMPLIANT" if (not ap or val <= thr) else "BREACH"
    return val, thr, st
base_val, thr, base_st = evaluate(rows)
print("REL set:", REL)
print("eval'd formula:", repr(cov["formula"]), "| threshold:", thr, "| op:", cov["compliance_op"])
print("rp components:", [(r['txn_id'], r['counterparty'], r['amount']) for r in rows if r['amount']<0 and norm(r['counterparty']) in REL])
print("raw value:", base_val, "status:", base_st)
print("adjustments:", adjustments, "-> addback_gate YES (no includes)")
included = [r for r in rows if r["amount"]<0 and inper(r) and norm(r["counterparty"]) in REL]
flips=[]
for r in included:
    v,_,s = evaluate([x for x in rows if x is not r])
    print(f"CF remove {r['txn_id']}: raw={v:.2f} status={s} flip={s!=base_st}")
    if s!=base_st: flips.append(r)
ev = sorted(flips, key=lambda r:-abs(r["amount"]))[0]["txn_id"] if flips else None
actual = round(base_val,2)
print("ANSWER:", {"status":base_st,"actual":actual,"evidence_txn_id":ev})
