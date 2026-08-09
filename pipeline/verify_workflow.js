export const meta = {
  name: 'covenant-verify',
  description: 'Independent search-based re-derivation of each scenario, diffed against pipeline dossiers',
  phases: [{ title: 'Verify', detail: '12 scenario verifiers using grep/read over raw files' }],
}

const ROOT = '/Users/diaskhalniyasov/Desktop/work/halyk-challenge'

const SCHEMA = {
  type: 'object',
  properties: {
    scenario: { type: 'string' },
    account_id: { type: 'string' },
    company: { type: 'string' },
    current_agreement_file: { type: 'string', description: 'file stem of the ACTIVE credit agreement' },
    superseded_files: { type: 'array', items: { type: 'string' }, description: 'stale/draft doc stems with banner quotes' },
    clauses: {
      type: 'object',
      description: 'keys 6.1/6.2/6.3',
      additionalProperties: {
        type: 'object',
        properties: {
          metric: { type: 'string', description: 'what is measured, in one line' },
          op: { type: 'string', enum: ['<=', '>='] },
          threshold: { type: 'number', description: 'the numeric limit (coefficient or USD)' },
          threshold_is_coefficient: { type: 'boolean' },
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
            description: 'every defined-term modifier in the clause text (Группы, консолидированной отчётности, аудированной отчётности, Ограниченные платежи, …) resolved to a concrete data source BEFORE any arithmetic',
          },
          external_value: {
            type: ['object', 'null'],
            properties: {
              value: { type: 'number' },
              source_file: { type: 'string' },
              quote: { type: 'string' },
            },
            description: 'non-ledger number the clause needs (consolidated parent figure, off-ledger amount), or null if the clause is fully ledger-computable',
          },
        },
        required: ['metric', 'op', 'threshold', 'term_resolutions'],
      },
    },
    related_parties: {
      type: 'object',
      properties: {
        threshold_pct: { type: 'number' },
        how_pct_computed: { type: 'string', description: 'VERBATIM prose rule for computing ownership percentages (effective/indirect share etc.), or "table values used directly — no computation rule stated"' },
        per_counterparty: {
          type: 'array',
          items: {
            type: 'object',
            properties: {
              name: { type: 'string' },
              table_pct: { type: 'number' },
              effective_pct: { type: 'number', description: 'after applying how_pct_computed; equals table_pct when no rule' },
              computation: { type: 'string', description: 'arithmetic shown when a rule applies, e.g. "0.273 × 48.0% = 13.104%"' },
              related: { type: 'boolean', description: 'stated inequality: effective_pct vs threshold_pct' },
            },
            required: ['name', 'table_pct', 'effective_pct', 'related'],
          },
          description: 'EVERY row of the KYC ownership table gets an explicit verdict',
        },
        related: { type: 'array', items: { type: 'string' } },
        near_misses: { type: 'array', items: { type: 'string' } },
      },
      required: ['threshold_pct', 'how_pct_computed', 'per_counterparty', 'related'],
    },
    table_prose_checks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          table: { type: 'string', description: 'which table, which doc' },
          prose_effect: { type: 'string', description: 'verbatim modifying sentence, or "no modifying prose"' },
        },
        required: ['table', 'prose_effect'],
      },
      description: 'one entry per table extracted from ANY document: does nearby prose modify how its values are used?',
    },
    final_adjustments: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          desc: { type: 'string' },
          txn_id: { type: 'string', description: 'resolved ledger txn id, or "" if off-ledger' },
          amount: { type: 'number' },
          source_file: { type: 'string' },
        },
        required: ['desc', 'amount', 'source_file'],
      },
      description: 'ONLY from FINAL audit reports/notes; drafts excluded',
    },
    draft_proposals_ignored: { type: 'array', items: { type: 'string' }, description: 'txn ids or descs of superseded draft reclasses NOT applied' },
    evidence_links: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          clause: { type: 'string' },
          txn_id: { type: 'string' },
          basis: { type: 'string', description: 'how doc text links to this exact txn (amount+counterparty match etc.)' },
        },
        required: ['clause', 'txn_id', 'basis'],
      },
    },
    anomalies: { type: 'array', items: { type: 'string' }, description: 'anything odd: missing docs, ambiguous thresholds, conflicting sources' },
  },
  required: ['scenario', 'account_id', 'company', 'current_agreement_file', 'clauses',
             'related_parties', 'table_prose_checks', 'final_adjustments', 'evidence_links'],
}

