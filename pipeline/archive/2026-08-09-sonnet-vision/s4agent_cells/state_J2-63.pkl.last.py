import json
answer = {
  "ANSWER": {"status": status, "actual": actual, "evidence_txn_id": evidence_txn_id},
  "GATES": {"formula_gate": "YES" if formula_gate else "NO",
            "counterfactual_gate": "YES" if counterfactual_gate else "NO",
            "addback_gate": "YES" if addback_gate else "NO",
            "arithmetic_gate": "YES" if arithmetic_gate else "NO"}
}
print(json.dumps(answer, allow_nan=True))
