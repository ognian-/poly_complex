#!/usr/bin/env python3
"""Read-only validation of frozen questions, original scope and baseline blobs."""
import json
from pathlib import Path
from freeze import BASELINE, OUT, baseline_bytes, canonical, digest


def main():
    manifest = json.loads((OUT / "manifest.json").read_text())
    rows = [json.loads(line) for line in (OUT / "questions.jsonl").read_text().splitlines()]
    regs = [json.loads(line) for line in baseline_bytes("discovery-frontier/commitments-v1.jsonl").decode().splitlines()]
    scope = json.loads(baseline_bytes("planning/after-theory356/scope-v2.json"))
    assert [r["commitment_id"] for r in rows] == [r["commitment_id"] for r in regs]
    assert len(rows) == len({r["commitment_id"] for r in rows}) == 64
    assert set(r["commitment_id"] for r in rows) == set(scope["carried_commitment_ids"]) == set(scope["must_attempt_commitment_ids"])
    hashes = {x["commitment_id"]: x["question_sha256"] for x in manifest["questions"]}
    for row, reg in zip(rows, regs):
        qhash = row.pop("question_sha256")
        assert qhash == digest(canonical(row)) == hashes[reg["commitment_id"]]
        assert row["registration_sha256"] == digest(canonical(reg))
        for key, source in (("original_question", "question"), ("original_completion_test", "completion_test"), ("registered_facets", "facets"), ("registered_dependencies", "dependencies")):
            assert row[key] == reg[source], (row["commitment_id"], key)
        assert set(reg["guards"]).issubset(row["guards"])
        assert row["campaign_baseline_commit"] == BASELINE
        assert row["automatic_promotions"] == 0 and not row["composable"]
        assert row["freeze_boundary"]["author_new_theory357_source_or_mirror_reads"] == 0
        assert row["freeze_boundary"]["question_probes_executed"] == 0
        assert len(row["proposed_tests"]) >= 2 and len(row["alternate_angles"]) >= 2
        assert all(len(t["description"]) > 90 and t["execution_status"] == "proposed-not-executed" for t in row["proposed_tests"])
        assert row["existing_receiver_inputs"] and row["missing_producer_obligations"]
    for x in manifest["baseline_pins"]:
        data = baseline_bytes(x["path"])
        assert x["commit"] == BASELINE and x["sha256"] == digest(data) and x["bytes"] == len(data)
    for x in manifest["output_pins"]:
        data = (OUT.parents[2] / x["path"]).read_bytes()
        assert x["sha256"] == digest(data) and x["bytes"] == len(data)
    families = json.loads((OUT / "families.json").read_text())
    grouped = [cid for g in families["receiver_groups"] for cid in g["commitment_ids"]]
    assert len(grouped) == 64 and set(grouped) == set(scope["carried_commitment_ids"])
    assert len(families["shared_origin_groups"][0]["commitment_ids"]) == 7
    print(json.dumps({"validation": "PASS", "questions": 64, "exact_original_questions_and_completion_tests": True, "question_hashes_and_baseline_pins": True, "probes_executed": 0, "automatic_promotions": 0}))


if __name__ == "__main__":
    main()
