"""Deterministic covenant computation. No LLM.
Applies final-audit adjustments, FX, related-party marking; evaluates each
covenant formula; picks evidence_txn_id as the single txn whose special
treatment, when reverted, flips the verdict.
"""
import csv
import datetime
import json
import pathlib
import re

HERE = pathlib.Path(__file__).parent
DOSSIERS = HERE / "data" / "dossiers"
CATS = HERE / "data" / "categories"
LEDGER = HERE.parent / "master_ledger_2025.csv"
TEMPLATE = HERE.parent / "submission_template.json"
OUT = HERE.parent / "submission.json"
TRACE = HERE / "data" / "trace.json"

DEFAULT_EUR_USD = 1.16


def norm(s):
    s = re.sub(r"[«»\"'`,.]", "", s.lower())  # delete punctuation: L.L.P. == LLP
    return re.sub(r"\s+", " ", s).strip()


def name_match(counterparty, name):
    a, b = norm(counterparty), norm(name)
    return b in a or a in b


class Txn:
    def __init__(self, r, fx):
        self.id = r["txn_id"]
        self.date = r["date"]
        self.counterparty = r["counterparty"]
        self.desc = r["description"]
        amt = float(r["amount"]) if r["amount"] else 0.0
        self.amount = amt * (fx if r["currency"] == "EUR" else 1.0)
        self.category = None
        self.genuine = True
        self.related = False
        self.excluded = False


def load_txns(sc, dossier, cats):
    fx = DEFAULT_EUR_USD
    ex = dossier.get("fx", {}).get("eur_usd_examples") or []
    if ex and ex[0].get("eur"):
        fx = ex[0]["usd"] / ex[0]["eur"]
    adj_ids = {a.get("txn_id") for a in dossier.get("adjustments", [])}
    txns = []
    with open(LEDGER) as f:
        for r in csv.DictReader(f):
            if r["txn_id"].startswith(f"TXN-{sc}-"):
                t = Txn(r, fx)
                c = cats.get(t.id, {})
                t.category = c.get("category", "other")
                t.genuine = bool(c.get("genuine", True))
                txns.append(t)
    rel_names = dossier.get("related_parties", {}).get("related", []) or []
    for t in txns:
        t.related = any(name_match(t.counterparty, n) for n in rel_names)
        if t.related or t.id in adj_ids:
            t.genuine = True  # auditor/KYC-referenced lines are real by construction
    return txns


def apply_adjustments(txns, adjustments, skip_idx=None):
    txns = {t.id: t for t in txns}
    synthetic = []
    for i, a in enumerate(adjustments):
        if i == skip_idx:
            continue
        kind = a.get("kind")
        target = None
        if a.get("txn_id"):
            target = txns.get(a["txn_id"])
        elif a.get("match"):
            m = a["match"]
            for t in txns.values():
                if name_match(t.counterparty, m.get("counterparty", "")) and \
                        abs(abs(t.amount) - abs(m.get("amount", 0))) < 1.0:
                    target = t
                    break
        if kind == "set_amount" and target:
            target.amount = -abs(a["amount"]) if target.amount <= 0 else abs(a["amount"])
        elif kind == "set_amount" and a.get("txn_id") and a["txn_id"] not in txns:
            pass  # txn absent entirely -> treat as include
        elif kind == "reclass" and target:
            target.category = a["to_cat"]
        elif kind == "exclude" and target:
            target.excluded = True
        elif kind == "include":
            t = Txn({"txn_id": f"OFFLEDGER-{i}", "date": "2025-06-30",
                     "counterparty": a.get("counterparty", ""), "description": a.get("reason", ""),
                     "amount": str(-abs(a["amount"])), "currency": "USD"}, 1.0)
            t.category = a["category"]
            synthetic.append(t)
    return list(txns.values()) + synthetic


def evaluate(cov, txns, external, unrelate_id=None):
    p0, p1 = cov.get("period") or ["2025-01-01", "2025-12-31"]

    def in_period(t):
        return p0 <= t.date <= p1

    def cat(name):
        return sum(abs(t.amount) for t in txns
                   if t.category == name and t.genuine and not t.excluded and in_period(t))

    def rp():
        return sum(abs(t.amount) for t in txns
                   if t.related and t.id != unrelate_id and t.amount < 0
                   and not t.excluded and in_period(t))

    def ext(k):
        return external[k]

    env = {"cat": cat, "rp": rp, "ext": ext, "abs": abs, "max": max, "min": min,
           "__builtins__": {}}
    value = eval(cov["formula"], env)  # noqa: S307 - dossier-authored mini-DSL
    threshold = eval(str(cov["threshold"]), env)  # noqa: S307
    applies = cov.get("applies_if")
    if applies not in (None, "", "null") and not eval(str(applies), env):  # noqa: S307
        return round(value, 2), "COMPLIANT"  # springing covenant not triggered
    ok = value <= threshold if cov["compliance_op"] == "<=" else value >= threshold
    return round(value, 2), ("COMPLIANT" if ok else "BREACH")


