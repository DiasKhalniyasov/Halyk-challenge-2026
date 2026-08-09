# Halyk AI Challenge — Expert Opinion & Architecture Decision

*Written 2026-08-06, after reading the case, mapping all 200 corpus PDFs, and researching the
bitgn/abdullin benchmark ecosystem, erc3-agents, bitgn-ecom1-exoskeleton, and RAG-Challenge-2.*

---

## 1. Verdict on the benchmark question

**Is the Halyk challenge the same as bitgn's benchmarks? Mostly no — with one important yes.**

| Source | Task type | Same as Halyk? |
|---|---|---|
| bitgn ecom1 / PAC1 (current bitgn.com benchmarks) | **Interactive** agent-vs-environment: agent calls a live API, multi-turn, hidden stateful tasks | **No** — Halyk is pure batch |
| ERC — Enterprise RAG Challenge (abdullin.com/erc, TimeToAct) | **Batch**: 100 questions over 100 annual-report PDFs, structured answers + evidence refs, partial-credit scoring | **Yes — same genus.** Halyk's design (decoy docs, evidence IDs, decaying numeric credit) reads like an ERC descendant |
| maddness/erc3-agents | Harness for ERC3's *interactive* enterprise-API round: private SDK, 32 tools, session lifecycle, evolution loop | **No** — the harness is dead weight here |
| muxx/bitgn-ecom1-exoskeleton | Exoskeleton for the interactive ecom1 sim: dispatcher loop, security gates, domain tools | **No as code; yes as philosophy** |
| IlyaRice/RAG-Challenge-2 (habr 893356) | Batch QA over ~15,000 pages: Docling parsing, FAISS, LLM rerank, CoT-Pydantic structured output | **Closest in shape, wrong in scale** |

So the intuition was half right: these people solved *adjacent* problems, and their **patterns**
transfer — but none of the four repos should be forked. The Halyk task is smaller, fully offline,
and has a deterministic-computation core that none of them have.

### What we take from each

