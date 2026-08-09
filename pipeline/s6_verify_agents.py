"""Independent verification via pi agents (https://github.com/earendil-works/pi).
Spawns one headless `pi` per scenario; each re-derives the covenant audit trail from
RAW files only (ledger + data/txt) with read/bash/grep tools, banned from reading
pipeline outputs. Writes data/verify.json for s6_verify_diff.py.

Requires: npm i -g @earendil-works/pi-coding-agent  +  a provider (pi /login OAuth
or an API key in env). Model via PI_MODEL; otherwise resolved by available key:
OPENAI_API_KEY -> openai/gpt-5.6-terra, GEMINI_API_KEY -> google/gemini-3.6-flash,
else "sonnet" (pi Anthropic auth).
"""
import _env  # noqa: F401  (loads pipeline/.env)
import concurrent.futures
import json
import os
import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
# pi reads ANTHROPIC_API_KEY; accept CLAUDE_API_KEY as an alias
if os.environ.get("CLAUDE_API_KEY") and not os.environ.get("ANTHROPIC_API_KEY"):
    os.environ["ANTHROPIC_API_KEY"] = os.environ["CLAUDE_API_KEY"]
MODEL = os.environ.get("PI_MODEL") or (
    "anthropic/claude-sonnet-5" if os.environ.get("ANTHROPIC_API_KEY")
    else "openai/gpt-5.6-terra" if os.environ.get("OPENAI_API_KEY")
    else "google/gemini-3.6-flash" if os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    else "sonnet")
TAG = os.environ.get("VERIFY_TAG", "")  # e.g. "sonnet5" -> verify.sonnet5.json
OUT = HERE / "data" / (f"verify.{TAG}.json" if TAG else "verify.json")

from common import scenario_accounts
SCENARIOS = sorted(scenario_accounts())

SCHEMA_HINT = """{
 "scenario": "", "account_id": "", "company": "",
 "current_agreement_file": "<stem of ACTIVE credit agreement>",
 "superseded_files": ["<stale/draft stems with banner quotes>"],
 "clauses": {"6.1": {"metric": "", "op": "<= or >=", "threshold": 0.0, "threshold_is_coefficient": true,
   "term_resolutions": [{"term": "<defined-term modifier in clause text>", "resolution": "<what data satisfies it>", "source": "<doc stem or 'ledger'>"}],
   "external_value": null}},
 "related_parties": {"threshold_pct": 0.0,
   "how_pct_computed": "<VERBATIM prose rule (effective/indirect share etc.) or 'table values used directly'>",
   "per_counterparty": [{"name": "", "table_pct": 0.0, "effective_pct": 0.0, "computation": "<arithmetic if a rule applies>", "related": false}],
   "related": [""], "near_misses": [""]},
 "table_prose_checks": [{"table": "<which table, which doc>", "prose_effect": "<verbatim modifying sentence or 'no modifying prose'>"}],
 "final_adjustments": [{"desc": "", "txn_id": "", "amount": 0.0, "source_file": ""}],
 "draft_proposals_ignored": [""],
 "evidence_links": [{"clause": "", "txn_id": "", "basis": "<counterfactual with both numbers>"}],
 "anomalies": [""]
}"""

