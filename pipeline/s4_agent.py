"""Final stage: per-cell pi agents (Pangolin pattern).

36 workers — one headless `pi` agent per (scenario, clause) cell, model on
Anthropic subscription OAuth (pi /login; auth.json — no API key billing). Each
cell gets a PRE-WARMED context: the harness runs a deterministic bootstrap
(ledger slice + dossier + categories + helpers) locally and embeds its printout
in the prompt, so the agent starts at compute, not exploration. The agent does
all arithmetic via the execute_code tool (persistent python sandbox,
registered by pi_ext/execute_code.ts), returns ANSWER + GATES as JSON;
gates must all be YES. Driver merges 36 cells, validates, writes
../submission.json.

Run: .venv/bin/python s4_agent.py                 # full fleet
     .venv/bin/python s4_agent.py --cell P4:6.3   # one cell (debug)
Model: PIPELINE_MODEL env, default anthropic/claude-sonnet-5 (any pi model id).
Cells cache: data/s4agent_cells/<sc>-<cl>.json — delete one to re-run it.
Trajectories: data/trajectories/s4agent-<sc>-<cl>-<ts>.jsonl
"""
import _env  # noqa: F401
import concurrent.futures
import json
import math
import os
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
MODEL = os.environ.get("PIPELINE_MODEL", "anthropic/claude-sonnet-5").removeprefix("pi/")
if "/" not in MODEL:  # bare claude-* id -> pi provider-qualified id
    MODEL = f"anthropic/{MODEL}"
WORKERS = int(os.environ.get("S4_WORKERS", "6"))
RUN_TS = time.strftime("%Y%m%d-%H%M%S")

CELLS_DIR = HERE / "data" / "s4agent_cells"
TRAJ_DIR = HERE / "data" / "trajectories"

# deterministic pre-warm, identical for every cell of a scenario -> shared frame
BOOTSTRAP = r"""
import json, re, pathlib
import pandas as pd
SC, CLAUSE = {sc!r}, {cl!r}
dossier = json.load(open('data/dossiers/%s.json' % SC))
cats = json.load(open('data/categories/%s.json' % SC))
led = pd.read_csv('../master_ledger_2025.csv', dtype={{'amount': str}})
acc = dossier['account_id']
led = led[led['account_id'].astype(str).str.startswith(acc)].copy()
led['amount'] = pd.to_numeric(led['amount'], errors='coerce')
led['category'] = led['txn_id'].map(lambda t: (cats.get(t) or {{}}).get('category'))
led['genuine'] = led['txn_id'].map(lambda t: bool((cats.get(t) or {{}}).get('genuine')))
cov = dossier['covenants'][CLAUSE]
print('=== covenant ===');  print(json.dumps(cov, ensure_ascii=False))
print('=== category_definitions ==='); print(json.dumps(dossier.get('category_definitions', {{}}), ensure_ascii=False))
print('=== related_parties ==='); print(json.dumps(dossier.get('related_parties', {{}}), ensure_ascii=False))
adjs = dossier.get('adjustments', [])
for a in adjs:
    t = a.get('txn_id')
    if t and t in cats:
        a['actual_category_of_txn'] = cats[t].get('category')
print('=== adjustments (actual_category_of_txn added deterministically; it OVERRIDES from_cats/reason prose) ===')
print(json.dumps(adjs, ensure_ascii=False))
print('=== fx / external_values ==='); print(json.dumps({{'fx': dossier.get('fx'), 'ext': dossier.get('external_values')}}, ensure_ascii=False))
gen = led[led['genuine']]
print('=== genuine ledger rows (%d; %d decoy rows suppressed) ===' % (len(gen), len(led) - len(gen)))
print(gen[['txn_id', 'date', 'category', 'amount', 'currency', 'counterparty', 'description']].to_string(index=False, max_colwidth=40))
adj_ids = {{a.get('txn_id') for a in dossier.get('adjustments', []) if a.get('txn_id')}}
extra = led[~led['genuine'] & led['txn_id'].isin(adj_ids)]
if len(extra):
    print('=== adjustment-referenced non-genuine rows ===')
    print(extra[['txn_id', 'date', 'category', 'amount', 'currency', 'counterparty', 'description']].to_string(index=False, max_colwidth=40))
"""

GATE_NAMES = ["formula_gate", "counterfactual_gate", "addback_gate", "arithmetic_gate"]

# S4_NO_EXEC=1 -> controlled experiment: identical prompt/logging, bash-only tooling
NO_EXEC = os.environ.get("S4_NO_EXEC") == "1"

