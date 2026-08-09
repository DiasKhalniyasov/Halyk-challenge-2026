"""Diff independent verifier re-derivations (data/verify.json) against pipeline
artifacts. Agreement = confidence; disagreement = cell to re-examine.
On the hidden set (no ground truth) this replaces the scoring loop.
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
_ver_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "data" / "verify.json"
VER = json.loads(_ver_path.read_text())
REG = json.loads((HERE / "data" / "registry.json").read_text())
SUB = json.loads((HERE.parent / "submission.json").read_text())
LEDGER_AMT = {r["txn_id"]: abs(float(r["amount"] or 0))
              for r in csv.DictReader(open(HERE.parent / "master_ledger_2025.csv"))}


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def main():
    flags = []
    for sc, v in VER.items():
        d = json.loads((HERE / "data" / "dossiers" / f"{sc}.json").read_text())
        # 1. active agreement choice (vs registry)
        v_agr = v["current_agreement_file"]
        reg_agr = {r["file"] for r in REG if r.get("doc_type") == "credit_agreement"
                   and not r.get("is_stale")}
        if v_agr not in reg_agr:
            flags.append((sc, "agreement", f"verifier picked {v_agr}, not in registry current set"))
        # 2. thresholds
        for cl, vc in v.get("clauses", {}).items():
            dc = d["covenants"].get(cl)
            if not dc:
                flags.append((sc, f"{cl}", "missing in dossier"))
                continue
            dt = num(dc.get("threshold"))
            vt = num(vc.get("threshold"))
            if dt is not None and vt is not None and abs(dt - vt) > max(0.005, abs(dt) * 0.001):
                flags.append((sc, f"{cl} threshold", f"verifier {vt} vs dossier {dt}"))
            if dc.get("compliance_op") != vc.get("op"):
                flags.append((sc, f"{cl} op", f"verifier {vc.get('op')} vs dossier {dc.get('compliance_op')}"))
        # 3. related parties
        vr, dr = v.get("related_parties", {}), d.get("related_parties", {})
        if num(vr.get("threshold_pct")) != num(dr.get("threshold_pct")):
            flags.append((sc, "rp threshold", f"verifier {vr.get('threshold_pct')} vs dossier {dr.get('threshold_pct')}"))
        strip = lambda n: re.split(r"\s*[(—]|\s+-\s+", n)[0]
        norm = lambda n: re.sub(r"[^a-zа-я0-9 ]", "", strip(n).lower()).replace(" llp", "").strip()
        if {norm(x) for x in vr.get("related", [])} != {norm(x) for x in dr.get("related", [])}:
            flags.append((sc, "rp set", f"verifier {vr.get('related')} vs dossier {dr.get('related')}"))
        # 3b. verifier internal consistency: a "related" entry whose own stated
        # percentage is below the verifier's own threshold is a self-contradiction
        thr = num(vr.get("threshold_pct"))
        if thr:
            for name in vr.get("related", []) or []:
                m = re.search(r"(\d+(?:\.\d+)?)\s*%", name)
                if m and float(m.group(1)) < thr:
                    flags.append((sc, "rp self-contra",
                                  f"verifier marks related but {m.group(1)}% < its own threshold {thr}%: {name[:60]}"))
            # per_counterparty (new schema): related flag must match the effective-pct
            # inequality, and every related entry must appear in per_counterparty
            pc = vr.get("per_counterparty") or []
            for row in pc:
                eff = num(row.get("effective_pct"))
                if eff is not None and bool(row.get("related")) != (eff >= thr):
                    flags.append((sc, "rp pc-contra",
                                  f"{row.get('name','?')[:40]}: related={row.get('related')} but effective {eff}% vs threshold {thr}%"))
            if pc:
                pc_related = {norm(r.get("name", "")) for r in pc if r.get("related")}
                if {norm(x) for x in vr.get("related", [])} != pc_related:
                    flags.append((sc, "rp list-mismatch",
                                  f"related list {vr.get('related')} != per_counterparty related {sorted(pc_related)}"))
        # 4. final adjustments (txn-resolved ones)
        # resolve both sides to amounts (dossier adjustments may be match-based,
        # addbacks may live in external_values)
        v_amt = {round(abs(a.get("amount", 0)), 2) for a in v.get("final_adjustments", [])}
        d_amt = {round(abs(a.get("amount") or a.get("match", {}).get("amount")
                           or LEDGER_AMT.get(a.get("txn_id"), 0)), 2)
                 for a in d.get("adjustments", [])}
        d_amt |= {round(abs(x), 2) for x in d.get("external_values", {}).values()
                  if isinstance(x, (int, float))}
        # tolerate FX re-statements: verifier may report a converted USD amount
        ex = (d.get("fx", {}).get("eur_usd_examples") or [{}])[0]
        if ex.get("eur"):
            rate = ex["usd"] / ex["eur"]
            d_amt |= {round(a * rate, 2) for a in list(d_amt)}
        unmatched = {a for a in v_amt if a and all(abs(a - b) > 1 for b in d_amt)}
        if unmatched:
            flags.append((sc, "adjustments", f"verifier amounts not in dossier: {unmatched}"))
        # 5. evidence
        v_ev = {}
        for e in v.get("evidence_links", []):
            v_ev.setdefault(e["clause"], set()).add(e["txn_id"])
        for cl, cell in SUB["answers"][sc].items():
            if cell.get("evidence_txn_id") and cl in v_ev and cell["evidence_txn_id"] not in v_ev[cl]:
                flags.append((sc, f"{cl} evidence", f"verifier {v_ev[cl]} vs submission {cell['evidence_txn_id']}"))
        for a in v.get("anomalies", []) or []:
            flags.append((sc, "anomaly", a))
    for sc, kind, msg in flags:
        print(f"{sc:>4} {kind:<16} {msg}")
    print(f"\n{len(flags)} flags across {len(VER)} scenarios")


if __name__ == "__main__":
    main()
