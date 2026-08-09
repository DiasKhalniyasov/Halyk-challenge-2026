"""Per-borrower dossier extraction: covenant formulas, KYC related parties,
final-audit adjustments. Two-pass: extractor may request extra docs by file id
(e.g. a parent company's consolidated FS referenced by a covenant).
"""
import concurrent.futures
import csv
import json
import pathlib
import re

from llm import llm

HERE = pathlib.Path(__file__).parent
TXT = HERE / "data" / "txt"
REG = json.loads((HERE / "data" / "registry.json").read_text())
DOSSIERS = HERE / "data" / "dossiers"
DOSSIERS.mkdir(exist_ok=True)

from common import scenario_accounts
SCENARIOS = scenario_accounts()

SCHEMA = """{
 "company": "", "account_id": "",
 "covenants": {
  "6.1": {"name": "",
    "formula": "<python expr for the ACTUAL metric value, using: cat('x')=sum of abs USD amounts of borrower ledger txns categorized 'x' in the covenant period AFTER adjustments; rp()=sum of abs amounts of PAYMENTS (negative txns) to related parties; ext('key')=external value; abs/max/min allowed>",
    "compliance_op": "<= or >=  (COMPLIANT iff formula compliance_op threshold)",
    "threshold": "<python expr, usually a plain number; may reference cat()/ext()>",
    "applies_if": "<python expr or null. For springing/conditional covenants: tested only when this is true; when false, status is COMPLIANT but the formula value is still reported as actual>",
    "period": ["YYYY-MM-DD","YYYY-MM-DD"],
    "clause_quote": "<short verbatim quote of the clause>",
    "notes": "<carve-outs, conditions, which docs matter>"},
  "6.2": {...}, "6.3": {...}
 },
 "category_definitions": {"<cat name>": "<what transactions count, per the agreement/audit wording>"},
 "related_parties": {"threshold_pct": 0.0, "table": [{"name": "", "pct": 0.0}], "related": ["<names meeting threshold>"]},
 "adjustments": [
  {"kind": "reclass", "txn_id": "TXN-..-....", "from_cat": "", "to_cat": "", "source": "<file>", "basis": "final"},
  {"kind": "reclass", "match": {"counterparty": "", "amount": 0.0}, "from_cat": "", "to_cat": "", "source": "", "basis": "final"},
  {"kind": "exclude", "txn_id": "", "from_cats": ["<category it would otherwise count in>"], "reason": "", "source": ""},
  {"kind": "include", "amount": 0.0, "category": "", "counterparty": "", "reason": "", "source": ""},
  {"kind": "set_amount", "txn_id": "", "amount": 0.0, "source": ""}
 ],
 "quarantined": [{"desc": "<proposed change NOT applied>", "why_ignored": "draft superseded / stale edition", "source": "",
                  "txn_id": "<txn the proposal concerned, if any>", "proposed_from_cat": "", "proposed_to_cat": ""}],
 "fx": {"rule": "", "eur_usd_examples": [{"eur": 0.0, "usd": 0.0}]},
 "external_values": {"<key>": 0.0},
 "need_files": ["<file ids of docs you need but were not given (e.g. parent-company FS named in a covenant); empty if none>"]
}"""