PROMPT = """You are the compute agent for exactly ONE covenant cell: scenario {sc}, clause {cl}.
Interpretation is done upstream; your job is EXECUTION in code. Above is the
precomputed bootstrap: covenant dict, category definitions, related parties,
adjustments, fx/external values, and the genuine ledger rows for this borrower
(decoys suppressed — they never enter covenant math). Work from pipeline/ (cwd);
artifacts on disk: data/dossiers/{sc}.json, data/categories/{sc}.json,
../master_ledger_2025.csv.

SEMANTICS (encode as code, match exactly):
- cat(name) = sum of abs(amount) over rows with category==name AND genuine AND
  date inside the covenant period.
- rp() = sum of abs(amount) over negative genuine payments whose counterparty
  name-matches the dossier related list (normalize: lowercase, strip punctuation
  and LLP/LLC/JSC/LP/Inc suffixes). Respect dossier notes on sub-account
  exclusions (e.g. rows on ACC-XXXX-0N sub-accounts excluded).
- ext(k) = external_values[k].
- formula / threshold / applies_if are python expressions over cat/rp/ext —
  eval them with your helpers; NEVER hand-translate a formula.
- FX: convert non-USD amounts per the fx rule before summing.
- adjustments (FINAL-audit only): kind "set_amount" sets that txn's amount
  (covers empty-amount rows); kind "include" adds an off-ledger txn to its
  category; kind "exclude" KILLS that txn for ALL computations — match by
  txn_id and apply MECHANICALLY: from_cats and the reason prose are often wrong
  or narrower than reality (they may name a category the txn isn't even in).
  Do NOT reinterpret, scope-limit, or skip an exclude because its reason text
  seems to reference a different category — a cutoff exclusion removes the
  transaction, period. Match-based entries resolve by counterparty + amount
  within $1.
- ADD-BACK GUARD: an "include" into an *_addback category counts ONLY if the
  underlying real item was actually deducted through a category the formula
  subtracts; otherwise neutralize it (amount 0). Verify in code.
- status: compare the RAW (unrounded) formula value vs threshold with
  compliance_op. If applies_if evaluates false -> COMPLIANT, actual still the
  computed metric.
- actual = round(value, 2).
- evidence_txn_id: COUNTERFACTUAL LOOP in code — for each txn included in the
  metric (or adjustment-touched), remove it (for adjustment-EXCLUDED txns,
  invert: reinstate it), recompute raw, re-derive status; a txn qualifies ONLY
  if the verdict flips. No flip -> null. If MULTIPLE txns flip, tie-break in
  this fixed order: (1) a txn touched by a final-audit adjustment (reclass /
  set_amount / exclude / include), (2) a txn contributing to the metric's
  NUMERATOR (e.g. the related-party payment itself in rp() covenants), (3)
  largest absolute amount. No judgment.

ENVIRONMENT FACTS (previous agents wasted turns rediscovering these):
- master_ledger_2025.csv has NO category column. Columns are exactly:
  txn_id,date,account_id,counterparty,description,amount,currency. Categories
  and genuine flags live ONLY in data/categories/{sc}.json.
- The bootstrap's genuine-rows table is authoritative and complete — you may
  hardcode those rows as python literals instead of re-parsing the CSV; only
  read the CSV if you need decoy or sub-account rows for the counterfactual.
- Your compute tool is execute_code: python with a PERSISTENT namespace —
  variables (incl. pandas DataFrames) survive between calls. Do ALL computation
  there; one comprehensive call beats several exploratory snippets, and on
  error just re-send the corrected code (no files to patch, no sed).

EFFICIENCY: aim for ONE comprehensive execute_code call (helpers + adjustments
+ eval + counterfactual loop + provenance prints), then at most one fix-up call
on error — the namespace persists, so a fix-up only needs the corrected part.
Do not explore — everything needed is above.

FINISH: print provenance (chosen sums, raw value, threshold, op, status,
counterfactual table), then your FINAL message must be ONLY this JSON object,
no prose, no fences:
{{"ANSWER": {{"status": "COMPLIANT"|"BREACH", "actual": <float>,
   "evidence_txn_id": <str|null>}},
 "GATES": {{"formula_gate": "YES|NO", "counterfactual_gate": "YES|NO",
   "addback_gate": "YES|NO", "arithmetic_gate": "YES|NO"}}}}
GATES MUST BE COMPUTED, NOT ASSERTED. Each gate is a boolean your script
derives and prints with its evidence — hardcoding "YES" defeats their purpose:
- formula_gate: YES only if the script literally eval()'d cov['formula'] (the
  string from the dossier) against cat/rp/ext helpers. Hand-translated formula
  -> NO. Print the formula string you eval'd.
- counterfactual_gate: YES only if the removal loop ran over every included
  txn; print the per-txn flip table.
- addback_gate: YES only if every include-type adjustment was checked against
  an actual deduction (or none existed; print which case).
- arithmetic_gate: YES only if every number in ANSWER appears in executed
  output. Any NO -> fix the cause before finishing.

Ambiguity: resolve per dossier notes; if silent, follow clause_quote and print
a one-line note. Do not re-interpret documents."""



