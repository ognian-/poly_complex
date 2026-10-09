#!/usr/bin/env python3
"""Summarize actual retrieval branches; counts are not mathematical success."""
import argparse
from hashlib import sha256
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent


def pin(path):
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), sha256=sha256(data).hexdigest(), bytes=len(data))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True)
    parser.add_argument("--complete", action="store_true")
    args = parser.parse_args()
    original_path = OWN / "prospective-portfolio-v1.json"
    portfolio = json.loads(original_path.read_text())
    rows = []
    missing = []
    for proposal in portfolio["requests"]:
        suffix = proposal["anticipated_trace_suffix"]
        found = [OWN / "runs" / run / suffix for run in ("prospective-v1", "prospective-continuation-v1")]
        found = [p for p in found if p.exists()]
        assert len(found) <= 1, "Successful request replayed"
        if not found:
            missing.append(proposal["request_id"])
            continue
        path = found[0]
        raw = json.loads(gzip.decompress(path.read_bytes()))
        assert raw["frozen_proposal"] == proposal
        query = raw["actual_query"]
        assert query["question"] == proposal["query"] and query["automatic_promotions"] == 0
        libraries = []
        for library in query["literature_candidates"]["libraries"]:
            cards = library["mechanisms"]["matches"]
            papers = library["paper_leads"]["matches"]
            libraries.append(dict(library=library["library"],
                mechanisms=[{k: c[k] for k in ("mechanism_id", "paper_id", "operation", "inputs", "outputs", "guards", "cheap_test", "anchors", "proof_status", "lexical_match") if k in c} for c in cards],
                paper_leads=[{k: c[k] for k in ("paper_id", "title", "reading_status", "source_dir", "mechanism_ids", "retrieval_score") if k in c} for c in papers],
                native_checker_calls=library["mechanisms"]["native_checker_calls"],
                advisory_source_authority_unchanged=True))
        rows.append(dict(request_id=proposal["request_id"], kind=proposal["kind"],
            target_parent_ids=proposal["target_parent_ids"], query=proposal["query"], raw=pin(path),
            metadata_top=[dict(id=c["id"], collection=c["collection"], text=c["text"], shared_terms=c["shared_terms"], source=c["source"]) for c in query["metadata"]["portfolio"]],
            reviewed_top=[dict(id=c["id"], text=c["text"], shared_terms=c["shared_terms"], source=c["source"]) for c in query["reviewed_roles"]["portfolio"]],
            source_libraries=libraries,
            original_slot_branch=query["literature_candidates"]["original_slots"],
            actual_arm_bounds=query["literature_candidates"]["bounds"],
            manual_binding_status=query["current_manual_receiver_bindings"]["status"],
            manual_binding_declared_intent=query["current_manual_receiver_bindings"]["declared_intent"],
            metadata_or_source_match_is_receiver_local_evidence=False,
            native_checker_calls=0, automatic_promotions=0))
    negative = OWN / "intent-guard-negative-v1.json"
    if args.complete:
        assert missing == ["parent.376-object-retained-transition"]
        assert len(rows) == 124
        assert negative.exists()
        assert json.loads((OWN / "runs/prospective-continuation-v1/receipt.json").read_text())["status"] == "PASS"
    output = {
        "schema": "Theory362ActualDiscoveryBranchSummary-v1",
        "authority": "Advisory exact summary of public current Source query branches; no paper theorem was re-proved, receiver map supplied or mathematical claim promoted.",
        "complete_fixed_portfolio_attempted": args.complete,
        "original_complete_portfolio": pin(original_path),
        "complete_contexts": portfolio["complete_retained_contexts"],
        "successful_query_count": len(rows),
        "missing_positive_requests": missing,
        "actual_guard_negative": pin(negative) if negative.exists() else None,
        "requests": rows,
        "observed_request_shape_feedback": [
            "Original-slot retrieval requires all casefolded literal shlex substrings and retains punctuation/stopwords. Sentence-arm abstention is bounded request evidence, not missing-paper evidence.",
            "Explicit input/output/interface declarations are syntactic. The English words output tracks declare output_sort=tracks and correctly reject at the public Source boundary.",
            "Metadata overlap on zero/two does not identify a characteristic-zero geometric receiver. Full fields and guards in retained contexts remain mandatory.",
            "Selected source cards/paper leads remain reading candidates; conditional probability, heat domains, coefficient and target hypotheses require exact receiver-local investigation.",
        ],
        "automatic_promotions": 0, "native_checker_calls": 0,
        "companion_receipts_are_independent_training_examples": False,
        "candidate_count_or_confidence_is_success": False,
        "postchange_current_pass_claimed": False,
        "full_parent_closures": 0,
    }
    target = ROOT / args.output
    assert not target.exists(), "Append-only summary exists"
    target.write_text(json.dumps(output, sort_keys=True, indent=2) + "\n")
    print(json.dumps(dict(summary=pin(target), successful_queries=len(rows), missing_positive_requests=missing), indent=2))


if __name__ == "__main__":
    main()