def compute_scenario(sc):
    dossier = json.loads((DOSSIERS / f"{sc}.json").read_text())
    cats = json.loads((CATS / f"{sc}.json").read_text())
    base_txns = load_txns(sc, dossier, cats)
    adjustments = dossier.get("adjustments", [])
    results = {}
    for clause, cov in dossier["covenants"].items():
        txns = apply_adjustments(load_txns(sc, dossier, cats), adjustments)
        # add-backs count only if the underlying item was actually deducted through a
        # category the formula subtracts: resolve each addback ext to its ledger txn by
        # amount; zero it when that txn's category is not referenced by the formula
        external = dict(dossier.get("external_values", {}))
        for k, v in list(external.items()):
            if "addback" in k.lower() and isinstance(v, (int, float)) and v:
                t = next((t for t in txns if abs(abs(t.amount) - abs(v)) < 1.0 and t.genuine), None)
                if t and f"cat('{t.category}')" not in cov["formula"]:
                    external[k] = 0.0
        # same rule for include-adjustments: a synthetic add-back that duplicates a
        # REAL ledger item counts only if that item's own category is deducted by
        # the formula (never add back what was never subtracted)
        for t in txns:
            if t.id.startswith("OFFLEDGER"):
                twin = next((r for r in txns if not r.id.startswith("OFFLEDGER")
                             and r.genuine and abs(abs(r.amount) - abs(t.amount)) < 1.0), None)
                if twin and f"cat('{twin.category}')" not in cov["formula"]:
                    t.excluded = True
        actual, status = evaluate(cov, txns, external)

        # evidence: single txn whose treatment (final adjustment applied, draft
        # proposal rejected, related-party marking) determines the verdict —
        # revert/apply it and see if status flips. Final adjustments take priority.
        evidence = None
        candidates = []  # (label, skip_idx, unrelate_id, extra_reclass, txn_id)
        for i, a in enumerate(adjustments):
            tid = a.get("txn_id")
            if not tid and a.get("match"):
                m = a["match"]
                tid = next((t.id for t in base_txns
                            if name_match(t.counterparty, m.get("counterparty", ""))
                            and abs(abs(t.amount) - abs(m.get("amount", 0))) < 1.0), None)
            if tid and not tid.startswith("OFFLEDGER"):
                # reverting a reclass must force the txn back to from_cat — the
                # classifier may already label it at the reclassified category
                rev = (tid, a["from_cat"]) if a.get("kind") == "reclass" and a.get("from_cat") else None
                candidates.append((f"adj{i}:{a['kind']}", i, None, rev, tid))
        for q in dossier.get("quarantined", []):
            if q.get("txn_id") and q.get("proposed_to_cat"):
                candidates.append((f"quar:{q['txn_id']}", None, None,
                                   (q["txn_id"], q["proposed_to_cat"]), q["txn_id"]))
        if "rp(" in cov["formula"] + str(cov["threshold"]):
            for t in base_txns:
                if t.related and t.amount < 0:
                    candidates.append((f"rp:{t.id}", None, t.id, None, t.id))
        for label, skip, unrel, reclass, tid in candidates:
            txns2 = apply_adjustments(load_txns(sc, dossier, cats), adjustments, skip_idx=skip)
            if reclass:  # what if the rejected draft proposal had been applied?
                for t in txns2:
                    if t.id == reclass[0]:
                        t.category = reclass[1]
            _, status2 = evaluate(cov, txns2, external, unrelate_id=unrel)
            if status2 != status:
                evidence = tid
                break
        results[clause] = {"status": status, "actual": actual, "evidence_txn_id": evidence}
    return results


def main():
    template = json.loads(TEMPLATE.read_text())
    trace = {}
    for sc in template["answers"]:
        res = compute_scenario(sc)
        for clause in template["answers"][sc]:
            if clause in res:
                template["answers"][sc][clause] = res[clause]
        trace[sc] = res
        print(sc, json.dumps(res, ensure_ascii=False))
    template["team"] = "dias"
    template["contact_email"] = "diaskhalniyasov@gmail.com"
    template["model"] = "claude-opus-5"
    OUT.write_text(json.dumps(template, ensure_ascii=False, indent=1))
    TRACE.write_text(json.dumps(trace, ensure_ascii=False, indent=1))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