if NO_EXEC:
    PROMPT = PROMPT.replace(
        """- Your compute tool is execute_code: python with a PERSISTENT namespace —
  variables (incl. pandas DataFrames) survive between calls. Do ALL computation
  there; one comprehensive call beats several exploratory snippets, and on
  error just re-send the corrected code (no files to patch, no sed).""",
        """- Your compute tool is bash running python (heredoc or python3 -c). Do ALL
  computation in executed python; one comprehensive script beats several
  exploratory snippets. Never use sed -i; to fix a script, rewrite it whole.""")
    PROMPT = PROMPT.replace(
        """EFFICIENCY: aim for ONE comprehensive execute_code call (helpers + adjustments
+ eval + counterfactual loop + provenance prints), then at most one fix-up call
on error — the namespace persists, so a fix-up only needs the corrected part.
Do not explore — everything needed is above.""",
        """EFFICIENCY: aim for ONE comprehensive python script via bash (helpers +
adjustments + eval + counterfactual loop + provenance prints), then at most one
full-rewrite fix-up on error. Do not explore — everything needed is above.""")


def bootstrap_out(sc: str, cl: str) -> str:
    r = subprocess.run([sys.executable, "-c", BOOTSTRAP.format(sc=sc, cl=cl)],
                       capture_output=True, text=True, timeout=120, cwd=HERE)
    return (r.stdout or "") + (r.stderr or "")


def pi_final_text(jsonl: str) -> tuple[str, int, int, float]:
    """Last assistant text + summed (input, output, cost_usd) from a pi event stream."""
    text, in_t, out_t, cost = "", 0, 0, 0.0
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
            u = ev["message"].get("usage") or {}
            in_t += (u.get("input", 0) or 0) + (u.get("cacheRead", 0) or 0) + (u.get("cacheWrite", 0) or 0)
            out_t += u.get("output", 0) or 0
            cost += (u.get("cost") or {}).get("total", 0) or 0
    return text, in_t, out_t, cost


def validate_answer(ans, gates, txn_ids: set) -> list[str]:
    errs = []
    if not isinstance(ans, dict):
        return ["ANSWER missing or not a dict"]
    if not isinstance(gates, dict):
        return ["GATES missing or not a dict"]
    errs += [f"gate {g} = {gates.get(g)!r}" for g in GATE_NAMES if gates.get(g) != "YES"]
    if ans.get("status") not in ("COMPLIANT", "BREACH"):
        errs.append(f"bad status {ans.get('status')!r}")
    if not isinstance(ans.get("actual"), (int, float)):
        errs.append("actual not numeric")
    elif not math.isfinite(ans["actual"]):
        # inf/nan means a zero denominator upstream (usually a category with no
        # genuine rows); it also serialises as invalid JSON
        errs.append(f"actual is not finite ({ans['actual']}) — a denominator is "
                    f"zero; recheck which ledger rows feed it")
    ev = ans.get("evidence_txn_id")
    if ev is not None and ev not in txn_ids:
        errs.append(f"evidence {ev!r} not a ledger txn id")
    return errs