PROMPT = """Independent covenant audit-trail verification for scenario {sc} of the Halyk challenge.
Working dir: {root}. Raw sources ONLY:
- master_ledger_2025.csv  (txn ids TXN-{sc}-NNNN reveal the account_id)
- pipeline/data/txt/*.txt (plain-text extractions of all corpus documents)
- CASE.ru.md (task rules)

STRICT CONTAMINATION BAN: do NOT open ground_truth.json, submission.json,
pipeline/data/dossiers/, pipeline/data/registry.json, pipeline/data/categories/,
pipeline/data/trace.json, pipeline/data/verify.json, or OPINION.md.
Derive everything yourself with grep/awk/read. Your value is INDEPENDENCE.

Method:
1. awk the ledger for TXN-{sc}- rows -> account_id; note EUR rows / empty amounts.
2. grep pipeline/data/txt for that account id -> borrower's docs. Read each fully.
   Classify: active 2025 agreement vs superseded 2024 ("НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ"),
   final audit report/FS notes vs draft worksheet ("ЗАМЕНЕНА окончательным"), KYC.
3. From the ACTIVE agreement extract Статья 6 clauses 6.1/6.2/6.3: metric, direction,
   numeric limit, coefficient-vs-dollar.
4. From KYC: ownership table, ITS threshold %, related list, near-misses.
5. From FINAL audit docs only: every covenant adjustment; resolve each to a ledger
   txn_id by grepping amount/counterparty. List draft proposals separately as ignored.
6. Evidence: per clause, the single determinative txn (whose reclassification/inclusion/
   exclusion/related-party status decides the verdict) with doc basis.
7. External values (parent-company figures, off-ledger liabilities): locate source doc
   by grepping entity names across ALL of pipeline/data/txt; record in external_value.

HARD RULES — each exists because a previous verifier missed exactly this; none optional:
R1 TABLE-PROSE CROSS-EXAM: after extracting ANY table, re-read surrounding paragraphs:
   does any sentence modify how the table's values are used (effective/indirect share,
   computation basis, exclusions)? Record every table in table_prose_checks with the
   verbatim sentence or "no modifying prose".
R2 PROVENANCE: every number cites its source (doc stem + verbatim quote, or txn_id).
   Every defined-term modifier in a clause (Группы, консолидированной отчётности,
   аудированной отчётности, Ограниченные платежи, ...) is resolved to a concrete data
   source in term_resolutions BEFORE any arithmetic. "Group capex per consolidated
   statements" means borrower ledger capex is NOT a substitute — an unresolved modifier
   is a blocking anomaly, never something to gloss over.
R3 COMPUTED EVIDENCE: never chosen by judgment. Compute the metric, recompute with the
   candidate txn removed/reverted; only a verdict flip qualifies. State both numbers in
   basis ("with: 0.42 breach; without TXN-X: 0.21 compliant"). A merely-contributing
   txn (largest, latest, most salient) is NEVER evidence.
R4 PER-COUNTERPARTY VERDICTS: every KYC ownership-table row gets an explicit inequality
   against threshold_pct using the EFFECTIVE percentage per R1's prose rule
   (per_counterparty), arithmetic shown when a computation rule applies.

FINAL OUTPUT: print ONLY a JSON object matching this schema, no prose, no fences:
{schema}"""


import time

# one directory per run so a failed rerun can never overwrite earlier trajectories
TRAJ = HERE / "data" / "trajectories" / f"{TAG or 'run'}-{time.strftime('%Y%m%d-%H%M%S')}"
TRAJ.mkdir(parents=True, exist_ok=True)


def final_text(jsonl: str) -> str:
    """Last assistant message text from a pi --mode json event stream."""
    text = ""
    for line in jsonl.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "message_end" and ev.get("message", {}).get("role") == "assistant":
            parts = ev["message"].get("content", [])
            if isinstance(parts, str):
                text = parts
            else:
                text = "".join(p.get("text", "") for p in parts if isinstance(p, dict))
    return text


def verify(sc):
    prompt = PROMPT.format(sc=sc, root=ROOT, schema=SCHEMA_HINT)
    for attempt in range(2):
        p = prompt if attempt == 0 else prompt + \
            "\nPREVIOUS OUTPUT WAS NOT VALID JSON. Print only the JSON object."
        out = subprocess.run(
            ["pi", "--mode", "json", "--no-session", "--model", MODEL,
             "--tools", "read,bash,grep,find,ls", p],
            capture_output=True, text=True, timeout=1800, cwd=ROOT,
        )
        # event stream = the agent's trajectory; keep locally, minus the per-token
        # message_update spam (full message repeated each delta -> 30-60MB raw)
        KEEP = {"agent_start", "agent_end", "turn_start", "turn_end", "message_end",
                "tool_execution_start", "tool_execution_end"}
        compact = "\n".join(
            ln for ln in out.stdout.splitlines()
            if (lambda e: e and e.get("type") in KEEP)(
                json.loads(ln) if ln.startswith("{") else None))
        (TRAJ / f"{sc}.attempt{attempt}.jsonl").write_text(compact)
        t = final_text(out.stdout).strip()
        if "{" in t:
            t = t[t.index("{"):t.rindex("}") + 1]
        try:
            return sc, json.loads(t)
        except (json.JSONDecodeError, ValueError):
            continue
    # surface an API/provider error from the event stream if present
    err = ""
    for ln in out.stdout.splitlines():
        try:
            m = json.loads(ln).get("message", {})
            if m.get("stopReason") == "error":
                err = (m.get("errorMessage") or "")[:300]
        except json.JSONDecodeError:
            pass
    raise RuntimeError(f"{sc}: pi returned no valid JSON; api_error={err}; stderr={out.stderr[:200]}")


def main():
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for sc, r in ex.map(verify, SCENARIOS):
            results[sc] = r
            print(sc, "ok:", r.get("account_id"), r.get("current_agreement_file"))
    OUT.write_text(json.dumps(results, ensure_ascii=False, indent=1))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
