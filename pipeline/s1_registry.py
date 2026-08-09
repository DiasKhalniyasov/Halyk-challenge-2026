"""Classify every extracted document → registry.json.
LLM classifies type/company/account; code independently flags staleness banners.
"""
import concurrent.futures
import json
import pathlib
import re

from llm import llm

HERE = pathlib.Path(__file__).parent
TXT = HERE / "data" / "txt"
OUT = HERE / "data" / "registry.json"

BATCH = 8
STALE_RE = re.compile(
    r"НЕДЕЙСТВУЮЩ|НЕ ПРИМЕНЯЕТСЯ|ЗАМЕНЕНА окончательным|заменена окончательным"
    r"|ПРОЕКТ — ПРОМЕЖУТОЧНАЯ|НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ|рабочим документом"
    # English-language borrowers stamp the same banners in English
    r"|SUPERSEDED|NOT OPERATIVE|PRIOR-YEAR AGREEMENT|DRAFT [-—] INTERIM"
    r"|NOT THE\s+AUDITOR|superseded by the final report",
    re.IGNORECASE,
)
# covenant period declared in an agreement's preamble, ru and en wordings
PERIOD_YEAR_RE = re.compile(
    r"(?:Ковенантн\w+\s+период\w*\s*с|Covenant Period, being)\s*(\d{4})-\d{2}-\d{2}")

from common import scenario_accounts

REAL_ACCOUNTS = ", ".join(sorted(set(scenario_accounts().values())))

PROMPT = """You classify corporate documents for a covenant-compliance task.
Real borrowers bank at Halyk Bank with account ids: %REAL_ACCOUNTS%.
Decoy noise = template/recycled content: other ACC-9xxx account docs, generic policies,
brand guides, memos with placeholder companies, server logs. Sub-accounts like
ACC-7803-02 belong to affiliates, not the borrower itself.
IMPORTANT: financial statements or audit documents of OTHER entities (parent/holding
companies, e.g. a consolidated FS with real figures) are NOT noise even without an
account id — classify them financial_statement/audit_final; covenants may reference
their numbers.

For EACH document below return an object:
{"file": "<id>", "doc_type": "credit_agreement|audit_final|audit_draft|kyc_dossier|financial_statement|memo|archive_readme|decoy_noise",
 "company": "<company the doc is ABOUT, or ''>", "account_id": "<ACC-XXXX or ''>",
 "period": "<fiscal year or date range it covers, or ''>",
 "is_superseded": true/false  (true if the doc itself says it is a draft/old edition/replaced),
 "note": "<one line: what covenant-relevant info it contains, or 'noise'>"}

audit_final = final auditor report / financial statement notes with a covenant-compliance
addendum ("окончательный отчёт", "Примечания к финансовой отчётности").
audit_draft = interim classification worksheet marked as draft/superseded.
Return ONLY a JSON array with one object per document, same order.

DOCUMENTS:
"""


PROMPT = PROMPT.replace("%REAL_ACCOUNTS%", REAL_ACCOUNTS)


def doc_snippet(p: pathlib.Path) -> str:
    t = p.read_text()
    if len(t) <= 3200:
        body = t
    else:
        body = t[:2500] + "\n[...]\n" + t[-600:]
    return f"=== {p.stem} ===\n{body}\n"


def classify_batch(files):
    prompt = PROMPT + "\n".join(doc_snippet(f) for f in files)
    res = llm(prompt)
    assert isinstance(res, list), "expected JSON array"
    got = {r.get("file") for r in res}
    missing = [f for f in files if f.stem not in got]
    if missing:  # model skipped some docs — retry just those
        res += llm(PROMPT + "\n".join(doc_snippet(f) for f in missing))
        got = {r.get("file") for r in res}
        missing = [f for f in files if f.stem not in got]
    assert not missing, f"unclassified: {[f.stem for f in missing]}"
    return res


def main():
    files = sorted(TXT.glob("*.txt"))
    # near-empty extracts (Thumbs.db, .DS_Store and similar junk) skip the LLM
    junk = [f for f in files if len(f.read_text().strip()) < 50]
    files = [f for f in files if f not in junk]
    rows = [{"file": f.stem, "doc_type": "decoy_noise", "company": "", "account_id": "",
             "period": "", "is_superseded": False, "note": "near-empty extract (junk file)"}
            for f in junk]
    batches = [files[i:i + BATCH] for i in range(0, len(files), BATCH)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for res in ex.map(classify_batch, batches):
            rows.extend(res)
    # code-side staleness signal (banner regex on head of doc)
    by_file = {r["file"]: r for r in rows}
    year = {}
    for f in files:
        text = f.read_text()
        r = by_file.get(f.stem)
        if r is not None:
            r["stale_banner"] = bool(STALE_RE.search(text[:800]))
            r["is_stale"] = r["stale_banner"] or r.get("is_superseded", False)
            m = PERIOD_YEAR_RE.search(text)
            if m:
                year[f.stem] = m.group(1)
    # a banner can be missing from the text (some are stamped as an image the OCR
    # drops): among the agreements of one account only the latest covenant period
    # is operative, so demote every earlier edition regardless of banner
    latest = {}
    for r in rows:
        if r["doc_type"] == "credit_agreement" and r.get("account_id") and r["file"] in year:
            acc = r["account_id"]
            latest[acc] = max(latest.get(acc, ""), year[r["file"]])
    for r in rows:
        y = year.get(r["file"])
        if r["doc_type"] == "credit_agreement" and y and y < latest.get(r.get("account_id"), y):
            r["superseded_by_period"] = True
            r["is_stale"] = True
    OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    from collections import Counter
    print(Counter(r["doc_type"] for r in rows))
    print("stale:", sum(1 for r in rows if r.get("is_stale")))


if __name__ == "__main__":
    main()
