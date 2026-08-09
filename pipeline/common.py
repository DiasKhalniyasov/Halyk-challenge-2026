"""Shared helpers: scenario->account map derived from the data, never hardcoded."""
import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).parent.parent
LEDGER = ROOT / "master_ledger_2025.csv"
TEMPLATE = ROOT / "submission_template.json"


def scenario_accounts() -> dict:
    """{scenario_id: account_id} for every scenario in the submission template,
    resolved via the ledger rule: txn_id TXN-<scenario>-NNNN -> account_id."""
    scenarios = set(json.loads(TEMPLATE.read_text())["answers"])
    m = {}
    with open(LEDGER) as f:
        for r in csv.DictReader(f):
            sc = r["txn_id"].replace("TXN-", "").rsplit("-", 1)[0]
            if sc in scenarios and sc not in m:
                m[sc] = r["account_id"]
    missing = scenarios - set(m)
    assert not missing, f"template scenarios absent from ledger: {missing}"
    return m