- **Exoskeleton (ecom1, 97.4 PROD):** the motto — *"model routes, code enforces."* Business
  rules live in deterministic Python; the LLM only makes small typed decisions. Every recurring
  LLM mistake becomes a code check, never another prompt paragraph. Evidence must be
  runtime-verified, not model-claimed (their `cite()` throws unless the file was actually read —
  our analog: never emit an `evidence_txn_id` the code hasn't verified flips the verdict).
- **erc3-agents:** SGR/Pydantic structured outputs; content-hash-cached one-LLM-pass-per-PDF
  distillation; cheap preflight classifier to kill decoys before expensive extraction.
- **RAG-Challenge-2:** document **routing/triage before anything else** (his single most valuable
  move — cut the space 100×), CoT-Pydantic numeric discipline (currency multipliers, N/A escape,
  worked examples), validate-and-reprompt loop. **Skip**: embeddings, FAISS, chunking, BM25,
  reranking — he needed retrieval for 15k pages; we have ~200 small PDFs that each fit in
  context whole. His own full-context config validates this shortcut. **Vector RAG here would be
  over-engineering.**

---

## 2. The decisive local fact

**`ground_truth.json` is in the repo and covers all 12 scenarios × 3 covenants.**

This changes strategy more than any architecture choice: we can build a local scorer
(implementing the exact 0.50/0.30/0.20 decay formula from the case) and iterate the pipeline
until it converges toward 36/36. Every design debate becomes an empirical question.

⚠️ **Do not hardcode answers or borrower-specific facts.** If the organizers evaluate on a
regenerated hidden set, only *generic rules* survive (banner detection, draft-vs-final logic,
per-dossier thresholds parsed from text). Ground truth = validation oracle only.

---

## 3. What the corpus actually contains (mapped, all 200 docs)

12 real borrowers: `B1`→ACC-7201 Ekibastuz Energy JSC, `B4`→ACC-7204 Shymkent Refinery JSC,
`P1..P10`→ACC-7801..7810 (Aktau Port Services, Almaty Cold Chain, Shymkent Refinery **Services**,
Aktobe Grain Terminal, Ekibastuz **Power Services**, Taraz Cement Works, Atyrau Pipeline
Services, Kyzylorda Drilling Services, Zhezkazgan Mining Services, Karaganda Logistics Terminal).
Doc mix: 24 credit agreements (12 current 2025 + 12 stale 2024), 17 audit notes, 11 KYC dossiers,
~40 templated policies + ~70 pure decoys + memos/minutes.

Covenant style per borrower: **6.1** ratio or aggregate cap (capital intensity, EBITDA margin,
insurance/(rent+utilities), payroll+severance…), **6.2** category floor/ceiling (min revenue /
max capex) *always tied to auditor classification*, **6.3** always related-party payments
(absolute cap or ×-revenue), *related parties defined by the KYC dossier, not payment
descriptions*.

### The trap catalog (all confirmed in-corpus, each must be a generic rule)

1. **Stale agreements**: 2024 copies stamped «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ … НЕ ПРИМЕНЯЕТСЯ» with
   *materially different* thresholds (e.g. Aktau 6.1: 1.17x stale vs 0.42x current). Rule: use
   the unstamped 2025-01-01..2025-12-31 agreement.
2. **Draft vs final audit docs**: interim classification worksheets propose reclassifications
   (e.g. TXN-P9-0025 CapEx→Payroll $418,204.37; TXN-P6-0044 Utilities→Taxes) but state they are
   *fully superseded — original classification stands unless the FINAL report carries it
   forward*. Applying a draft reclass is the intended wrong answer. Rule: only «окончательный
   отчёт» / FS-notes adjustments apply.
3. **Final-report adjustments** (the real signal, and the source of most `evidence_txn_id`s):
   confirmed reclasses (ACC-7802: $1,104,663.28 Consulting→OpEx; ACC-7810: $142,118.64
   OpEx→Insurance *identified by counterparty+amount, no txn id*), period cut-offs (TXN-B4-0026
   excluded — revenue cut-off; TXN-P1-0045 is Q1-2026 service — exclude from 2025 revenue),
   off-ledger inclusions (ACC-7808 severance liability $918,447.52; TXN-P7-0033 tax $486,204.19
   omitted from export; TXN-P8-0031 missing amount = $884,204.16).
4. **KYC related-party near-misses**: threshold varies per dossier (20%, 25%, 30%, 32%, 34%,
   36%, 38%) and each dossier plants a counterparty *just under* it. Parse the threshold and the
   ownership table per dossier; never assume a global rule.
5. **Name collisions among REAL borrowers**: Shymkent Refinery JSC (B4) vs Shymkent Refinery
   Services JSC (P3); Ekibastuz Energy JSC (B1) vs Ekibastuz Power Services JSC (P5). Plus
   JSC/LLP/TOO/AG sibling decoys of nearly every borrower. Rule: match by `account_id` only,
   never by name substring.
6. **Sub-accounts** `ACC-780x-0y` = affiliate contours; don't merge into the borrower, but they
   are candidate related-party channels.
7. **FX**: 15 EUR transactions in real scenarios; audit notes prescribe NBK rate on
   settlement date; one auditor disclosed a worked example (1.16 USD/EUR). Extract per-borrower
   FX guidance from its audit note.
8. **Group covenants**: ACC-7805's 6.1 uses *parent-consolidated* capex from Sarybel Energy
   Holding FS — some inputs come from financial statements, not the ledger.
9. **Decoy fingerprint**: identical figures recycled verbatim across companies ($2,963.45,
   $48,725.90, …) = template noise, never evidence.
10. **OCR gaps**: `f3fa6d20c8a1.pdf` extracts empty (unknown content — could be someone's
    missing final report) and Aktobe's audit note `2ed0b2ee4b57` lost its EBITDA-adjustment
    table (pages 3–4). Both must be OCR'd/vision-read before we trust the corpus is complete.

---

## 4. The architecture I'm building (decision)

No agent loop. No RAG. No framework. A **6-stage deterministic pipeline** where LLM calls are
cached, schema-forced extraction steps and *all arithmetic is Python* (the 5%-error decay on
`actual` makes LLM arithmetic disqualifying):

```
Stage 0  OCR the 2 broken PDFs (render pages → vision model), re-extract.
Stage 1  Registry: one cached LLM pass per PDF → {doc_type, company, account_id, period,
         is_stale (banner/date rules in code), refs}. Kills ~140 decoys cheaply.
Stage 2  Borrower dossiers (12): current agreement → covenant JSON per clause
         {metric_formula, categories_needed, threshold, operator, period, carve-outs, fx_rule};
         KYC → {rp_threshold, ownership_table → related_party_list};
         FINAL audit notes only → {reclasses[], exclusions[], inclusions[], fx_examples[]}.
         Draft worksheets parsed but quarantined (never applied; kept to explain evidence).
Stage 3  Ledger categorization: per borrower ~55 txns, one LLM call, categories defined by THAT
         borrower's covenant text (capex/opex/rent/payroll/taxes/revenue/insurance/utilities/
         consulting/related-party/…). Structured output, txn ids echoed back, validated.
Stage 4  Deterministic compute (pandas): apply final-only adjustments → FX-normalize → aggregate
         per formula → compare threshold → status + actual (2dp).
         evidence_txn_id = the single adjusted/reclassified/included txn whose removal flips the
         verdict — computed and VERIFIED by re-running the check without it; null for pure
         ratio/aggregate cells (per case rules, the 0.20 there rides on actual accuracy).
Stage 5  Local scorer (exact case formula) vs ground_truth.json → per-cell diff report →
         fix generic rules → repeat until converged. Then submission.json writer + validator.
```

Stack: Python + pymupdf + Anthropic API (structured outputs via tool-forced JSON, model
`claude-sonnet-5` for bulk extraction, escalate hard adjudications to a stronger model),
JSON caches keyed by file hash. ~500–800 lines total. One run costs cents, iterates in minutes.

### Why not the alternatives

- **Agentic loop (erc3-style)**: nothing to interact with; batch data is fully local. An agent
  adds nondeterminism exactly where the scoring punishes it.
- **Vector RAG (RAG-Challenge-2-style)**: 200 docs ≈ small; triage-then-read-whole beats
  retrieve-top-k, with zero retrieval-miss risk. Retrieval was Ilya's necessity, not his edge.
- **One giant LLM prompt over everything**: covenant math with cut-offs, FX, off-ledger items
  and near-miss thresholds will not survive a single pass at 2-decimal precision; and we'd have
  no per-stage cache to iterate against ground truth.

The scoring structure is the whole argument: 0.50 rides on a binary the math decides, 0.30 on
2-decimal numeric accuracy, 0.20 on an exact txn id. All three are maximized by pushing every
decision that *can* be deterministic into code, and spending LLM capacity only on reading dirty
Russian/English legalese — which is the one thing it's unambiguously best at.

---

## 5. Result (post-build)

Pipeline in `pipeline/` (see its README). Local score against `ground_truth.json`:
**35.0 / 36 (97.2%)**, converged over 4 iterations (66.7 → 84.2 → 94.4 → 97.2).

Generic rules discovered during iteration (all in prompts/code, no per-borrower hardcoding):
- **Intra-account decoy transactions**: each borrower's ledger slice is ~85–90% planted noise —
  Anglo template vendors with mismatched counterparty↔description pairs and site tags. Only
  ~5–15 genuine lines per borrower. Filtered by LLM coherence judgment + counterparty
  account-spread signal.
- **Narrow-term categories**: covenant terms bind to the ledger's own booking category
  (EBITDA = revenue − opex line only, not payroll/rent/utilities), never IFRS-broad aggregates.
- **Metric form**: coefficient limit ("0.04x") ⇒ actual is the ratio; dollar limit ⇒ the sum.
- **Subset-of-total**: denominators include the capped subset (transfers are capex too).
- **Add-backs** only for items actually deducted through the formula's categories.
- **Evidence** = the txn whose treatment decision (final reclass applied / draft proposal
  rejected / related-party marking), when inverted, flips the verdict; final adjustments
  outrank draft proposals.

Open cell: P4 6.3 — retainer $288,417.52 / revenue $7,004,318.47 = 0.0412 > 0.04 reads as
BREACH from the documents; ground truth says COMPLIANT (actual 0.04). No textual basis found
in agreement/KYC/audit by two independent passes; the mirror case P8 6.3 (raw 0.0434 → BREACH)
rules out a round-before-compare convention. Left as computed — document-faithful.