def run_cell(sc: str, cl: str, txn_ids: set) -> dict:
    tag = f"{sc}-{cl.replace('.', '')}"
    done_p = CELLS_DIR / f"{tag}.json"
    if done_p.exists():  # completed in an earlier (partial) run
        ans = json.loads(done_p.read_text())
        print(f"  {sc} {cl}: cached {ans['status']} {ans['actual']}", flush=True)
        return {"sc": sc, "cl": cl, "answer": ans}
    traj = TRAJ_DIR / f"s4agent-{tag}-{RUN_TS}.jsonl"

    def log(ev):
        with open(traj, "a") as f:
            f.write(json.dumps(ev, ensure_ascii=False, default=str) + "\n")

    boot = bootstrap_out(sc, cl)
    log({"event": "bootstrap", "output": boot})
    base = (f"SANDBOX BOOTSTRAP OUTPUT (precomputed for you):\n{boot}\n\n" +
            PROMPT.format(sc=sc, cl=cl))
    prompt = base
    for attempt in range(3):
        state = CELLS_DIR / f"state_{tag}.pkl"
        if attempt == 0:
            state.unlink(missing_ok=True)
        env = {**os.environ, "S4_STATE_FILE": str(state), "S4_PYTHON": sys.executable}
        cmd = ["pi", "--mode", "json", "--no-session", "--model", MODEL]
        if not NO_EXEC:
            cmd += ["-e", str(HERE / "pi_ext" / "execute_code.ts")]
        cmd += ["--tools", "read,bash,grep,find,ls,edit,write" +
                ("" if NO_EXEC else ",execute_code"), prompt]
        out = subprocess.run(cmd, capture_output=True, text=True,
                             timeout=2400, cwd=HERE, env=env)
        # full agent trace: every assistant message (thinking/text/tool calls) and
        # every tool execution, minus the per-token message_update spam
        KEEP = {"message_end", "tool_execution_start", "tool_execution_end"}
        for line in out.stdout.splitlines():
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            if ev.get("type") in KEEP:
                s = json.dumps(ev, ensure_ascii=False, default=str)
                if len(s) > 20000:  # truncate giant tool outputs, keep structure
                    ev = {"type": ev.get("type"), "truncated": True, "head": s[:20000]}
                log({"event": "pi_stream", "attempt": attempt, "ev": ev})
        text, in_t, out_t, cost = pi_final_text(out.stdout)
        text = text.strip()
        with open(HERE / "data" / "llm_usage.jsonl", "a") as uf:
            uf.write(json.dumps({"stage": "s4_agent", "model": MODEL, "in": in_t,
                                 "out": out_t, "cost_usd": round(cost, 6)}) + "\n")
        log({"event": "pi_attempt", "attempt": attempt, "final_text": text[:2000],
             "in_tokens": in_t, "out_tokens": out_t, "stderr": out.stderr[:300]})
        if "{" in text:
            text = text[text.index("{"):text.rindex("}") + 1]
        try:
            parsed = json.loads(text)
            ans, gates = parsed.get("ANSWER"), parsed.get("GATES")
            errs = validate_answer(ans, gates, txn_ids)
        except (json.JSONDecodeError, ValueError, AttributeError) as e:
            errs, ans = [f"final message not valid JSON: {e}"], None
        if ans is not None and not errs:
            log({"event": "cell_done", "answer": ans})
            done_p.write_text(json.dumps(ans, ensure_ascii=False))
            print(f"  {sc} {cl}: {ans['status']} {ans['actual']} ev={ans['evidence_txn_id']}", flush=True)
            return {"sc": sc, "cl": cl, "answer": ans}
        prompt = base + ("\n\nPREVIOUS ATTEMPT INVALID:\n- " + "\n- ".join(errs) +
                         "\nRedo carefully; final message = ONLY the JSON object.")
    print(f"  {sc} {cl}: FAILED (3 pi attempts)", flush=True)
    return {"sc": sc, "cl": cl, "answer": None}


def main():
    import csv
    CELLS_DIR.mkdir(exist_ok=True)
    TRAJ_DIR.mkdir(exist_ok=True)
    template = json.loads((ROOT / "submission_template.json").read_text())
    tmpl_answers = template.get("answers") or template.get("scenarios") or {}
    txn_ids = {r["txn_id"] for r in csv.DictReader(open(ROOT / "master_ledger_2025.csv"))}

    only = None
    if "--cell" in sys.argv:
        sc, cl = sys.argv[sys.argv.index("--cell") + 1].split(":")
        only = (sc, cl)

    cells = [(sc, cl) for sc, clauses in tmpl_answers.items() for cl in clauses
             if only is None or (sc, cl) == only]
    print(f"model={MODEL} cells={len(cells)} workers={WORKERS}", flush=True)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as ex:
        for r in ex.map(lambda c: run_cell(c[0], c[1], txn_ids), cells):
            results.append(r)

    failed = [(r["sc"], r["cl"]) for r in results if r["answer"] is None]
    if failed:
        sys.exit(f"cells failed: {failed}; per-cell trajectories in {TRAJ_DIR}")

    if only:
        return  # single-cell debug run: no submission write

    answers = {}
    for r in results:
        answers.setdefault(r["sc"], {})[r["cl"]] = r["answer"]
    sub = {k: v for k, v in template.items() if k not in ("answers", "scenarios")}
    prev = ROOT / "submission.json"
    if prev.exists():
        old = json.loads(prev.read_text())
        for k in ("team", "contact_email"):
            if old.get(k):
                sub[k] = old[k]
    sub["model"] = MODEL
    sub["answers"] = answers
    prev.write_text(json.dumps(sub, ensure_ascii=False, indent=1))
    print(f"submission written: {prev}")


if __name__ == "__main__":
    main()
