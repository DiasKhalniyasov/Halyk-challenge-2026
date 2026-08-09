"""Categorize each borrower's ledger transactions AND separate genuine business
txns from planted decoy noise. One LLM call per borrower; ids echoed and validated.
"""
import concurrent.futures
import csv
import json
import pathlib
import re
from collections import defaultdict

from llm import llm

HERE = pathlib.Path(__file__).parent
DOSSIERS = HERE / "data" / "dossiers"
CATS = HERE / "data" / "categories"
CATS.mkdir(exist_ok=True)
LEDGER = HERE.parent / "master_ledger_2025.csv"

PROMPT = """You are auditing the 2025 bank ledger of {company} (Kazakhstan). The export is
polluted: genuine business transactions are mixed with PLANTED DECOY NOISE lines.

DECOY fingerprints (any strong one -> genuine=false):
- counterparty is a generic Anglo template vendor (Ironwood/Ashford/Bridgeport/Eastgate/
  Glenwood/Juniper/Dunmore/Hartley/Foxridge/Kingsley/Cedarville/Northwind/... style) —
  especially with a site tag like "(Pavlodar block)" or "(Karaganda yard)";
- the SPREAD number shows the same counterparty transacts with many unrelated accounts;
- counterparty's line of business contradicts the description (a payroll bureau charging
  utilities, an insurance company billing marketing, a catering firm charging loan interest);
- description carries template tags: "— <city> <site>", "period NN", "instalment N", "Q3";
- implausible reversal/credit/sweep-back inflows.

GENUINE fingerprints (-> genuine=true):
- specific Kazakh/region-real counterparty (e.g. regional grid, terminal properties,
  personnel bureau, national companies, Halyk Bank) coherent with the description;
- the borrower's operations match the payment purpose; plain description without template tags.
Typically only ~5-15 of a borrower's lines are genuine. Judge each line on its merits.
A row with an EMPTY amount is NOT automatically a decoy — audit documents may supply the
number later; classify it by description/counterparty like any other line.

Also assign EVERY line exactly ONE category (by DESCRIPTION first — what the payment IS;
the counterparty is secondary; a "Payroll Associates" vendor collecting social tax is
taxes, not payroll). Category definitions for this borrower:
{defs}
Also allowed: "other" for anything matching no definition (decoys are usually "other",
but categorize them faithfully too if they clearly match a definition).

Return ONLY JSON: {{"TXN-ID": {{"category": "...", "genuine": true/false}}, ...}}
covering EVERY listed transaction.

TRANSACTIONS (spread = how many distinct accounts this counterparty appears in across the
whole master ledger; 1 = only this borrower):
{txns}
"""


def base_cp(cp):
    return re.sub(r"\s*\(.*?\)\s*", "", cp).strip()


def load_ledger():
    rows = list(csv.DictReader(open(LEDGER)))
    spread = defaultdict(set)
    for r in rows:
        spread[base_cp(r["counterparty"])].add(r["account_id"])
    return rows, {k: len(v) for k, v in spread.items()}


ROWS, SPREAD = load_ledger()


def categorize(path):
    d = json.loads(path.read_text())
    sc = d["scenario"]
    rows = [r for r in ROWS if r["txn_id"].startswith(f"TXN-{sc}-")]
    defs = d.get("category_definitions", {})

    def render(rs):
        return "\n".join(
            f"{r['txn_id']} | {r['date']} | {r['counterparty']} [spread={SPREAD[base_cp(r['counterparty'])]}] | "
            f"{r['description']} | {r['amount']} {r['currency']}"
            for r in rs)

    res = llm(PROMPT.format(company=d.get("company"),
                            defs=json.dumps(defs, ensure_ascii=False, indent=1),
                            txns=render(rows)))
    missing = [r["txn_id"] for r in rows if r["txn_id"] not in res]
    if missing:
        res |= llm(PROMPT.format(company=d.get("company"),
                                 defs=json.dumps(defs, ensure_ascii=False, indent=1),
                                 txns=render([r for r in rows if r["txn_id"] in missing])))
        missing = [r["txn_id"] for r in rows if r["txn_id"] not in res]
    assert not missing, f"{sc}: unclassified {missing}"
    (CATS / f"{sc}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    genuine = sum(1 for v in res.values() if v.get("genuine"))
    return sc, genuine, len(res)


def main():
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for sc, g, n in ex.map(categorize, sorted(DOSSIERS.glob("*.json"))):
            print(f"{sc}: {g}/{n} genuine")


if __name__ == "__main__":
    main()
