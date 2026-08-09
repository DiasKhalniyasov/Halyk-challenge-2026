// Blind full-cell verification: 12 independent agents re-derive all 36 covenant
// cells (status + actual + evidence) from RAW txt docs + ledger only, write
// per-scenario trajectories to data/trajectories/fable5.<sc>.md, and the script
// diffs their verdicts against submission + ground truth.
// Run via Claude Code: Workflow({scriptPath: "pipeline/verify_cells_workflow.js"}).
// NOTE: on a new dataset drop, refresh the DATA block below (submission/gt) —
// workflow scripts have no filesystem access in the script body.
export const meta = {
  name: 'covenant-verify-cells',
  description: 'Blind re-derivation of all 36 covenant cells by 12 independent agents from raw docs + ledger',
  phases: [
    { title: 'Verify', detail: 'one blind agent per borrower scenario' },
  ],
}

const ROOT = '/Users/diaskhalniyasov/Desktop/work/halyk-challenge'
const TXT = ROOT + '/pipeline/data/txt'
const TRAJ = ROOT + '/pipeline/data/trajectories'

const DATA = {
  scenarios: [{"sc":"B1","acc":"ACC-7201"},{"sc":"B4","acc":"ACC-7204"},{"sc":"P1","acc":"ACC-7801"},{"sc":"P2","acc":"ACC-7802"},{"sc":"P3","acc":"ACC-7803"},{"sc":"P4","acc":"ACC-7804"},{"sc":"P5","acc":"ACC-7805"},{"sc":"P6","acc":"ACC-7806"},{"sc":"P7","acc":"ACC-7807"},{"sc":"P8","acc":"ACC-7808"},{"sc":"P9","acc":"ACC-7809"},{"sc":"P10","acc":"ACC-7810"}],
  submission: {"P1":{"6.1":{"status":"BREACH","actual":0.46,"evidence_txn_id":"TXN-P1-0045"},"6.2":{"status":"BREACH","actual":6842117.53,"evidence_txn_id":null},"6.3":{"status":"COMPLIANT","actual":283664.18,"evidence_txn_id":null}},"P2":{"6.1":{"status":"BREACH","actual":1.18,"evidence_txn_id":"TXN-P2-0040"},"6.2":{"status":"BREACH","actual":3204881.55,"evidence_txn_id":null},"6.3":{"status":"BREACH","actual":0.04,"evidence_txn_id":"TXN-P2-0012"}},"P3":{"6.1":{"status":"BREACH","actual":1.71,"evidence_txn_id":null},"6.2":{"status":"COMPLIANT","actual":8104772.36,"evidence_txn_id":null},"6.3":{"status":"COMPLIANT","actual":264117.82,"evidence_txn_id":null}},"P4":{"6.1":{"status":"COMPLIANT","actual":0.33,"evidence_txn_id":null},"6.2":{"status":"COMPLIANT","actual":1652704.31,"evidence_txn_id":null},"6.3":{"status":"BREACH","actual":0.04,"evidence_txn_id":"TXN-P4-0048"}},"P5":{"6.1":{"status":"BREACH","actual":9.45,"evidence_txn_id":null},"6.2":{"status":"COMPLIANT","actual":8214663.28,"evidence_txn_id":null},"6.3":{"status":"BREACH","actual":273418.66,"evidence_txn_id":"TXN-P5-0004"}},"P6":{"6.1":{"status":"BREACH","actual":0.1,"evidence_txn_id":"TXN-P6-0040"},"6.2":{"status":"COMPLIANT","actual":3.64,"evidence_txn_id":null},"6.3":{"status":"COMPLIANT","actual":1482663.28,"evidence_txn_id":null}},"P7":{"6.1":{"status":"BREACH","actual":0.36,"evidence_txn_id":"TXN-P7-0033"},"6.2":{"status":"COMPLIANT","actual":9146882.53,"evidence_txn_id":null},"6.3":{"status":"BREACH","actual":291663.82,"evidence_txn_id":"TXN-P7-0035"}},"P8":{"6.1":{"status":"BREACH","actual":4221314.95,"evidence_txn_id":"TXN-P8-0031"},"6.2":{"status":"COMPLIANT","actual":1918204.36,"evidence_txn_id":null},"6.3":{"status":"BREACH","actual":0.04,"evidence_txn_id":"TXN-P8-0016"}},"P9":{"6.1":{"status":"BREACH","actual":0.22,"evidence_txn_id":"TXN-P9-0025"},"6.2":{"status":"COMPLIANT","actual":8442118.53,"evidence_txn_id":null},"6.3":{"status":"BREACH","actual":268447.19,"evidence_txn_id":"TXN-P9-0040"}},"P10":{"6.1":{"status":"COMPLIANT","actual":0.24,"evidence_txn_id":"TXN-P10-0017"},"6.2":{"status":"COMPLIANT","actual":6000763.63,"evidence_txn_id":null},"6.3":{"status":"COMPLIANT","actual":0.04,"evidence_txn_id":null}},"B1":{"6.1":{"status":"BREACH","actual":1.68,"evidence_txn_id":"TXN-B1-0020"},"6.2":{"status":"COMPLIANT","actual":1284663.42,"evidence_txn_id":"TXN-B1-0023"},"6.3":{"status":"COMPLIANT","actual":307018.08,"evidence_txn_id":null}},"B4":{"6.1":{"status":"BREACH","actual":3084375.68,"evidence_txn_id":"TXN-B4-0026"},"6.2":{"status":"COMPLIANT","actual":1527726.21,"evidence_txn_id":null},"6.3":{"status":"COMPLIANT","actual":303949.09,"evidence_txn_id":null}}},
  gt: {"B1":{"6.1":{"actual":1.68,"evidence_txn_id":"TXN-B1-0020","status":"BREACH"},"6.2":{"actual":1284663.42,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":307018.08,"evidence_txn_id":null,"status":"COMPLIANT"}},"B4":{"6.1":{"actual":3084375.68,"evidence_txn_id":null,"status":"BREACH"},"6.2":{"actual":1527726.21,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":303949.09,"evidence_txn_id":null,"status":"COMPLIANT"}},"P1":{"6.1":{"actual":0.46,"evidence_txn_id":null,"status":"BREACH"},"6.2":{"actual":6842117.53,"evidence_txn_id":null,"status":"BREACH"},"6.3":{"actual":283664.18,"evidence_txn_id":null,"status":"COMPLIANT"}},"P10":{"6.1":{"actual":0.24,"evidence_txn_id":null,"status":"COMPLIANT"},"6.2":{"actual":6000763.63,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":0.04,"evidence_txn_id":null,"status":"COMPLIANT"}},"P2":{"6.1":{"actual":1.18,"evidence_txn_id":"TXN-P2-0040","status":"BREACH"},"6.2":{"actual":3204881.55,"evidence_txn_id":null,"status":"BREACH"},"6.3":{"actual":0.04,"evidence_txn_id":"TXN-P2-0012","status":"BREACH"}},"P3":{"6.1":{"actual":1.71,"evidence_txn_id":null,"status":"BREACH"},"6.2":{"actual":8104772.36,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":264117.82,"evidence_txn_id":null,"status":"COMPLIANT"}},"P4":{"6.1":{"actual":0.33,"evidence_txn_id":null,"status":"COMPLIANT"},"6.2":{"actual":1652704.31,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":0.04,"evidence_txn_id":null,"status":"COMPLIANT"}},"P5":{"6.1":{"actual":9.45,"evidence_txn_id":null,"status":"BREACH"},"6.2":{"actual":8214663.28,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":273418.66,"evidence_txn_id":"TXN-P5-0004","status":"BREACH"}},"P6":{"6.1":{"actual":0.1,"evidence_txn_id":"TXN-P6-0040","status":"BREACH"},"6.2":{"actual":3.64,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":1482663.28,"evidence_txn_id":null,"status":"COMPLIANT"}},"P7":{"6.1":{"actual":0.36,"evidence_txn_id":null,"status":"BREACH"},"6.2":{"actual":9146882.53,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":291663.82,"evidence_txn_id":"TXN-P7-0035","status":"BREACH"}},"P8":{"6.1":{"actual":4221314.95,"evidence_txn_id":null,"status":"BREACH"},"6.2":{"actual":1918204.36,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":0.04,"evidence_txn_id":"TXN-P8-0016","status":"BREACH"}},"P9":{"6.1":{"actual":0.22,"evidence_txn_id":"TXN-P9-0025","status":"BREACH"},"6.2":{"actual":8442118.53,"evidence_txn_id":null,"status":"COMPLIANT"},"6.3":{"actual":268447.19,"evidence_txn_id":"TXN-P9-0040","status":"BREACH"}}},
}

const SCHEMA = {
  type: 'object',
  required: ['scenario', 'cells'],
  properties: {
    scenario: { type: 'string' },
    cells: {
      type: 'array', minItems: 3, maxItems: 3,
      items: {
        type: 'object',
        required: ['clause', 'status', 'actual_raw', 'actual_rounded', 'evidence_txn_id', 'term_resolutions', 'summary'],
        properties: {
          clause: { type: 'string', enum: ['6.1', '6.2', '6.3'] },
          status: { type: 'string', enum: ['COMPLIANT', 'BREACH'] },
          actual_raw: { type: 'number' },
          actual_rounded: { type: 'number' },
          evidence_txn_id: { type: ['string', 'null'] },
          term_resolutions: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                term: { type: 'string' },
                resolution: { type: 'string' },
                source: { type: 'string', description: 'doc stem or "ledger"' },
              },
              required: ['term', 'resolution', 'source'],
            },
            description: 'every defined-term modifier in the clause resolved to a data source before arithmetic',
          },
          external_value_used: { type: ['number', 'null'], description: 'non-ledger number the clause needed, or null' },
          summary: { type: 'string', description: 'one-paragraph derivation summary with the key numbers' },
        },
      },
    },
  },
}