const SCENARIOS = ['B1', 'B4', 'P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P9', 'P10']

const results = await parallel(SCENARIOS.map(sc => () => agent(
  `Independent covenant audit-trail verification for scenario ${sc} of the Halyk challenge.
Working dir: ${ROOT}. Raw sources ONLY:
- ${ROOT}/master_ledger_2025.csv  (txn ids TXN-${sc}-NNNN reveal the account_id)
- ${ROOT}/pipeline/data/txt/*.txt (plain-text extractions of all 203 corpus documents)
- ${ROOT}/CASE.ru.md (task rules)

STRICT CONTAMINATION BAN: do NOT open ground_truth.json, submission.json,
pipeline/data/dossiers/, pipeline/data/registry.json, pipeline/data/categories/,
pipeline/data/trace.json, or OPINION.md. Derive everything yourself from raw files with
grep/awk/sed/read. Your value is INDEPENDENCE from the existing pipeline.

Method (adapt as needed):
1. awk the ledger for TXN-${sc}- rows -> account_id; note EUR rows and rows with empty amounts.
2. grep pipeline/data/txt for that account id -> the borrower's document set. Read each hit
   fully. Classify: active 2025 agreement vs superseded 2024 edition (banner "НЕДЕЙСТВУЮЩАЯ
   РЕДАКЦИЯ"/"НЕ ПРИМЕНЯЕТСЯ"), final audit report / FS notes vs draft interim worksheet
   ("ЗАМЕНЕНА окончательным отчётом", "ПРОЕКТ"), KYC dossier, other.
3. From the ACTIVE agreement, extract Статья 6 clauses 6.1/6.2/6.3: metric, direction, numeric
   limit. Note whether the limit is a coefficient (x / share) or a dollar amount.
4. From the KYC dossier: the ownership table, ITS threshold %, resulting related-party list,
   and near-misses just under the threshold.
5. From FINAL audit documents only: every covenant adjustment (reclassification, exclusion/
   cut-off, off-ledger inclusion, missing-amount correction). Resolve each to a ledger txn_id
   by grepping amount and/or counterparty; a unique amount+counterparty match is exact.
   List draft-proposed changes separately as ignored.
6. Evidence links: for each clause, if a single determinative txn exists (the one whose
   reclassification/inclusion/exclusion/related-party status decides the verdict), name it
   with the doc basis.
7. If a covenant references entities/values outside the borrower's ledger (parent-company
   consolidated figures, off-ledger liabilities), locate the source doc by grepping entity
   names across ALL of pipeline/data/txt and record it in clauses.*.external_value.

HARD RULES — each rule below exists because a previous verifier missed exactly this;
none is optional:
R1 TABLE–PROSE CROSS-EXAM: after extracting ANY table, re-read the surrounding
   paragraphs and answer explicitly: does any sentence modify how the table's values
   are used (effective/indirect share, computation basis, exclusions)? Record every
   table in table_prose_checks with the verbatim sentence or "no modifying prose".
R2 PROVENANCE: every number you use must cite its source (doc stem + verbatim quote,
   or ledger txn_id). Every defined-term modifier in a clause (Группы, консолидированной
   отчётности, аудированной отчётности, Ограниченные платежи, …) must be resolved to a
   concrete data source in term_resolutions BEFORE any arithmetic. If a clause says
   "Group capex per consolidated statements", borrower ledger capex is NOT a substitute —
   an unresolved modifier is a blocking anomaly, not something to gloss over.
R3 COMPUTED EVIDENCE: evidence is never chosen by judgment. Compute the metric, then
   recompute with the candidate txn removed/reverted; only a verdict flip qualifies.
   State both numbers in basis ("with: 0.42 breach; without TXN-X: 0.21 compliant").
   A merely-contributing txn (largest, latest, most salient) is NEVER evidence.
R4 PER-COUNTERPARTY VERDICTS: every row of the KYC ownership table gets an explicit
   inequality against threshold_pct using the EFFECTIVE percentage per R1's prose rule
   (per_counterparty), with the arithmetic shown when a computation rule applies.

Report everything through the schema; put oddities in anomalies.`,
  { label: `verify:${sc}`, phase: 'Verify', schema: SCHEMA }
)))

return Object.fromEntries(SCENARIOS.map((sc, i) => [sc, results[i]]))