PROMPT = """You are a forensic credit analyst. Extract the covenant-testing dossier for ONE
borrower from its documents. Data facts:
- Ledger txns for this borrower have ids TXN-{sc}-NNNN, account {acc}. Expenses are negative,
  inflows positive. Some txns are in EUR. The covenant period is calendar 2025 unless the
  CURRENT agreement says otherwise.
- CRITICAL RULES:
  1. Only the CURRENT (2025, unstamped) credit agreement applies. Editions stamped
     "НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ / НЕ ПРИМЕНЯЕТСЯ" are void — never take thresholds from them.
  2. Audit DRAFTS / interim worksheets ("ЗАМЕНЕНА окончательным отчётом", "ПРОЕКТ") are
     superseded: their reclassifications DO NOT apply unless the FINAL report/notes carry the
     same item forward. Record ignored draft items under "quarantined".
  3. Only FINAL audit reports / FS notes ("окончательный", "Примечания к финансовой
     отчётности" with covenant addendum) produce "adjustments" (basis "final").
  4. Related parties are defined ONLY by the KYC dossier ownership table and ITS OWN
     threshold percentage (varies per borrower!), regardless of payment descriptions.
  5. Sub-accounts like {acc}-0N are affiliates — their txns are NOT the borrower's, but
     payments FROM the borrower TO such affiliates may be related-party payments.
  6. ext('...') is ONLY for numbers LITERALLY PRINTED in a document (a parent company's
     consolidated FS figure, a disclosed off-ledger liability). NEVER invent a value and
     NEVER leave a 0.0 placeholder. If a metric the covenant references (e.g. EBITDA) has
     no printed number anywhere, DERIVE it from ledger categories — but see rule 7.
     If a needed document is missing from those given, list its file id from the INDEX
     in need_files.
  7. NARROW TERMS: covenant terms map to the ledger's OWN booking categories, at face
     value. Use the NARROWEST category the clause literally names — never expand a term
     into a broader IFRS aggregate. "EBITDA (Выручка за вычетом Операционных расходов)"
     means cat('revenue') - cat('opex') where opex = ONLY lines booked as
     operating/maintenance expenses — NOT payroll, rent, utilities, insurance, taxes or
     consulting, which are their own categories. Subtract/add a category ONLY if the
     clause names it.
  8. SUBSET-OF-TOTAL: when a clause caps a subset against a total (e.g. transfers to
     unrestricted subsidiaries as a share of Capital Expenditures), the TOTAL includes the
     subset and its siblings (all asset transfers are capital expenditure) unless the
     clause explicitly excludes them — write the denominator as the sum of all component
     categories.
  9. ADD-BACKS apply only to items actually deducted through the formula's categories; an
     item booked in a category the formula does not subtract is NOT added back — UNLESS the
     clause itself mandates the add-back ("увеличенную на разовые статьи, добавляемые
     аудиторами", "increased by one-off items added back by the auditors"). A mandated
     add-back is applied as written even when the item sits outside the subtracted
     categories, subject to any cap the clause states (e.g. "не более 5% of Revenue" ->
     min(addback, 0.05 * cat('revenue'))).
 10. SUB-PERIOD TESTS: cat() sums a WHOLE period — it has no date grouping. When a clause
     tests a metric per quarter ("за любой финансовый квартал", "in any single fiscal
     quarter"), never write the whole-period sum against a per-quarter limit: that silently
     turns a quarterly test into an annual one. Split the CATEGORY instead — name the
     categories <base>_q1 .. <base>_q4 and define each in category_definitions with its
     date range, so the classifier assigns every txn to the quarter of its date. Then:
       "Выручка за любой квартал не ниже $3,000,000" ->
         formula "min(cat('revenue_q1'), cat('revenue_q2'), cat('revenue_q3'), cat('revenue_q4'))",
         compliance_op ">=", threshold 3000000.0
       "маркетинговые расходы любого квартала не выше $300,000" -> same with max(...), "<=".
     A metric that also needs the period total writes it as the sum of the four quarter
     categories — after the split, the unsplit <base> category no longer exists.
 11. MULTI-LIMB VERDICTS: a clause may make the verdict depend on TWO tests while naming
     only one of them as the reported/disclosed metric. formula is always the NAMED metric
     (that is what "actual" must report); never drop the other limb.
     - AND ("если и только если ... одновременно ... оба условия"): the other limb goes into
       applies_if, so the named metric is only tested when the other limb is breached.
     - OR ("либо (a) ... либо (b)", "любого из следующих обстоятельств"): applies_if stays
       null and the other limb is folded into threshold as a python conditional that forces
       a breach whenever it trips, e.g. metric DSCR, ">= 1.30 unless Debt/EBITDA > 3.00":
         threshold "1.30 if (cat('debt_drawdown') / (cat('revenue') - cat('opex'))) <= 3.00 else 1e18"
- The formula must compute the covenant's ACTUAL metric (the value compared to the limit),
  as a POSITIVE number (use abs sums). Ratios plain numbers, sums in USD.
- METRIC FORM: if the clause caps/floors X at a COEFFICIENT of Y (e.g. "0.04x Revenue",
  "15% of capex", "3.00x", "не более 0.08 от"), the metric IS THE RATIO: formula = X/Y,
  threshold = the coefficient. Only when the limit is a dollar amount is the metric a sum.
- Categories: pick clear snake_case names (capex, opex, rent, revenue, payroll, taxes,
  insurance, utilities, consulting, ...) and define each in category_definitions so a
  separate classifier can label raw ledger lines with them. Every cat() used in any formula
  or threshold MUST have a definition.

Return ONLY JSON matching this schema:
{schema}

INDEX of all corpus documents (id | type | company):
{index}

DOCUMENTS for {company} ({sc}, {acc}):
{docs}
"""


def build_index():
    # include EVERYTHING (decoys too, labeled): a misclassified document must never
    # become invisible to need_files
    return "\n".join(
        f"{r['file']} | {r['doc_type']} | {r.get('company','')}"
        for r in REG
    )


# document kinds that can carry covenant-relevant facts; anything else stays out
# of a borrower's dossier even when it names the borrower
OWNED_TYPES = {"credit_agreement", "audit_final", "audit_draft", "kyc_dossier",
               "financial_statement", "memo"}


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def docs_for(acc):
    own = [r for r in REG if r.get("account_id", "").startswith(acc)]
    company = next((r.get("company") for r in own
                    if r["doc_type"] == "credit_agreement" and not r.get("is_stale")), "")
    # treasury memos, FS notes and some final audit reports name the borrower but
    # print no account id — account-only matching silently drops them
    if company:
        own += [r for r in REG
                if not r.get("account_id") and r["doc_type"] in OWNED_TYPES
                and _norm(r.get("company")) == _norm(company)]
    keep = [r["file"] for r in own if not r.get("is_stale")]
    quarantine = [r["file"] for r in own if r.get("is_stale")]
    return keep, quarantine, company or "?"


