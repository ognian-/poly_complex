#!/usr/bin/env python3
"""Seal literal query outcomes and their complete-context conservation."""
from datetime import datetime, timezone
from hashlib import sha256
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def pin(path):
    path = path if isinstance(path, Path) else ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), sha256=sha256(data).hexdigest(), bytes=len(data))


def read(path):
    return json.loads(path.read_text())


def raw(path):
    return json.loads(gzip.decompress(path.read_bytes()))


def main():
    original_path = OWN / "prospective-portfolio-v1.json"
    original = read(original_path)
    followup_path = OWN / "operand-followups-v1.json"
    followup = read(followup_path)
    contexts = raw(ROOT / original["complete_retained_contexts"]["path"])
    scope = read(ROOT / original["authoritative_scope"]["path"])
    assert contexts["full_original_parent_records"] == {q["commitment_id"]: q for q in scope["questions"]}
    negative_path = OWN / "intent-guard-negative-v1.json"
    negative = read(negative_path)
    rejected_id = negative["frozen_literal_request"]["request_id"]
    assert rejected_id == "parent.376-object-retained-transition"
    assert read(OWN / "runs/prospective-continuation-v1/receipt.json")["status"] == "PASS"
    assert read(OWN / "runs/operand-followups-v1/receipt.json")["status"] == "PASS"
    outcomes = []
    original_successes = {}
    followup_successes = {}
    for proposal in original["requests"]:
        paths = [OWN / "runs" / run / proposal["anticipated_trace_suffix"] for run in ("prospective-v1", "prospective-continuation-v1")]
        paths = [p for p in paths if p.exists()]
        if proposal["request_id"] == rejected_id:
            assert paths == []
            assert negative["frozen_literal_request"] == proposal
            outcomes.append(dict(request_id=rejected_id, status="actual-public-Source-intent-rejection", raw=pin(negative_path),
                                 query=proposal["query"], parents=proposal["target_parent_ids"],
                                 mathematical_no_path=False, receiver_or_source_absence=False))
            continue
        assert len(paths) == 1, "Missing query or successful replay"
        value = raw(paths[0]); assert value["frozen_proposal"] == proposal
        query = value["actual_query"]
        assert query["question"] == proposal["query"] and query["automatic_promotions"] == 0
        assert query["literature_candidates"]["native_checker_calls"] == query["current_manual_receiver_bindings"]["native_checker_calls"] == 0
        original_successes[proposal["request_id"]] = query
        outcomes.append(dict(request_id=proposal["request_id"], status="actual-advisory-positive-retrieval", raw=pin(paths[0]),
                             query=proposal["query"], parents=proposal["target_parent_ids"], metadata_match_is_construction=False))
    comparisons = []
    for proposal in followup["requests"]:
        path = OWN / "runs/operand-followups-v1" / proposal["anticipated_trace_suffix"]
        value = raw(path); assert value["frozen_proposal"] == proposal
        query = value["actual_query"]
        assert query["question"] == proposal["query"] and query["automatic_promotions"] == 0
        assert query["literature_candidates"]["native_checker_calls"] == query["current_manual_receiver_bindings"]["native_checker_calls"] == 0
        followup_successes[proposal["original_request_id"]] = query
        old = original_successes.get(proposal["original_request_id"])
        comparisons.append(dict(
            original_request_id=proposal["original_request_id"], original_query=proposal["original_request_query"],
            original_outcome="actual-advisory-positive-retrieval" if old else "actual-public-Source-intent-rejection",
            original_evidence=proposal["actual_feedback_origin"],
            operand_query=proposal["query"], operand_evidence=pin(path),
            full_context=proposal["full_context"], receiver_guards_unchanged=True,
            receiver_near_match_separator=proposal["receiver_near_match_separator"],
            equal_limit_per_arm=4, equal_native_checker_budget=0,
            original_metadata_ids=[c["id"] for c in old["metadata"]["portfolio"]] if old else [],
            operand_metadata_ids=[c["id"] for c in query["metadata"]["portfolio"]],
            original_slot_references_before=old["literature_candidates"]["original_slots"]["matching_slot_references"] if old else None,
            original_slot_references_after=query["literature_candidates"]["original_slots"]["matching_slot_references"],
            source_paper_leads_after=[dict(library=l["library"], matches=[dict(paper_id=p["paper_id"], title=p["title"]) for p in l["paper_leads"]["matches"]]) for l in query["literature_candidates"]["libraries"]],
            mathematical_relevance_score_or_promotion_claimed=False,
            original_receipt_unchanged=True))
    assert len(original_successes) == 124 and len(followup_successes) == 10
    parent_ids = {q["commitment_id"] for q in scope["questions"]}
    positive_parent_ids = {r.split(".", 1)[1] for r in original_successes if r.startswith("parent.")}
    positive_parent_ids |= {r.split(".", 1)[1] for r in followup_successes if r.startswith("parent.")}
    assert positive_parent_ids == parent_ids and len(parent_ids) == 63
    kinds = {kind: sum(r["kind"] == kind for r in original["requests"]) for kind in {r["kind"] for r in original["requests"]}}
    assert kinds == dict(parent=63, facet=33, candidate=6, **{"cp-test": 9, "prym-test": 9, "cp-action": 5})
    coverage = read(OWN / "coverage-v1.json")
    assert len(contexts["all_historical_and_current_facet_records"]) == 75
    assert coverage["counts"]["all_unique_facet_parent_attachments"] == 463
    assert len(contexts["full_current_33_facet_records"]) == 33
    assert sum(len(f["parents"]) for f in contexts["full_current_33_facet_records"].values()) == 146
    assert len(contexts["full_six_candidate_extensions"]) == 6
    assert sum(len(c["parents"]) for c in contexts["full_six_candidate_extensions"].values()) == 62
    assert sum(len(c.get("guard_only_parents", [])) for c in contexts["full_six_candidate_extensions"].values()) == 2
    body = dict(
        schema="Theory362ProspectiveDiscoveryExecutionCoverage-v1", sealed_utc=datetime.now(timezone.utc).isoformat(),
        authority="Actual guarded pre-publication Source query evidence only. Root mathematical adjudication, new source indexing, native adapters and postchange current probes remain separate required work.",
        original_portfolio=pin(original_path), original_complete_contexts=original["complete_retained_contexts"],
        original_prepared_coverage=pin(OWN / "coverage-v1.json"), full_scope=original["authoritative_scope"],
        initial_actual_failure=pin(OWN / "runs/prospective-v1/failure.json"),
        unchanged_continuation_receipt=pin(OWN / "runs/prospective-continuation-v1/receipt.json"),
        actual_operand_followups=pin(OWN / "runs/operand-followups-v1/receipt.json"),
        original_complete_branch_summary=pin(OWN / "branch-summary-complete-v1.json"),
        literal_outcomes=outcomes, operand_comparisons=comparisons,
        counts=dict(original_frozen_requests=125, original_positive_queries=124, original_actual_intent_rejections=1,
                    operand_followup_positive_queries=10, actual_public_Source_calls=135,
                    original_positive_requests_replayed=0, all_parent_ids=63, parents_with_a_positive_query_after_repair=63,
                    distinct_current_facets=33, distinct_candidate_extensions=6, literal_cp_tests=9,
                    literal_prym_tests=9, literal_projector_actions=5, all_historical_current_facet_ids=75,
                    all_unique_historical_current_facet_parent_attachments=463,
                    current_facet_parent_attachments=146, candidate_primary_attachments=62, candidate_guard_only_attachments=2),
        checks=dict(full_63_parent_records_equal_authoritative_scope=True, all_original_literal_requests_accounted=True,
                    all_63_parent_queries_positive_after_one_guarded_lexical_repair=True,
                    all_33_current_facets_and_six_candidate_extensions_executed=True,
                    all_literal_tests_actions_and_full_guards_preserved=True,
                    original_positive_queries_not_replayed=True, rejected_original_literal_request_preserved=True,
                    normal_verified_public_Source_used=True, backend_and_default_data_changed=False,
                    corpus_mirror_mutated=False, mathematical_completion_claimed=False,
                    native_construction_or_root_promotion=False, postchange_current_pass_claimed=False),
        automatic_promotions=0, native_checker_calls=0, full_parent_closures=0,
        original_slot_followup_boundary="All ten punctuation-free follow-ups still abstain in the exact all-substring original-slot arm. Syntax repair and selected metadata/source improvements do not establish that arm's corpus coverage or mathematical discovery.",
        training_boundary="Generated companion query receipts are one bounded search experiment, not independent labelled mathematical trajectories.",
        remaining_root_work=["Perform exact receiver-local mathematical/source probes and root adjudication.",
                             "Integrate new conic/Prym external source and packet into typed searchable source/atlas records honestly.",
                             "Run actual watched current-backend passes after Theory362 data publication and preserve all original full-parent obligations.",
                             "Complete recurrent lanes, phase publication, validation, conservation, synthesis and semantic commits before Theory363."])
    target = OWN / "execution-coverage-v1.json"
    assert not target.exists(), "Append-only final coverage exists"
    target.write_text(json.dumps(body, sort_keys=True, indent=2) + "\n")
    print(json.dumps(dict(receipt=pin(target), counts=body["counts"], automatic_promotions=0, parent_closures=0), indent=2))


if __name__ == "__main__":
    main()
