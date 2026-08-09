if you have anytroubles feel free to reach out @dias_kh in Telegram


run logs:
- pipeline/archive/2026-08-09-opus-vision/ 
- pipeline/archive/2026-08-09-sonnet-vision/ 

to reproduce you can run with claude subscription (still charges for usage credits), or use api key
it will take ~20-40$

and if you dont want to spend money, you can look at agent's trajectories at pipeline/data/trajectories
and intermediate results (how i preprocessed pdf docs to jsons) at pipeline/data


## pipeline
1. ocr (docling + claude for non readable images)
2. Create json db like files where agent can read everything related to company/case
3. run pi agent to answer 

# Halyk Covenant Pipeline — Runbook

One command turns a folder of dirty PDFs + a transaction ledger into `submission.json`
(12 borrowers × 3 covenants = 36 answers), with per-stage timing, token usage,
and a full audit trail for every answer.

---

## 1. One-time setup (~5 minutes)

### 1.1 Python environment

```bash
cd pipeline
python3 -m venv .venv
.venv/bin/pip install docling easyocr pandas anthropic openai
```

### 1.2 pi agent (runs the LLM stages on your Claude subscription — no API key needed)

```bash
npm i -g @earendil-works/pi-coding-agent
pi          # opens the interactive UI
/login      # pick "Anthropic" → browser OAuth → done, then quit pi
```

That's it. Verify login worked:

```bash
python3 -c "import json,pathlib; print(json.load(open(pathlib.Path.home()/'.pi/agent/auth.json')).keys())"
# should print: dict_keys([... 'anthropic' ...])
```

### 1.3 (Optional) API keys

Only needed if you want alternative LLM backends. Put them in `pipeline/.env`:

```
CLAUDE_API_KEY=sk-ant-...     # Anthropic API billing instead of subscription
OPENAI_API_KEY=sk-...         # GPT backend for s1-s3
```

With no keys and just the pi login, everything runs on your Claude subscription
at $0 marginal cost.

---

## 2. Put the input data in place

The repo root (one level above `pipeline/`) must contain:

```
documents/                  ← the PDFs (any junk files like Thumbs.db are handled)
master_ledger_2025.csv      ← the transaction ledger
submission_template.json    ← the answer template from the organizers
```

Nothing else. Scenario names, account ids, thresholds — everything is derived
from these files. Nothing is hardcoded.

---

## 3. Run it

```bash
cd pipeline
.venv/bin/python run_all.py
```

~10 minutes. You'll see five stages run in order:

| Stage | What it does | Typical time |
|-------|--------------|--------------|
| s0_extract | OCR + text extraction of all PDFs (docling, local CPU) | ~2 min |
| s1_registry | classifies every document (agreement / audit / KYC / decoy) | ~1 min |
| s2_dossiers | compiles each borrower's covenants into machine-readable form | ~3 min |
| s3_categorize | labels every ledger transaction (category + real-vs-decoy) | ~1 min |
| s4_agent | 36 AI agents (one per answer cell) compute the final answers | ~3–5 min |

At the end it prints:

- `submission written: ../submission.json` ← **your deliverable**
- a per-stage timing table
- a token/cost table (API-equivalent dollars; actual cost is $0 on subscription)

Useful flags:

```bash
.venv/bin/python run_all.py --fresh                          # also wipe the LLM cache
PIPELINE_MODEL=anthropic/claude-opus-5 .venv/bin/python run_all.py   # use Opus (default: Sonnet)
S4_WORKERS=12 .venv/bin/python run_all.py                    # faster s4 (default 6 parallel)
S4_NO_EXEC=1 .venv/bin/python run_all.py                     # s4 agents use bash instead of the execute_code tool (proven equivalent)
```

---

## 4. Check the result

If `ground_truth.json` exists in the repo root (dev set only):

```bash
.venv/bin/python s5_score.py
```

On the hidden set there is no ground truth — use the independent verifier instead:

```bash
.venv/bin/python s6_verify_agents.py    # 12 agents re-derive everything from raw files
.venv/bin/python s6_verify_diff.py      # prints disagreements = cells to double-check
```

An empty diff = high confidence. Status disagreements matter most;
evidence-only disagreements are usually noise.

---

## 5. Read how any answer was produced

Every answer cell has a full audit trail (agent thinking, every tool call,
every intermediate number):

```bash
python3 traj.py              # list available trajectories
python3 traj.py P4 6.3       # readable digest for borrower P4, covenant 6.3
python3 traj.py P4 6.3 -v    # + full inputs and tool outputs
```

---

## 6. Re-run just one answer cell

```bash
rm data/s4agent_cells/P4-63.json          # delete that cell's cached answer
.venv/bin/python s4_agent.py --cell P4:6.3   # recompute it
.venv/bin/python s4_agent.py                 # re-merge all 36 into submission.json
```

(The full fleet run reuses every cell that already has a cached answer —
only missing cells are recomputed.)

---

## 7. Troubleshooting

| Symptom | Fix |
|---------|-----|
| `LLM call failed ... credit_balance_exhausted` | An API key in `.env` ran out of credits. Remove/blank the key — the pipeline falls back to your pi subscription login. |
| `No API key found for <provider>` from pi | Model id must be provider-qualified: `anthropic/claude-sonnet-5`, not `sonnet`. |
| s4 cell stuck >5 min, near-zero CPU | Transient API backoff. Kill and re-run — cached cells are skipped, it resumes where it left off. |
| `unclassified: [...]` assert in s1 | Shouldn't happen (junk files auto-handled). If it does, the named file is a new junk type — delete it from `documents/` and re-run. |
| Want a deterministic non-AI compute stage | `.venv/bin/python s4_compute.py` — the original pandas implementation, kept as fallback. Produces the same answers. |

---

## What's where

```
pipeline/
  run_all.py            ← the one command
  s0-s4                 ← pipeline stages (s4_agent.py = the answering agents)
  s4_compute.py         ← deterministic fallback for s4
  s5_score.py           ← dev-set scorer
  s6_verify_*.py        ← independent verification (hidden-set confidence signal)
  s7_statements.py      ← optional statement-level prove/refute audit
  traj.py               ← trajectory reader
  pi_ext/execute_code.ts ← custom python-sandbox tool for the s4 agents
  data/
    trajectories/       ← full audit trail per answer cell
    dossiers/           ← compiled covenant terms per borrower
    llm_usage.jsonl     ← token/cost log
  archive/              ← artifacts from previous runs
../submission.json      ← the deliverable
```
