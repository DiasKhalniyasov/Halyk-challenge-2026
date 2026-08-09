"""Score submission.json against ground_truth.json with the exact case formula:
status 0.50 exact; actual 0.30 * max(0, 1 - e/0.05); evidence 0.20 exact when key
has a txn id, else rides the actual scale. Whole cell = 0 when status wrong.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).parent.parent
SUB = json.loads((ROOT / "submission.json").read_text())
GT = json.loads((ROOT / "ground_truth.json").read_text())


def actual_scale(mine, key):
    if not isinstance(mine, (int, float)) or key in (None, 0):
        return 0.0 if key not in (None,) else 0.0
    e = abs(mine - key) / abs(key)
    return max(0.0, 1 - e / 0.05)


def main():
    total, maxtotal = 0.0, 0.0
    rows = []
    for sc, covs in GT["scenarios"].items():
        for clause, key in covs["covenants"].items():
            maxtotal += 1
            mine = SUB["answers"].get(sc, {}).get(clause, {})
            cell = 0.0
            note = ""
            if mine.get("status") == key["status"]:
                cell += 0.5
                scale = actual_scale(mine.get("actual"), key["actual"])
                cell += 0.3 * scale
                if key["evidence_txn_id"] is None:
                    cell += 0.2 * scale
                elif mine.get("evidence_txn_id") == key["evidence_txn_id"]:
                    cell += 0.2
                else:
                    note = f"evidence: {mine.get('evidence_txn_id')} != {key['evidence_txn_id']}"
                if scale < 0.999:
                    note += f" actual: {mine.get('actual')} vs {key['actual']}"
            else:
                note = f"STATUS {mine.get('status')} != {key['status']} (actual {mine.get('actual')} vs {key['actual']})"
            total += cell
            rows.append((sc, clause, round(cell, 3), note))
    for r in sorted(rows, key=lambda r: r[2]):
        print(f"{r[0]:>4} {r[1]} {r[2]:5.3f}  {r[3]}")
    print(f"\nTOTAL {total:.3f} / {maxtotal:.0f}  ({100*total/maxtotal:.1f}%)")


if __name__ == "__main__":
    main()
