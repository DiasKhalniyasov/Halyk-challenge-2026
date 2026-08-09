# Covenant pipeline

Deterministic pipeline. LLM (via `claude -p`, cached in `cache/`) only reads
documents; all arithmetic is Python. See `../OPINION.md` for design rationale.

```
python3 -m venv .venv && .venv/bin/pip install docling
.venv/bin/python s0_extract.py     # documents/* -> data/txt/  (docling: layout+tables+OCR;
                                   #   Gemini describes embedded images when GEMINI_API_KEY set)
.venv/bin/python s1_registry.py    # classify all docs -> data/registry.json
.venv/bin/python s2_dossiers.py    # 12 borrower dossiers -> data/dossiers/
.venv/bin/python s3_categorize.py  # txn categories + decoy flags -> data/categories/
.venv/bin/python s4_compute.py     # deterministic math -> ../submission.json
.venv/bin/python s5_score.py       # score vs ../ground_truth.json (dev set only)
```

Every LLM call is cached by prompt hash — reruns are free; delete `cache/` to force
re-extraction. Evidence txn = the single txn whose special treatment (reclass /
exclude / include / related-party marking), when reverted, flips the verdict.

## s6 — independent verification (pi agents)

`s6_verify_agents.py` spawns 12 headless [pi](https://github.com/earendil-works/pi)
agents (one per scenario). Each re-derives the full covenant audit trail from RAW
files only (ledger + data/txt) using its own read/bash/grep tool calls — banned from
reading dossiers/submission/ground truth. Results → `data/verify.json`;
`s6_verify_diff.py` diffs them against the pipeline (agreement selection, thresholds,
ops, related-party sets, adjustment amounts, evidence txns). Disagreement = cell to
re-examine. **On the hidden set (no ground_truth.json) this diff replaces the scoring
loop as the confidence signal.**

Setup once: `npm i -g @earendil-works/pi-coding-agent`, run `pi` interactively,
`/login` (Claude Pro/Max OAuth or any API-key provider). Then:

```
.venv/bin/python s6_verify_agents.py   # PI_MODEL override; auto: OPENAI_API_KEY ->
                                       # openai/gpt-5.6-terra, GEMINI_API_KEY ->
                                       # google/gemini-3.6-flash, else sonnet
.venv/bin/python s6_verify_diff.py
```

(`verify_workflow.js` is the same verifier as a Claude Code Workflow script —
alternative runner, same prompts.)
