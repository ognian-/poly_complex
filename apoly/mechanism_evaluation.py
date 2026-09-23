#!/usr/bin/env python3
"""Leakage-aware, actual-spend accounting for mechanism-search ablations.

This module evaluates *useful reviewer actions*, not candidate volume. It
cannot infer mathematical usefulness from a score: adjudication events are
explicit receiver-local judgments with evidence and authority boundaries.
"""
from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import subprocess

from mechanism_discovery import digest


ARMS = ("A-memory-reading", "B-reviewed-mechanisms",
        "C-abductive-partials", "D-probe-feedback")
USEFUL_OUTCOMES = {"validated-bridge", "conditional-reduction", "scoped-separator",
                   "actionable-question", "exact-counterexample"}
REVIEW_OUTCOMES = USEFUL_OUTCOMES | {"known-calibration", "analogy-only",
                                     "guard-rejected", "bounded-no-path", "not-reviewed"}


def file_sha256(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def freeze_inputs(root: Path, *, baseline_commit: str, atlas_manifest: str,
                  grammar_manifest: str, question_path: str,
                  reviewer_instructions: str, code_paths: list[str],
                  allowed_sources: list[dict]) -> dict:
    """Create a first-origin input identity before the outcome is known."""
    all_paths = [atlas_manifest, grammar_manifest, question_path,
                 reviewer_instructions, *code_paths]
    hashes = {}
    for relative in all_paths:
        path = root / relative
        if not path.is_file():
            raise ValueError(f"frozen input absent: {relative}")
        hashes[relative] = file_sha256(path)
    for source in allowed_sources:
        if not source.get("path") or not source.get("sha256"):
            raise ValueError("source access needs a path and SHA-256")
        if file_sha256(root / source["path"]) != source["sha256"]:
            raise ValueError("allowed source pin disagrees with bytes")
    frozen = {"baseline_commit": baseline_commit,
              "atlas_manifest": atlas_manifest, "grammar_manifest": grammar_manifest,
              "question_path": question_path,
              "reviewer_instructions": reviewer_instructions,
              "code_paths": code_paths, "input_sha256": hashes,
              "allowed_sources": allowed_sources,
              "automatic_promotions": 0}
    frozen["digest"] = digest(frozen)
    return frozen


def verify_freeze(root: Path, frozen: dict) -> None:
    check = deepcopy(frozen)
    checksum = check.pop("digest", None)
    if checksum != digest(check):
        raise ValueError("freeze metadata digest changed")
    for path, expected in frozen["input_sha256"].items():
        if file_sha256(root / path) != expected:
            raise ValueError(f"frozen input changed: {path}")
    for source in frozen["allowed_sources"]:
        if file_sha256(root / source["path"]) != source["sha256"]:
            raise ValueError(f"allowed source changed: {source['path']}")


def historical_source_visible(root: Path, commit: str, path: str,
                              *, expected_anchor: str | None = None) -> dict:
    """Check the actual old git tree, not a present-day filename guess."""
    if not commit or path.startswith("/") or ".." in Path(path).parts:
        raise ValueError("invalid historical source address")
    result = subprocess.run(["git", "show", f"{commit}:{path}"], cwd=root,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            check=False)
    if result.returncode:
        return {"path": path, "commit": commit, "visible": False,
                "reason": "absent-at-cutoff"}
    raw = result.stdout
    text = raw.decode("utf-8", errors="replace")
    return {"path": path, "commit": commit, "visible": True,
            "sha256": sha256(raw).hexdigest(),
            "anchor_present": expected_anchor in text if expected_anchor else None,
            "authority": "historical debugging input only; not first-origin evidence"}


def blind_review_card(question: dict, candidate: dict) -> dict:
    """Hide arm, score and rank while retaining the mathematical test."""
    forbidden = {"arm", "score", "rank", "future_label", "expected_answer"}
    if forbidden & candidate.keys():
        candidate = {key: value for key, value in candidate.items() if key not in forbidden}
    card = {"card_id": digest((question["id"], candidate["id"]))[:20],
            "question_id": question["id"],
            "obstacle_scope": question["question"],
            "move": candidate.get("move"),
            "source_target_match": candidate.get("matched_relations", []),
            "novelty_to_question": candidate.get("novelty_to_question", "requires review"),
            "hard_mismatch_or_guard_debt": {
                "guard": candidate.get("guard_debt", []),
                "type": candidate.get("type_debt", []),
                "missing": candidate.get("missing_roles", [])},
            "cheapest_decisive_test": candidate.get("cheapest_test"),
            "if_positive": candidate.get("if_positive", "narrow receiver-local obligation"),
            "if_negative": candidate.get("if_negative", "record bounded separator/reopen trigger"),
            "mechanism_family": candidate.get("family"),
            "first_origin": candidate.get("first_origin", "not certified")}
    return card


def spend_summary(events: list[dict], *, allowed_sources: dict[str, str],
                  caps: dict) -> dict:
    """Use measured actual spend; equal caps never stand in for equal use."""
    kinds = {"source-read", "checker", "manual-review"}
    totals = {"source_files": set(), "source_bytes": 0, "source_seconds": 0.0,
              "checker_calls": 0, "checker_wall_seconds": 0.0,
              "manual_slots": 0, "manual_seconds": 0.0}
    for event in events:
        kind = event.get("kind")
        if kind not in kinds or not event.get("id"):
            raise ValueError("invalid spend event")
        seconds = event.get("actual_seconds")
        if not isinstance(seconds, (int, float)) or seconds < 0:
            raise ValueError("actual seconds required, not a quota estimate")
        if kind == "source-read":
            path = event.get("path")
            if allowed_sources.get(path) != event.get("sha256"):
                raise ValueError("source outside equal frozen access pool")
            if not event.get("line_range") or event.get("bytes_read", -1) < 0:
                raise ValueError("source read needs range and bytes")
            totals["source_files"].add(path)
            totals["source_bytes"] += event["bytes_read"]
            totals["source_seconds"] += seconds
        elif kind == "checker":
            if not event.get("checker_id") or not event.get("input_digest"):
                raise ValueError("checker call lacks identity/input")
            totals["checker_calls"] += 1
            totals["checker_wall_seconds"] += seconds
        else:
            if not event.get("reviewer") or not event.get("card_id"):
                raise ValueError("manual review needs reviewer and card")
            totals["manual_slots"] += 1
            totals["manual_seconds"] += seconds
    totals["source_files"] = len(totals["source_files"])
    for key in ("source_files", "checker_calls", "manual_slots"):
        if totals[key] > caps[key]:
            raise ValueError(f"actual spend exceeds equal cap: {key}")
    return totals


def evaluate_arms(cases: list[dict], runs: list[dict], *,
                  frozen_access: dict[str, str]) -> dict:
    by_case = defaultdict(dict)
    for run in runs:
        case_id, arm = run.get("case_id"), run.get("arm")
        if arm not in ARMS or arm in by_case[case_id]:
            raise ValueError("invalid/duplicate arm")
        by_case[case_id][arm] = run
    summaries = []
    for case in cases:
        case_id = case["id"]
        arms = by_case[case_id]
        if set(arms) != set(ARMS):
            raise ValueError(f"not all arms ran on {case_id}")
        budgets = [arms[arm]["caps"] for arm in ARMS]
        if any(budget != budgets[0] for budget in budgets[1:]):
            raise ValueError("arms had unequal ceilings")
        per_arm = {}
        for arm in ARMS:
            run = arms[arm]
            if run.get("allowed_sources") != frozen_access:
                raise ValueError("arms had unequal source access")
            outcomes = run.get("reviews", [])
            if any(row.get("outcome") not in REVIEW_OUTCOMES or
                   not row.get("evidence") or not row.get("family")
                   for row in outcomes):
                raise ValueError("review lacks typed outcome/evidence/family")
            cost = spend_summary(run.get("spend_events", []),
                                 allowed_sources=frozen_access, caps=run["caps"])
            useful = [row for row in outcomes if row["outcome"] in USEFUL_OUTCOMES]
            first_origin = [row for row in useful if row.get("first_origin") is True and
                            case.get("kind") == "prospective"]
            per_arm[arm] = {"actual_spend": cost,
                            "reviewed_families": len({row["family"] for row in outcomes}),
                            "useful_families": len({row["family"] for row in useful}),
                            "first_origin_useful_families": len({row["family"] for row in first_origin}),
                            "reviews": outcomes,
                            "candidate_count_diagnostic_only": run.get("candidate_count", 0)}
        actuals = [per_arm[arm]["actual_spend"] for arm in ARMS]
        equal_actual = all(actual == actuals[0] for actual in actuals[1:])
        summaries.append({"case_id": case_id, "kind": case["kind"],
                          "equal_caps_and_source_access": True,
                          "equal_actual_spend": equal_actual,
                          "arms": per_arm,
                          "interpretation": ("matched-actual-cost case comparison" if equal_actual
                                             else "equal-ceiling comparison only; normalize or abstain from efficacy claim")})
    return {"schema": "MechanismSearchBaseline-v1", "cases": summaries,
            "aggregate_efficacy_claim_allowed": len(cases) >= 10 and all(
                row["equal_actual_spend"] and row["kind"] == "prospective"
                for row in summaries),
            "authority": "receiver-local review accounting; no automatic promotion",
            "automatic_promotions": 0}