function mkPrompt(s) {
  return `You are an independent financial auditor re-deriving loan-covenant compliance from PRIMARY SOURCES ONLY. Borrower scenario: ${s.sc}, bank account ${s.acc}, covenant year 2025 (period 2025-01-01..2025-12-31 unless the active agreement says otherwise).

INDEPENDENCE RULES — your only value is blind derivation:
- ALLOWED sources: extracted document texts in ${TXT}/*.txt and the transaction ledger ${ROOT}/master_ledger_2025.csv. Nothing else.
- FORBIDDEN: ${ROOT}/pipeline/data/dossiers, /categories, /statements, /cache, verify*.json, trace.json, submission.json, ground_truth.json, OPINION.md, other agents' trajectory files, and the web. Do not open them.

STEP 1 — find this borrower's documents: run
  grep -l "${s.acc}" ${TXT}/*.txt
(document ids are already normalized to Latin "ACC-"). Read EVERY matched file COMPLETELY (they are small). Typical set: credit agreement(s) incl. possibly superseded editions, a KYC dossier, audit notes (possibly draft + final). Classify each: active vs stale agreement (look for supersession banners such as «НЕ ПРИМЕНЯЕТСЯ», later edition dates), final vs draft audit. Only the ACTIVE agreement's Article 6 and only FINAL audit documents bind.

STEP 2 — ledger: extract all rows whose account_id starts with "${s.acc}" from the CSV (columns: txn_id,date,account_id,counterparty,description,amount,currency).

KNOWN ADVERSARIAL FEATURES of this dataset (generic; decide each case from the documents yourself):
- Most ledger lines per account are planted decoys: narratives/counterparties incoherent with the borrower's actual business (generic foreign-sounding vendors, absurdly large "marketing"/"rent"/"payroll" amounts, descriptions whose month doesn't match the date). Covenant metrics bind to NARROW, clause-named categories; include a transaction only when its description genuinely matches the clause's category for THIS business.
- Related-party status comes ONLY from the KYC dossier's ownership table and its stated percentage threshold — never from payment narratives. Near-miss percentages are planted deliberately; compare strictly per the KYC prose.
- Exact-name collisions exist across borrowers; match documents and ledger rows by account id, never by company name alone.
- Sub-account rows (e.g. ${s.acc}-01, -0N) may be excluded by clause terms as affiliate-account transactions — check the clause language.
- Final audit notes can establish off-ledger transactions or set amounts for empty-amount ledger rows; drafts establish nothing.
- EUR rows convert to USD at the National Bank (NBK) rate per the documents' FX note; document the rate and its source; if no rate is given in the docs, state your assumption explicitly.
- Cut-off: transactions dated outside the covenant period are excluded.
- Coefficient thresholds ("0.28x") mean the actual is a ratio; dollar thresholds mean the actual is a dollar sum.

HARD RULES — each exists because a previous verifier missed exactly this; none is optional:
R1 TABLE–PROSE CROSS-EXAM: after extracting ANY table (KYC ownership, audit adjustment lists, …), re-read the surrounding paragraphs and answer explicitly in your trajectory: does any sentence modify how the table's values are used (effective/indirect share, computation basis, materiality floor, exclusions)? Quote it verbatim or write "no modifying prose".
R2 PROVENANCE: every number in your computation cites its source (doc stem + verbatim quote, or ledger txn_id). Every defined-term modifier in a clause (Группы, консолидированной отчётности, аудированной отчётности, Ограниченные платежи, …) must be resolved to a concrete data source in term_resolutions BEFORE any arithmetic. If a clause says "Group capex per consolidated statements of the ultimate parent", borrower ledger capex is NOT a substitute — grep the whole corpus for the consolidated figure and record it as external_value_used. An unresolved modifier is a blocking problem, never something to gloss over.
R3 COMPUTED EVIDENCE: evidence_txn_id is never chosen by judgment. Compute the metric, then recompute with each candidate txn removed/reverted; only a verdict flip qualifies. Show both numbers in the trajectory ("with: 0.42 breach; without TXN-X: 0.21 compliant"). Null if no single txn flips.
R4 PER-COUNTERPARTY VERDICTS: every row of the KYC ownership table gets an explicit inequality against the threshold using the EFFECTIVE percentage per R1's prose rule, arithmetic shown when a computation rule applies (e.g. "0.273 × 48.0% = 13.104% < 30.0% → not related").

STEP 3 — for each clause 6.1, 6.2, 6.3 of the ACTIVE agreement:
- Quote the clause verbatim; parse metric definition, direction (>= / <=), threshold, period, any applicability condition; resolve every defined-term modifier (R2).
- Select qualifying ledger rows; apply final-audit adjustments (add-backs, reclassifications, off-ledger inclusions, set-amounts) exactly as the final audit text licenses — no more, no less.
- Compute actual_raw (full precision) and actual_rounded (2 decimal places). Status: COMPLIANT iff the clause's comparison holds on the raw value.
- evidence_txn_id per R3.

STEP 4 — write your COMPLETE trajectory with the Write tool to:
  ${TRAJ}/fable5.${s.sc}.md
Structure: ## Documents (each file id, type, active/stale/draft verdict + the verbatim line proving it) · ## Covenant terms (verbatim quotes + parsed terms + term resolutions) · ## Related parties (KYC threshold quote, table, R1 prose check, R4 per-counterparty verdicts) · ## Ledger selection (every included row with amount; excluded near-miss rows with one-line reason; decoy bulk summarized) · ## Adjustments (quote + effect) · ## Computation (explicit arithmetic incl. R3 counterfactuals) · ## Verdicts (table).

Then return the structured output. The structured output is machine-read — exact numbers, no prose padding.`
}

