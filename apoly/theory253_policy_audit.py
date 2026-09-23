#!/usr/bin/env python3
"""Read-only Theory253 trajectory-policy coverage and no-update audit.

This checks applicability of the frozen Theory236 action registry and the
Theory252 canonical-family export. It does not train, decode, probe, or promote.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODEL = Path("/home/ogi-agent/poly-ml/theory236/trajectory-policy-v1.json")
EXPECTED_MODEL_SHA256 = "27717ab2f645fef4dd9ef965e378c51bc0795230f7e6812660532e7824d6c2ca"


def read_json(name: str) -> dict:
    return json.loads((ROOT / name).read_text())


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sealed(record: dict) -> bool:
    body = dict(record)
    claimed = body.pop("digest", None)
    raw = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return claimed == hashlib.sha256(raw.encode("ascii")).hexdigest()


def audit() -> dict:
    prior = read_json("theory252-policy.json")
    trajectories_path = ROOT / prior["trajectory_path"]
    trajectories = [json.loads(line) for line in trajectories_path.read_text().splitlines()]
    freeze_path = ROOT / "theory253-prospective-freeze.json"
    freeze = read_json(freeze_path.name)
    preprobe = read_json("theory253-global-search-preprobe.json")
    historical = read_json("theory236-trajectories.json")
    model = json.loads(MODEL.read_text()) if MODEL.is_file() else None

    checks = {
        "prior_receipt_digest": sealed(prior),
        "prior_export_sha256": sha256(trajectories_path) == prior["trajectory_sha256"],
        "prior_families_unique": len({t["family"] for t in trajectories}) == len(trajectories) == 3,
        "prior_hostiles_grouped": all(t.get("hostile") for t in trajectories),
        "prior_no_model_or_promotion": not prior["policy_model_update"] and
            all(t["automatic_promotions"] == 0 and not t["model_used"] for t in trajectories),
        "freeze_precedes_probe": freeze["frozen_before_probe"] and
            preprobe["freeze_sha256"] == sha256(freeze_path),
        "preprobe_code_pinned": preprobe["code_sha256"] == sha256(ROOT / "apoly/theory253_search.py"),
        "preprobe_no_promotion": preprobe["automatic_promotions"] == 0,
        "historical_model_pinned": model is not None and sha256(MODEL) == EXPECTED_MODEL_SHA256 and
            model["train_theories"] == list(range(228, 235)),
    }
    if not all(checks.values()):
        raise AssertionError([name for name, passed in checks.items() if not passed])

    sources = {input_sort for rule in historical["rule_registry"] for input_sort in rule["inputs"]}
    targets = {rule["output"] for rule in historical["rule_registry"]}
    action_names = {rule["name"] for rule in historical["rule_registry"]}
    prior_actions = [action for row in trajectories for action in row["construction_ast"]]
    probe_by_id = {row["id"]: row for row in preprobe["questions"]}
    assert len(probe_by_id) == len(preprobe["questions"]) == len(freeze["questions"]) == 4
    questions = []
    for frozen in freeze["questions"]:
        probe = probe_by_id[frozen["id"]]
        exact_calls = sum(report["spent"].get("exact_checker_calls", 0) +
                          report["spent"].get("finite_checker_calls", 0)
                          for report in probe["reports"])
        generic = [row for row in probe["portfolio"]
                   if row.get("family") == "generic-missing-producer-question" and
                   "manually authored" in row.get("authority", "")]
        questions.append({
            "id": frozen["id"],
            "historical_source_exact": frozen["source_sort"] in sources,
            "historical_target_exact": frozen["target_sort"] in targets,
            "preprobe_candidates": probe["candidate_count"],
            "preprobe_portfolio": len(probe["portfolio"]),
            "authored_generic_templates": len(generic),
            "exact_checker_calls": exact_calls,
            "typed_executable_candidates": sum(row.get("authority") == "executable-typed"
                                               for row in probe["portfolio"]),
        })
    assert all(not row["historical_source_exact"] and not row["historical_target_exact"]
               and row["preprobe_candidates"] == row["preprobe_portfolio"] ==
               row["authored_generic_templates"] == 1
               and row["exact_checker_calls"] == row["typed_executable_candidates"] == 0
               for row in questions)

    return {
        "schema": "Theory253-policy-read-only-audit-v1",
        "sha256": {"theory252_trajectories": sha256(trajectories_path),
                   "theory253_freeze": sha256(freeze_path),
                   "theory253_preprobe": sha256(ROOT / "theory253-global-search-preprobe.json"),
                   "historical_model": sha256(MODEL)},
        "theory252": {"raw_records": len(trajectories),
                      "canonical_records": len({t["trajectory_id"] for t in trajectories}),
                      "independent_families": len({t["family"] for t in trajectories}),
                      "action_steps": sum(len(t["construction_ast"]) for t in trajectories),
                      "hostiles_embedded_in_families": sum(bool(t.get("hostile")) for t in trajectories)},
        "historical_registry_rules": len(historical["rule_registry"]),
        "theory252_historical_action_coverage": {
            "steps": len(prior_actions),
            "exact_name_matches": sum(action in action_names for action in prior_actions)},
        "questions": questions,
        "temporal_action_coverage": {"tested": len(questions), "exact_endpoint_pairs": sum(
            q["historical_source_exact"] and q["historical_target_exact"] for q in questions)},
        "equal_checker_budget": {"historical_model_applicable_exact_calls": 0,
                                 "symbolic_preprobe_exact_calls": sum(q["exact_checker_calls"] for q in questions),
                                 "useful_result_comparison": "not measurable"},
        "hostile_abstention": "not measured: no matched near-miss policy mutations or exact probes",
        "checks": checks,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, indent=2))
