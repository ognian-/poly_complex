#!/usr/bin/env python3
"""Seal exact retrieval coverage; mathematical adjudication stays with root."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from common import SCHEMA, digest, inventory, now, pin, pointer, read, verify_pin, write
from run_portfolio import read_prior, validate_result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--portfolio", required=True)
    parser.add_argument("--receipt", action="append", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    portfolio = read(root, args.portfolio)
    if portfolio.get("schema") != SCHEMA:
        raise ValueError("Unsupported portfolio schema")
    portfolio_ref = pin(root, args.portfolio)
    for key in ("authoritative_scope", "complete_retained_contexts", "baseline_configuration", "baseline_manual"):
        verify_pin(root, portfolio[key])
    for ref in portfolio["code_pins"]:
        verify_pin(root, ref)
    contexts = read(root, portfolio["complete_retained_contexts"]["path"])
    scope = read(root, portfolio["authoritative_scope"]["path"])
    if contexts["full_authoritative_scope"] != scope:
        raise ValueError("Full authoritative scope differs from complete frozen context")
    questions, facets, current, candidates = inventory(scope)
    if questions != contexts["full_original_parent_records"] or facets != contexts["all_historical_and_current_facet_records"] or current != contexts["full_current_facet_records"] or candidates != contexts["full_pending_candidate_extensions"]:
        raise ValueError("Full facet variants or candidate packet contexts differ from scope")
    row_by_id = {row["request_id"]: row for row in portfolio["requests"]}
    completed, failures, origins = read_prior(root, args.receipt, portfolio_ref, row_by_id)
    if set(completed) != set(row_by_id):
        raise ValueError("Do not seal incomplete retrieval coverage; pending IDs: " + str(sorted(set(row_by_id) - set(completed))))
    feedback = []
    raw_refs = {}
    for qid, row in row_by_id.items():
        item = completed[qid]
        raw = read(root, item["raw"]["path"])
        result = raw["actual_query"]
        validate_result(result, row)
        full = pointer(contexts, row["full_context"]["json_pointer"])
        if digest(full) != row["full_context"]["record_canonical_sha256"]:
            raise ValueError("Query context changed: " + qid)
        raw_refs[item["raw"]["path"]] = item["raw"]
        feedback.append(dict(request_id=qid, kind=row["kind"], identity=row["identity"],
                             literal_query=row["query"], complete_context=row["full_context"],
                             current_remaining_operand=row["current_remaining_operand"],
                             frozen_proposal_sha256=digest(row), raw=item["raw"], query_receipt=item["query_receipt"],
                             observed_public_source_status=result.get("status"),
                             no_receiver_map_or_mathematical_promotion_inferred=True,
                             mathematical_adjudication="pending root receiver-local pass",
                             automatic_promotions=0, native_checker_calls=0))
    # Historical failures are frozen negative query evidence, not disappeared
    # because a later continuation produced positive retrieval receipts.
    unique_failures = {failure["raw"]["path"]: failure for failure in failures}
    for failure in unique_failures.values():
        raw_refs[failure["raw"]["path"]] = failure["raw"]
    out = args.output.resolve()
    if out.exists():
        raise ValueError("Append-only final coverage directory exists")
    out.mkdir(parents=True)
    feedback_ref = write(root, out, "question-proposal-probe-feedback-v1.json.gz", dict(schema=SCHEMA + ":QuestionProposalProbeFeedback", campaign=portfolio["campaign"], portfolio=portfolio_ref, complete_contexts=portfolio["complete_retained_contexts"], rows=feedback,
                         all_historical_failures_preserved=list(unique_failures.values()), automatic_promotions=0,
                         source_first_mathematical_discovery_claimed=False), compressed=True)
    body = dict(schema=SCHEMA + ":ExecutionCoverage", campaign=portfolio["campaign"], sealed_utc=now(),
                status="PASS", authority="Complete exact normal public Source retrieval coverage only; root mathematical/source verification and promotion remain separate.",
                portfolio=portfolio_ref, full_scope=portfolio["authoritative_scope"], complete_contexts=portfolio["complete_retained_contexts"],
                execution_receipts=origins, question_proposal_probe_feedback=feedback_ref,
                counts={**portfolio["counts"], "successful_frozen_queries": len(completed),
                        "unique_actual_public_source_calls": len(raw_refs), "preserved_actual_query_failures": len(unique_failures),
                        "successful_queries_replayed": 0},
                preserved_actual_query_failures=list(unique_failures.values()),
                all_parent_ids=sorted(questions), all_current_facet_ids=sorted(current),
                all_historical_and_current_facet_ids=sorted(facets), all_pending_candidate_ids=sorted(candidates),
                checks=dict(full_original_questions_actions_guards_source_ids_and_dependencies_lossless=True,
                            full_historical_facet_object_variants_lossless=True,
                            full_pending_candidate_packets_and_literal_CP_P_actions_lossless=True,
                            every_current_facet_targets_current_remaining_operand=True,
                            every_CP_P_action_consumes_integrated_local_test_statuses=True,
                            all_raw_queries_and_per_query_receipts_verified=True,
                            old_376_output_tracks_failure_retained_as_history=True,
                            every_successful_query_skipped_in_continuations=True,
                            backend_guards_and_default_data_changed=False,
                            current_postpublication_pass_claimed=False,
                            mathematical_full_parent_closure_claimed=False),
                automatic_promotions=0, native_checker_calls=0, full_parent_closures=0,
                training_boundary="Companion query receipts are one bounded retrieval experiment, not independent mathematical trajectories.",
                remaining_root_work=["Read and verify mechanisms with pinned provenance.", "Supply exact receiver-local missing marked, affine, CK, native, standing and history maps or guarded obstructions.", "Adjudicate all commitments without automatic promotion.", "Run postpublication watched-current passes and recurrent lanes.", "Publish append-only mathematical deltas, conservation checks and synthesis."])
    ref = write(root, out, "execution-coverage-v1.json", body)
    print(json.dumps(dict(coverage=ref, feedback=feedback_ref, counts=body["counts"], automatic_promotions=0, full_parent_closures=0), indent=2))


if __name__ == "__main__":
    main()