phase('Verify')
const results = await parallel(DATA.scenarios.map(s => () =>
  agent(mkPrompt(s), { label: `verify:${s.sc}`, phase: 'Verify', schema: SCHEMA })
))

const near = (a, b) => Math.abs(a - b) <= Math.max(0.005, Math.abs(b) * 0.002)
const rows = []
const missing = []
for (let i = 0; i < DATA.scenarios.length; i++) {
  const sc = DATA.scenarios[i].sc
  const r = results[i]
  if (!r) { missing.push(sc); continue }
  for (const c of r.cells) {
    const sub = DATA.submission[sc][c.clause]
    const gt = DATA.gt[sc][c.clause]
    rows.push({
      cell: sc + ' ' + c.clause,
      agent_status: c.status,
      agent_actual: c.actual_rounded,
      agent_actual_raw: c.actual_raw,
      agent_evidence: c.evidence_txn_id,
      sub_status_match: c.status === sub.status,
      sub_actual_match: near(c.actual_rounded, sub.actual),
      gt_status_match: c.status === gt.status,
      gt_actual_match: near(c.actual_rounded, gt.actual),
      sub: sub, gt: gt,
      summary: c.summary,
    })
  }
}
const disagreeSub = rows.filter(r => !r.sub_status_match || !r.sub_actual_match)
const disagreeGt = rows.filter(r => !r.gt_status_match || !r.gt_actual_match)
log(`cells checked: ${rows.length}/36; disagree-with-submission: ${disagreeSub.length}; disagree-with-GT: ${disagreeGt.length}; missing scenarios: ${missing.join(',') || 'none'}`)
return {
  checked: rows.length,
  missing,
  agree_sub: rows.length - disagreeSub.length,
  agree_gt: rows.length - disagreeGt.length,
  disagreements_vs_submission: disagreeSub,
  disagreements_vs_gt: disagreeGt.map(r => ({ cell: r.cell, agent: [r.agent_status, r.agent_actual], gt: r.gt, summary: r.summary })),
}
