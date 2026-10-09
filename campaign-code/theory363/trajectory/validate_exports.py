"""Validate retained bytes and canonical projections without queries or checkers."""
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    raw = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "bytes": len(raw), "sha256": sha256(raw).hexdigest()}


decoded = {}


def read(path):
    if path not in decoded:
        p = ROOT / path
        raw = p.read_bytes()
        decoded[path] = json.loads(gzip.decompress(raw) if p.suffix == ".gz" else raw)
    return decoded[path]


def main():
    references = {}

    def collect(value):
        if isinstance(value, dict):
            if {"path", "bytes", "sha256"} <= value.keys():
                ref = {k: value[k] for k in ("path", "bytes", "sha256")}
                key = (ref["path"], ref["sha256"])
                assert references.get(key, ref) == ref
                references[key] = ref
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)

    for name in ["manifest-v2.json", "manifest-v1.json", "current-execution-freeze-v2.json",
                 "questions-actions-freeze-v1.json", "freeze-v1.json", "model-card-v1.json",
                 "family-groups-v1.json", "finite-checker-transcripts-v1.json"]:
        collect(read(str((OUT / name).relative_to(ROOT))))
    records = [json.loads(line) for line in (OUT / "canonical-trajectories-v1.jsonl").read_text().splitlines()]
    assert len(records) == len({r["trajectory_id"] for r in records}) == 331
    source_counts = Counter()
    unknown = known = context_records = parents = 0
    for record in records:
        collect(record)
        assert record["training_eligible"] is False
        assert record["automatic_promotions"] == 0
        for step in record["steps"]:
            before, after, feedback = (step[k] for k in ("state_before", "state_after", "feedback"))
            assert digest(before) == step["state_before_sha256"]
            assert digest(after) == step["state_after_sha256"]
            assert before["derivation_digest"] == digest(before["current_ast"])
            assert after["derivation_digest"] == digest(after["current_ast"])
            assert after["feedback_digest"] == digest(feedback)
            assert after["remaining_checker_budget"] == 0
            assert step["action"] == record["canonical_construction_ast"]
        if record["origin_class"] not in {"prospective-before363-publication", "actual-current-source-after363-activation"}:
            continue
        source_counts[record["execution_origin"]] += 1
        raw = read(record["provenance"]["actual_output"]["path"])
        proposal = raw.get("frozen_proposal", raw.get("proposal", raw.get("request", {})))
        result = raw.get("actual_query", raw.get("result", raw.get("source_result", {})))
        assert record["provenance"]["proposal"] == proposal
        assert record["parent_families"] == proposal.get("target_parent_ids", proposal.get("parents", []))
        assert record["request_id"] == proposal.get("request_id", proposal.get("id"))
        assert record["request_origin"] == proposal.get("origin")
        assert record["canonical_construction_ast"]["question"] == proposal.get("query", result.get("question", ""))
        assert record["full_context"] == raw.get("full_context", proposal.get("full_context"))
        context = record["full_context"]
        if {"manifest", "json_pointer", "record_canonical_sha256"} <= context.keys():
            value = read(context["manifest"]["path"])
            for token in context["json_pointer"].split("/")[1:]:
                token = token.replace("~1", "/").replace("~0", "~")
                value = value[int(token)] if isinstance(value, list) else value[token]
            assert digest(value) == context["record_canonical_sha256"]
            context_records += 1
            if record["origin_class"] == "actual-current-source-after363-activation" and proposal["kind"] == "parent":
                assert proposal["exact_original_question"] is True
                assert proposal["query"] == value["question"]
                parents += 1
        feedback = record["steps"][0]["feedback"]
        assert record["terminal_class"] == "conditional"
        if record["full_source_portfolio_captured"]:
            assert feedback["result_sha256"] == digest(result)
            assert "checked_subset_sha256" not in feedback
        else:
            assert feedback["checked_subset_sha256"] == digest(result)
            assert "result_sha256" not in feedback
            assert record["provenance"]["checked_observation_subset"] == result
            assert feedback["checked_observation_subset"] == result
            if proposal["kind"] == "parent":
                assert feedback["source_branch_status"] == feedback["accepted_versus_bounded_guard"] == "UNKNOWN"
                assert feedback["observed_row"]["source_query_branch_captured"] is False
                assert feedback["observed_row"]["matched_exact_context"] is None
                unknown += 1
            else:
                assert feedback["source_branch_status"] == "known external version-routing assertions passed"
                known += 1
    assert dict(source_counts) == {"actual-frozen-prospective-query": 133,
                                   "consumed-actual-independent-current-query": 65,
                                   "fresh-root-current-query": 83}
    assert (unknown, known, parents, context_records) == (63, 2, 63, 266)
    for reference in references.values():
        assert pin(reference["path"]) == reference, reference["path"]
    card = read(str((OUT / "model-card-v1.json").relative_to(ROOT)))
    assert card["effective_independent_training_samples"] == 0
    assert card["training_performed"] is False
    assert card["raw_companions"] == {"radius_rays": 84, "recorder_branches": 14592}
    receipt = {"schema": "Theory363TrajectoryRetainedProjectionValidation-v1", "status": "PASS",
               "dataset": pin(OUT / "canonical-trajectories-v1.jsonl"),
               "final_manifest": pin(OUT / "manifest-v2.json"), "validator": pin(Path(__file__)),
               "unique_canonical_records": 331, "retained_references_verified": len(references),
               "state_action_feedback_hashes_verified": True, "source_execution_partition": dict(source_counts),
               "raw_request_projection_exact": True, "resolved_full_context_record_digests": context_records,
               "current_original_parent_questions_exact": parents, "unknown_adopted_parent_branches": unknown,
               "known_adopted_external_assertions": known, "source_queries": 0, "new_checker_calls": 0,
               "effective_independent_training_samples": 0, "automatic_promotions": 0}
    path = OUT / "validation-v1.json"
    if path.exists():
        raise ValueError("Append-only validation exists: " + str(path))
    path.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    print(canonical({"receipt": pin(path), "references_verified": len(references), "status": "PASS"}))


if __name__ == "__main__":
    main()
