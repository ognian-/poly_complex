#!/usr/bin/env python3
"""Seal complete actual question/proposal/retrieval evidence without any replay."""
from __future__ import annotations

import argparse
from pathlib import Path

from common import digest, pin, pointer, read, verify_pin, write

SCHEMA = "Theory366LosslessProspectivePortfolio-v1"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--portfolio", required=True)
    parser.add_argument("--receipt", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    root, out = args.root.resolve(), args.output.resolve()
    portfolio, receipt = read(root, args.portfolio), read(root, args.receipt)
    if receipt.get("schema") != SCHEMA + ":ExecutionReceipt" or receipt.get("status") != "PASS" or receipt["portfolio"] != pin(root, args.portfolio):
        raise ValueError("Complete actual frozen execution receipt required")
    rows = {r["request_id"]: r for r in portfolio["requests"]}
    contexts = read(root, portfolio["complete_retained_contexts"]["path"])
    if {r["request_id"] for r in receipt["requests"]} != set(rows) or len(receipt["requests"]) != len(rows):
        raise ValueError("Incomplete actual branch coverage")
    episodes = []
    for actual in receipt["requests"]:
        for key in ("raw", "query_receipt"):
            verify_pin(root, actual[key])
        raw = read(root, actual["raw"]["path"])
        qr = read(root, actual["query_receipt"]["path"])
        row = rows[actual["request_id"]]
        if raw["status"] != "PASS" or qr["status"] != "PASS" or raw["frozen_proposal"] != row or qr["raw"] != actual["raw"] or actual["frozen_proposal_sha256"] != digest(row):
            raise ValueError("Actual per-query branch/raw/receipt differs from frozen proposal")
        full = pointer(contexts, row["full_context"]["json_pointer"])
        if digest(full) != row["full_context"]["record_canonical_sha256"]:
            raise ValueError("Changed original full question/facet/test/action/route context")
        if raw["branch"] not in ("returned-full-portfolio", "bounded-literal-intent-rejection"):
            raise ValueError("Unexpected branch cannot satisfy coverage")
        if row["exact_original_parent_question"]:
            exact = raw["exact_original_context"]["rows"]
            if len(exact) != 1 or exact[0]["commitment_id"] != row["identity"] or exact[0]["question"] != row["query"]:
                raise ValueError("Exact original parent context missing from actual raw branch")
        episodes.append(dict(request_id=row["request_id"], full_context=row["full_context"],
            original_question_or_test_action=full, frozen_proposal=row, actual_source_branch=raw["branch"],
            actual_raw_ref=actual["raw"], actual_receipt_ref=actual["query_receipt"],
            proposal_authority="advisory mechanism metadata; no inferred input or mathematical promotion",
            receiver_local_probe_status="Not supplied by retrieval; must be separately authored and root-adjudicated",
            feedback_boundary="Returned candidates and hard literal-intent rejection retain their exact Source budget and guards; neither proves a construction or no-path",
            full_parent_closed=False, native_checker_calls=0, automatic_promotions=0))
    if not out.is_relative_to(root / "campaign-code/theory366/discovery-prep"):
        raise ValueError("Theory366 discovery seal owns only its own subtree")
    trace = write(root, out, "question-proposal-probe-feedback-v1.json.gz", dict(schema=SCHEMA + ":FullProspectiveRetrievalEpisodes",
        episodes=episodes, actual_execution=pin(root, args.receipt), complete_contexts=portfolio["complete_retained_contexts"],
        native_checker_calls=0, automatic_promotions=0), compressed=True)
    coverage = dict(schema=SCHEMA + ":ExecutionCoverage", status="PASS", counts=portfolio["counts"],
        portfolio=pin(root, args.portfolio), execution_receipt=pin(root, args.receipt), full_trace=trace,
        complete_actual_queries=len(episodes), exact_original_parent_queries=receipt["exact_original_parent_count"],
        returned_full_portfolios=receipt["full_source_portfolios"], bounded_literal_rejections=receipt["bounded_literal_rejections"],
        all_frozen_branch_records_present=True, all_original_question_test_action_variant_contexts_retained=True,
        source_verification_executed=False, receiver_local_probe_and_manual_adjudication_complete=False,
        mathematical_completion_claimed=False, native_checker_calls=0, automatic_promotions=0)
    print(write(root, out, "execution-coverage-v1.json", coverage), flush=True)


if __name__ == "__main__":
    main()