def extract(sc):
    acc = SCENARIOS[sc]
    keep, quar, company = docs_for(acc)

    def render(files, extra=()):
        parts = []
        for f in list(files) + list(extra):
            p = TXT / f"{f}.txt"
            if p.exists():
                parts.append(f"===== {f} =====\n{p.read_text()}")
        return "\n\n".join(parts)

    def render_quar(files):
        # stale docs included truncated, clearly marked
        parts = []
        for f in files:
            p = TXT / f"{f}.txt"
            if p.exists():
                parts.append(f"===== {f} (SUPERSEDED/DRAFT — for quarantine records only) =====\n"
                             + p.read_text()[:4000])
        return "\n\n".join(parts)

    import re as _re

    def defects(d):
        """Consistency check: every ext()/cat() the formulas use must be backed."""
        covs = json.dumps(d.get("covenants", {}))
        out = []
        # every borrower ledger row with an EMPTY amount must be covered by an
        # adjustment (final audit docs supply the number)
        covered = {a.get("txn_id") for a in d.get("adjustments", [])}
        with open(HERE.parent / "master_ledger_2025.csv") as _f:
            for _r in csv.DictReader(_f):
                if _r["txn_id"].startswith(f"TXN-{sc}-") and not _r["amount"].strip() \
                        and _r["txn_id"] not in covered:
                    out.append(f"ledger row {_r['txn_id']} has an EMPTY amount; a FINAL "
                               f"audit/treasury document states its actual amount — find it "
                               f"and add a set_amount adjustment")
        # a per-quarter clause whose formula is a whole-period sum silently becomes
        # an annual test (rule 10): the metric must be built from *_qN categories
        for cl, cov in (d.get("covenants") or {}).items():
            blob = f"{cov.get('clause_quote', '')} {cov.get('name', '')} {cov.get('notes', '')}"
            expr = f"{cov.get('formula', '')} {cov.get('threshold', '')} {cov.get('applies_if') or ''}"
            if _re.search(r"кварта|quarter", blob, _re.I) and not _re.search(r"_q[1-4]'", expr):
                out.append(f"covenant {cl} is tested per quarter but its formula/threshold use "
                           f"whole-period cat() sums — split the category into <base>_q1..<base>_q4 "
                           f"(define each with its date range) and take min()/max() over them, per rule 10")
        for k in set(_re.findall(r"ext\('(\w+)'\)", covs)):
            if not d.get("external_values", {}).get(k):
                out.append(f"formula uses ext('{k}') but external_values has no non-zero value "
                           f"for it — extract the printed number from its source document "
                           f"(search the INDEX; request the file via need_files if not given)")
        for k in set(_re.findall(r"cat\('(\w+)'\)", covs)):
            if k not in d.get("category_definitions", {}):
                out.append(f"formula uses cat('{k}') but category_definitions lacks '{k}'")
        return out

    extra, complaint = [], ""
    for _pass in range(3):
        prompt = PROMPT.format(schema=SCHEMA, index=build_index(), sc=sc, acc=acc,
                               company=company,
                               docs=render(keep, extra) + "\n\n" + render_quar(quar)) + complaint
        d = llm(prompt)
        need = [f for f in d.get("need_files", []) if (TXT / f"{f}.txt").exists() and f not in keep + extra]
        probs = defects(d)
        if not need and not probs:
            break
        extra += need
        if any("ext(" in p for p in probs):
            # don't wait for the model to ask: attach every corpus financial
            # statement / other-entity audit doc so the printed figure is in view
            extra += [r["file"] for r in REG
                      if r["doc_type"] in ("financial_statement", "audit_final")
                      and r["file"] not in keep + extra]
        complaint = ("\n\nYOUR PREVIOUS ANSWER HAD DEFECTS — fix them now:\n- "
                     + "\n- ".join(probs)
                     + "\nThe needed number IS printed in one of the attached documents; "
                       "find it and put it in external_values.") if probs else ""
    d["scenario"] = sc
    (DOSSIERS / f"{sc}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
    return sc, d


def main():
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for sc, d in ex.map(extract, SCENARIOS):
            covs = {k: f"{v.get('formula','?')} {v.get('compliance_op','?')} {v.get('threshold','?')}"
                    for k, v in d.get("covenants", {}).items()}
            print(sc, d.get("company"), json.dumps(covs, ensure_ascii=False))


if __name__ == "__main__":
    main()
