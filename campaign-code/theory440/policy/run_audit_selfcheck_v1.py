#!/usr/bin/env python3
import copy
import hashlib
import json
import tempfile
from pathlib import Path
from audit_export_v1 import ROOT, audit

HERE = Path(__file__).resolve().parent
evaluation_path = HERE / "trajectory-evaluation-v1.json"
evaluation = json.loads(evaluation_path.read_text())
positive = audit(evaluation)
rows = [json.loads(line) for line in (ROOT / evaluation["research_export"]["path"]).read_text().splitlines()]


def row_cluster(e, r): r[2]["conservative_lineage_group"] = "invented-independent-moving"
def native_state(e, r): r[0]["construction_record"]["actions"][0]["state_after_hash"] = "0" * 64
def row_training(e, r): r[1]["training_eligible"] = True


mutations = [
    ("inflated-family-count", lambda e, r: e.update(canonical_family_records=12)),
    ("correlated-lineage-split", row_cluster),
    ("invented-native-state", native_state),
    ("training-from-receipts", row_training),
    ("readiness-open", lambda e, r: e.update(training_readiness_gate_opened=True)),
    ("boolean-promotion", lambda e, r: e.update(automatic_promotions=False)),
    ("deferred-execution-credit", lambda e, r: e["deferred_commitments"].update(execution_credit=1)),
    ("unknown-as-negative", lambda e, r: e["leakage_audit"].update(unknown_or_unexecuted_questions_are_negative_labels=True)),
    ("invented-ranking-gain", lambda e, r: e["equal_checker_budget_comparison"].update(learned_ranking_gain=0.5)),
    ("misleading-schema", lambda e, r: e.update(schema="AtlasTrajectoryTrainingReady-v1")),
]
outcomes = []
with tempfile.TemporaryDirectory(prefix="audit-probes-", dir=HERE) as tmp:
    for name, mutate in mutations:
        e, r = copy.deepcopy(evaluation), copy.deepcopy(rows)
        mutate(e, r)
        path = Path(tmp) / (name + ".jsonl")
        data = "".join(json.dumps(row, sort_keys=True) + "\n" for row in r).encode()
        path.write_bytes(data)
        e["research_export"] = {"path": str(path.relative_to(ROOT)), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
        try:
            audit(e)
        except ValueError as error:
            outcomes.append({"case": name, "status": "REJECTED", "reason": str(error), "export_pin_recomputed": True})
        else:
            raise AssertionError("Hostile accepted: " + name)
result = {"schema": "Theory440TrajectoryAuditSelfcheck-v1", "status": "PASS-SELF-AUDIT", "positive": positive,
          "hostile_cases_rejected": len(outcomes), "hostiles": outcomes, "independent_review": False,
          "automatic_promotions": 0}
print(json.dumps(result, indent=2, sort_keys=True))
