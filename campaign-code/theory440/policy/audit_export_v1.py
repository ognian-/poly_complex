#!/usr/bin/env python3
"""Audit research-only policy claims and evidence pins; perform no promotion."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXPECTED = {
    "t435-k3-smooth-family": ("t435-k3-paper-family", "k3-cyclic-three-quotient"),
    "t435-octic-residual-class": ("t435-octic-paper-family", "octic-residual-and-curved-continuation"),
    "t435-separated-cylinder": ("t435-moving-paper-family", "octic-residual-and-curved-continuation"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def count(value, expected, label):
    require(type(value) is int and value == expected, label)


def pincheck(value, seen):
    if isinstance(value, dict):
        if {"path", "bytes", "sha256"} <= value.keys():
            path = (ROOT / value["path"]).resolve()
            require(path.is_relative_to(ROOT), "Pin outside repository")
            data = path.read_bytes()
            require(type(value["bytes"]) is int and len(data) == value["bytes"], "Pin byte mismatch: " + value["path"])
            require(hashlib.sha256(data).hexdigest() == value["sha256"], "Pin hash mismatch: " + value["path"])
            seen.add((value["path"], value["sha256"]))
        for item in value.values():
            pincheck(item, seen)
    elif isinstance(value, list):
        for item in value:
            pincheck(item, seen)


def audit(evaluation):
    require(evaluation["schema"] == "Theory440TrajectoryEvaluation-v1", "Evaluation schema")
    require(evaluation["status"] == "BOUNDED-RESEARCH-EXPORT-AND-NO-TRAINING-EVALUATION", "Evaluation scope")
    seen = set()
    pincheck(evaluation, seen)
    rows = [json.loads(line) for line in (ROOT / evaluation["research_export"]["path"]).read_text().splitlines()]
    require(len(rows) == 3 and {r["canonical_family"] for r in rows} == set(EXPECTED), "Three exact ancestral families required")
    require(len({r["conservative_lineage_group"] for r in rows}) == 2, "Two correlated lineage clusters required")
    for row in rows:
        pincheck(row, seen)
        require(row["schema"] == "AtlasTrajectoryResearchExport-v2", "Research schema")
        require((row["publication_family_alias"], row["conservative_lineage_group"]) == EXPECTED[row["canonical_family"]], "Family identity or correlation changed")
        count(row["automatic_promotions"], 0, "Row promotion")
        require(row["manual_root_adjudication"] is None and row["review_is_root_admission"] is False, "No implicit root admission")
        require(row["training_eligible"] is False and row["native_execution_trace"] is False, "Research receipts cannot enter training")
        require(row["model"] is None and row["residual_AST"] is None, "No fabricated model or residual AST")
        require(row["blindness"]["predictive_holdout"] is False and row["blindness"]["export_and_outcome_labels_retrospective"] is True, "Exposure accounting")
        construction = row["construction_record"]
        require(construction["kind"] == "compressed-research-receipt-collection", "Construction kind")
        require(construction["native_AST"] is None and construction["native_dependency_DAG"] is None and construction["captured_native_state_transition"] is False, "No fabricated native diagram")
        for action in construction["actions"]:
            require(action["native_AST"] is None and action["state_before_hash"] is None and action["state_after_hash"] is None, "Evidence pins are not native state hashes")
        for residual in row["residuals"]:
            require(residual["status"] == "pending" and residual["parent_closed"] is False, "Parent remains pending")
            require(bool(residual["remaining_operand"]) and bool(residual["next_test"]), "Substantive residual required")
    for key, expected in {"raw_research_family_records": 3, "canonical_family_records": 3, "conservative_lineage_groups": 2,
                          "independent_new_family_samples": 0, "holdout_eligible_samples": 0,
                          "effective_sample_size_for_learned_evaluation": 0, "captured_native_action_steps": 0,
                          "new_weights": 0, "native_additions": 0, "formal_kernel_claims": 0, "automatic_promotions": 0}.items():
        count(evaluation[key], expected, key)
    count(evaluation["research_action_receipts"], sum(len(r["construction_record"]["actions"]) for r in rows), "Research receipt count")
    for key in ["root_adjudicated", "canonical_dataset_installation", "training_run", "training_readiness_gate_opened", "return_conditioning", "reinforcement_training"]:
        require(evaluation[key] is False, key)
    for key in ["temporal_holdout", "whole_lineage_holdout"]:
        require(evaluation[key]["available"] is False and evaluation[key]["score"] is None, key)
    budget = evaluation["equal_checker_budget_comparison"]
    require(budget["status"] == "NOT-RUN" and all(budget[k] is None for k in ["learned_policy", "predeclared_shared_checker_budget", "learned_ranking_gain"]), "No fabricated learned comparison")
    require(all(value is None for value in evaluation["metrics"].values()), "No fabricated learned metrics")
    deferred = evaluation["deferred_commitments"]
    count(deferred["count"], 275, "Deferred count")
    count(deferred["execution_credit"], 0, "Deferred execution credit")
    count(deferred["training_labels_created"], 0, "Deferred training labels")
    require(evaluation["leakage_audit"]["feature_export_disabled"] is True and evaluation["leakage_audit"]["unknown_or_unexecuted_questions_are_negative_labels"] is False, "Leakage control")
    return {"schema": "Theory440TrajectoryResearchAudit-v1", "status": "PASS-SELF-AUDIT", "unique_pins_checked": len(seen),
            "family_records": 3, "lineage_clusters": 2, "research_action_receipts": evaluation["research_action_receipts"],
            "training_ready": False, "deferred_execution_credit": 0, "automatic_promotions": 0, "independent_review": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evaluation", required=True)
    args = parser.parse_args()
    print(json.dumps(audit(json.loads((ROOT / args.evaluation).read_text())), indent=2, sort_keys=True))
