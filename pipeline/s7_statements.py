"""Statement-driven verification of the current solution.

Per borrower, three LLM passes over RAW extracted documents (never our dossiers):
  1. PLANNER  — writes the atomic, citable statements a covenant verdict depends on
                (incl. negative completeness obligations: "no other adjustment exists")
  2. PROVER   — establishes each statement with a verbatim quote + source file
  3. REFUTER  — adversarial: tries to break every established statement
Then code compares established statements against the pipeline's dossier facts and
prints contested / unproven / mismatched items. Output: data/statements/<sc>.json
"""
import _env  # noqa: F401
import concurrent.futures
import json
import pathlib
import re

from common import scenario_accounts
from llm import llm

HERE = pathlib.Path(__file__).parent
TXT = HERE / "data" / "txt"
REG = json.loads((HERE / "data" / "registry.json").read_text())
DOSSIERS = HERE / "data" / "dossiers"
OUT = HERE / "data" / "statements"
OUT.mkdir(exist_ok=True)

PLAN = """You are planning the verification of loan covenants for {company} ({acc}).
Below are this borrower's documents (agreements incl. superseded editions, KYC, audit
reports incl. drafts). Write the COMPLETE list of atomic statements that together
determine the verdicts for clauses 6.1, 6.2, 6.3. Each statement must be independently
checkable against a specific document passage. Include, at minimum, statement kinds:
- doc_selection: which agreement edition is active / which audit doc is final vs draft
- clause_terms: metric definition, direction, numeric threshold, coefficient-vs-dollar
- related_party: the KYC threshold, HOW percentages are computed per the KYC prose,
  and for EACH counterparty in the ownership table whether it is related
- adjustment: each covenant adjustment a FINAL audit document establishes
- negative: completeness claims ("no final document establishes any further adjustment
  affecting clause X", "no other document supersedes Y")
- external_value: any number the clauses need that is not in the borrower's ledger
Return ONLY JSON: {{"statements": [{{"id": "S1", "kind": "...", "claim": "<one precise
sentence with concrete numbers/names>", "clause": "6.1|6.2|6.3|all"}}]}}

DOCUMENTS:
{docs}"""

PROVE = """Verify each statement against the documents below. For each return:
verdict "holds" | "fails" | "undetermined", a VERBATIM quote proving it (or the best
counter-passage if it fails), and the source file id. Judge strictly from the text.
Return ONLY JSON: {{"results": [{{"id": "S1", "verdict": "holds", "quote": "...",
"source": "<file id>"}}]}}

STATEMENTS:
{statements}

DOCUMENTS:
{docs}"""

REFUTE = """Adversarial review. For each statement below (currently believed to hold),
actively try to REFUTE it using the documents: look for superseding editions, prose
rules that change computations, contradicting passages, or reasons the quote does not
prove the claim. Return ONLY JSON:
{{"results": [{{"id": "S1", "verdict": "upheld" | "refuted", "reason": "...",
"counter_quote": "<verbatim or ''>"}}]}}

STATEMENTS (with their supporting quotes):
{statements}

DOCUMENTS:
{docs}"""


def docs_for(acc):
    files = [r["file"] for r in REG if r.get("account_id", "").startswith(acc)]
    parts = []
    for f in files:
        p = TXT / f"{f}.txt"
        if p.exists():
            parts.append(f"===== {f} =====\n{p.read_text()}")
    return "\n\n".join(parts)


def run_scenario(sc, acc):
    company = next((r.get("company") for r in REG
                    if r.get("account_id") == acc and not r.get("is_stale")), "?")
    docs = docs_for(acc)
    plan = llm(PLAN.format(company=company, acc=acc, docs=docs))
    stmts = plan["statements"]
    proofs = llm(PROVE.format(statements=json.dumps(stmts, ensure_ascii=False), docs=docs))
    pmap = {r["id"]: r for r in proofs["results"]}
    held = [{**s, **pmap.get(s["id"], {})} for s in stmts
            if pmap.get(s["id"], {}).get("verdict") == "holds"]
    ref = llm(REFUTE.format(statements=json.dumps(held, ensure_ascii=False), docs=docs))
    rmap = {r["id"]: r for r in ref["results"]}

    report = []
    for s in stmts:
        pr = pmap.get(s["id"], {"verdict": "unproven"})
        rf = rmap.get(s["id"], {})
        status = pr.get("verdict", "unproven")
        if status == "holds" and rf.get("verdict") == "refuted":
            status = "refuted"
        report.append({**s, "status": status, "quote": pr.get("quote", ""),
                       "source": pr.get("source", ""),
                       "refutation": rf.get("reason", "") if status == "refuted" else ""})
    (OUT / f"{sc}.json").write_text(json.dumps(report, ensure_ascii=False, indent=1))
    return sc, report


def compare(sc, report):
    """Code-side cross-check of established statements vs the pipeline dossier."""
    d = json.loads((DOSSIERS / f"{sc}.json").read_text())
    flags = []
    for s in report:
        if s["status"] in ("fails", "refuted", "undetermined", "unproven"):
            flags.append((s["status"].upper(), s["id"], s["claim"][:100]))
            continue
        claim = s["claim"]
        # numeric cross-check: thresholds named in clause_terms statements must
        # appear in the dossier's covenant for that clause
        if s["kind"] == "clause_terms" and s.get("clause") in d["covenants"]:
            cov = d["covenants"][s["clause"]]
            nums = re.findall(r"\d[\d,]*\.?\d*", claim.replace(",", ""))
            thr = str(cov.get("threshold", ""))
            if nums and not any(n in thr or n in cov.get("formula", "") for n in nums):
                flags.append(("DOSSIER-MISMATCH", s["id"],
                              f"{claim[:80]} vs dossier threshold {thr}"))
    return flags


def main():
    scen = scenario_accounts()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for sc, report in ex.map(lambda kv: run_scenario(*kv), scen.items()):
            flags = compare(sc, report)
            n = len(report)
            ok = sum(1 for s in report if s["status"] == "holds")
            print(f"{sc}: {ok}/{n} statements hold")
            for f in flags:
                print(f"   {f[0]:<16} {f[1]} {f[2]}")


if __name__ == "__main__":
    main()
