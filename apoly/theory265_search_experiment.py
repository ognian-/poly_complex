"""Frozen-question translation, typed execution, and disclosed feedback.

Emits JSON to stdout only. Install artifacts with apply_patch. The executor
never calls a raw receiver in place of a question translation/search route.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import platform

from theory261_search import digest
from theory265_search import engine, implementation_pins


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "1bbe7a5a9f235593af666d335a37d8cd8a33eabe"
QUESTION_PINS = {
    "theory265-independent-questions.json": "33cf51790d486d677a11948b8d5316f9223544e021bf566d0f220815a49d987e",
    "theory265-independent-questions-key.json": "12defc8bdbe635b613d6319e885e585604f8886ac80393b38f7c43c4768302f1",
}
SORTS = {"linear-coinvariant-detector": "MonodromyDetectorInput",
         "solid-denominator-family": "DenominatorFamilyInput",
         "semistable-surface": "SemistableSurfaceInput",
         "stable-ac-introduction": "NormalClosureIntroduction",
         "linear-cokernel-producer": "LinearCokernelInput"}
PLANNING = {"max_steps": 4, "max_nodes": 16, "max_candidates": 4}


def file_sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def load(path):
    return json.loads((ROOT / path).read_text())


def verify_pins(pins):
    for path, expected in pins.items():
        if file_sha(path) != expected:
            raise ValueError("frozen dependency changed: " + path)


def given_for(question):
    """Only assign declared native sorts; never repair or invent operands."""
    given = []
    for name, value in question["operands"].items():
        if question["lane"] == "statistical-coinput":
            sort = "ParameterTangent" if "columns" in value else "PositiveFeatureMeasure"
        else:
            sort = SORTS[question["lane"]]
        given.append({"id": name, "type": sort, "value": deepcopy(value)})
    return given


def execute_question(question):
    runner = engine(given_for(question))
    translation = runner.translate(question["question"])
    execution = None
    if translation["status"] == "bound":
        execution = runner.search(translation["goal"],
            reviewer="Theory265 disclosed computation; main adjudication boundary retained",
            evidence="Frozen request " + question["id"],
            checker_budget=question["checker_budget"], **PLANNING)
    # Full engine evidence is retained; nothing becomes a guard failure merely
    # because the implementation raised an unexpected exception.
    return {"id": question["id"], "family_id": question["family_id"],
            "lane": question["lane"], "question": question["question"],
            "given": given_for(question), "translation": translation,
            "execution": execution,
            "status": execution["status"] if execution else translation["status"],
            "checker_calls": execution["checker_calls"] if execution else 0,
            "checker_budget": question["checker_budget"]}


def compare(row, key):
    execution = row["execution"]
    value = execution["result"] if execution else None
    events = execution["events"] if execution else []
    checks = []
    def check(name, condition):
        checks.append({"check": name, "passed": bool(condition)})
    outcome = key["outcome"]
    if outcome.startswith("success"):
        check("typed target constructed", row["status"] == "constructed")
        if value is None:
            return checks
    if outcome == "guard-rejection":
        check("no target certificate", row["status"] == "no-certificate")
        check("actual rejected native event", bool(events) and events[-1]["result"]["status"] == "rejected")
        expected_reason = {"I265-03": "parameter chart carrier or support order differs",
                           "I265-07": "detector does not annihilate the monodromy image",
                           "I265-12": "false free-group normal-closure witness"}[row["id"]]
        check("the intended mathematical guard", bool(events)
              and events[-1]["result"]["value"].get("reason") == expected_reason)
    elif outcome == "bounded-partial":
        check("budget stop", row["status"] == "budget-stop")
        check("exactly one checker", row["checker_calls"] == 1)
        check("statistic retained without checked target", execution is not None
              and execution["certificate"] is None and len(execution["partial_constructions"]) == 1
              and events[0]["step"]["rule"] == "sufficient-statistic")
    elif outcome == "unsupported-missing-input":
        check("unresolved named chart", row["status"] == "unresolved-input"
              and "c_absent" in row["translation"].get("reason", ""))
        check("no execution or fabricated operand", execution is None and row["checker_calls"] == 0)
    elif row["id"] == "I265-01":
        statistic = events[0]["result"]["value"]
        groups = {}
        for i, label in enumerate(statistic["labels"]):
            groups.setdefault(label, []).append(i)
        check("partition up to label renaming", list(groups.values()) == key["partition"])
        check("restricted full Fisher", value["full_restricted"] == key["restricted_full"])
        check("restricted loss", value["loss_restricted"] == key["restricted_loss"])
        check("ambient rank retained", value["ambient_loss_rank"] == key["ambient_loss_rank"])
        check("two separate checked nodes", [e["step"]["rule"] for e in events]
              == ["sufficient-statistic", "restricted-fisher"])
    elif row["id"] in ("I265-05", "I265-06"):
        check("exact detected vector", value["detected"] == key["detected"])
        check("coinvariant flag", value["nonzero_coinvariant"] == key["nonzero_coinvariant"])
        check("generic linear authority", "regulator origin not inferred" in value["authority"])
        if row["id"] == "I265-06":
            check("zero remains inconclusive", "inconclusive" in value["zero_means"])
    elif row["id"] in ("I265-08", "I265-09"):
        check("three denominator quantifiers", value["classification"] == key["classification"])
    elif row["id"] == "I265-10":
        for name in ("f_vector", "boundary_ranks", "betti"):
            check(name, value["dual_complex"][name] == key[name])
        check("unit-scaled boundary", value["boundary_push_coefficient"] == key["boundary_push_coefficient"])
        check("nonzero branch detector", value["monodromy"]["detector"]["nonzero_coinvariant"])
        check("signed branch increment", value["monodromy"]["detector"]["detected"][1]
              == key["detected_coefficient_at_odd_tensor_index1"])
        check("geometric nonclaims retained", value["decomposable"] and not value["octic_join_constructed"])
    elif row["id"] == "I265-11":
        check("AC endpoint", value["target"] == key["target"])
        check("AC atomic expansion length", value["atomic_length"] == key["atomic_length"])
    return checks


def compact_execution(row):
    """Deduplicate shared pins only; retain registry, AST, event and residual data."""
    out = deepcopy(row)
    if out["execution"]:
        plan = out["execution"]["plan"]
        pins = plan.pop("source_pins")
        plan["source_pins_reference"] = {"field": "environment.source_pins", "digest": digest(pins)}
    return out


def restore_plan(plan, source_pins):
    """Losslessly restore the engine packet, retaining its original digest."""
    restored = deepcopy(plan)
    reference = restored.pop("source_pins_reference")
    if reference != {"field": "environment.source_pins", "digest": digest(source_pins)}:
        raise ValueError("shared source-pin reference mismatch")
    restored["source_pins"] = deepcopy(source_pins)
    if digest({k: v for k, v in restored.items() if k != "digest"}) != restored["digest"]:
        raise ValueError("restored native plan digest mismatch")
    return restored


def canonical_ast(value, aliases):
    if type(value) is dict:
        if set(value) == {"object"}:
            return {"object": aliases[value["object"]]}
        return {k: canonical_ast(v, aliases) for k, v in value.items()}
    if type(value) is list:
        return [canonical_ast(v, aliases) for v in value]
    return value


def trajectory(row, environment_digest, origin):
    ex = row["execution"]
    aliases = {given["id"]: "input:"+str(i) for i, given in enumerate(row["given"])}
    initial = {"objects": [{"type": g["type"], "value": g["value"]} for g in row["given"]],
               "goal": canonical_ast(row["translation"].get("goal"), aliases),
               "checker_budget": row["checker_budget"]}
    actions, prefix = [], []
    for event in ex["events"] if ex else []:
        before = digest({"initial": initial, "event_prefix": prefix})
        prefix.append(event["result_hash"])
        actions.append({"rule": event["step"]["rule"], "native_step_id": event["step"]["id"],
                        "native_input_addresses": event["step"]["inputs"],
                        "state_before": before, "state_after": digest({"initial": initial, "event_prefix": prefix}),
                        "input_hashes": event["input_hashes"], "result_hash": event["result_hash"],
                        "status": event["result"]["status"], "result": event["result"]["value"]})
    terminal = ("useful-partial" if row["id"] in ("I265-02", "I265-06") else
                "validated" if row["status"] == "constructed" else
                "invalid" if row["status"] == "no-certificate" else "not-explored")
    return {"schema": "AtlasTrajectory-Theory265-v1", "id": row["id"],
            "family_id": row["family_id"], "origin_class": origin,
            "environment_digest": environment_digest, "initial_state": initial,
            "initial_state_hash": digest(initial), "canonical_construction_ast": initial["goal"],
            "actions": actions, "terminal_class": terminal, "native_status": row["status"],
            "residuals": {"translation": row["translation"] if not ex else None,
                          "attempts": ex["attempts"] if ex else [],
                          "planning": ex["planning_residuals"] if ex else []},
            "authority_before": "supplied typed operands, not proved by labels",
            "authority_after": "native bounded checks; mathematical promotion remains manual",
            "automatic_promotions": 0}


def build():
    verify_pins(QUESTION_PINS)
    question_packet = load("theory265-independent-questions.json")
    questions = question_packet["questions"]
    keys = {k["id"]: k for k in load("theory265-independent-questions-key.json")["expected"]}
    source_pins = implementation_pins()
    baseline = load("theory265-blind-halo.json")["baseline"]
    environment = {"baseline_commit": BASELINE, "source_pins": source_pins,
        "source_pin_scope": "static local Python import closure; no arbitrary dynamic-import or external runtime pin claim",
        "python_version": platform.python_version(), "question_pins": QUESTION_PINS,
        "evaluator_pins": {p: file_sha(p) for p in
            ("apoly/theory265_search_experiment.py", "tests/test_theory265_search.py")},
        "atlas_grammar_benchmark_baseline": baseline,
        "coordinate_baseline": {"path": "theory264-coordinate-delta.json",
            "file_sha256": file_sha("theory264-coordinate-delta.json"),
            "semantic_digest": load("theory264-coordinate-delta.json")["digest"]},
        "visible_search_slice": "supplied raw objects and reviewed native interfaces; no atlas records cast as operands",
        "planning_budgets": PLANNING}
    rows = [execute_question(q) for q in questions]
    for row in rows:
        row["key_checks"] = compare(row, keys[row["id"]])
        if not all(c["passed"] for c in row["key_checks"]):
            raise AssertionError("frozen key mismatch: " + json.dumps(row))
        if row["execution"] and row["execution"]["plan"]["source_pins"] != source_pins:
            raise ValueError("execution pin sets disagree")
    byid = {r["id"]: r for r in rows}
    replay = []
    for q in questions:
        if q["id"] in ("I265-01", "I265-02", "I265-06"):
            again = execute_question(q)
            original = {k: v for k, v in byid[q["id"]].items() if k != "key_checks"}
            if again != original:
                raise AssertionError("deterministic replay changed: " + q["id"])
            replay.append({"id": q["id"], "exact_equal": True, "checker_calls": again["checker_calls"],
                           "execution_digest": digest(again)})
    budget_feedback = deepcopy(questions[1])
    budget_feedback.update(id="F265-budget-reopen", checker_budget=2)
    incomplete = next(q for q in questions if q["id"] == "I265-06")
    old = incomplete["operands"]["det_inconclusive"]
    detector_feedback = {"id": "F265-complete-detector", "family_id": incomplete["family_id"],
        "lane": "linear-cokernel-producer", "question": "Construct a detector for cokernel_repair",
        "checker_budget": 2, "operands": {"cokernel_repair": {"matrix": old["matrix"], "vector": old["vector"]}}}
    feedback = [execute_question(q) for q in (budget_feedback, detector_feedback)]
    if feedback[0]["status"] != "constructed" or feedback[0]["checker_calls"] != 2:
        raise AssertionError("budget feedback did not construct its two-step target")
    repaired = feedback[1]["execution"]["result"]
    if feedback[1]["status"] != "constructed" or repaired["detected"] != ["0", "7"]:
        raise AssertionError("complete detector feedback failed")
    verify_pins(source_pins)
    counts = dict(Counter(r["status"] for r in rows))
    primary_calls = sum(r["checker_calls"] for r in rows)
    replay_calls = sum(r["checker_calls"] for r in replay)
    feedback_calls = sum(r["checker_calls"] for r in feedback)
    search = {"schema": "Theory265-native-question-evaluation-v1", "environment": environment,
        "environment_digest": digest(environment), "exposure": {
            "original_freeze": question_packet["exposure"], "search_implementation_read_for_this_evaluation": True,
            "expected_key_exposed": True, "no_blind_or_unchanged_code_holdout_claim": True,
            "post_question_changes": ["generic detector authority clarification", "complete-annihilator producer addition", "static import-closure pinning"],
            "feedback_after_original_key": True},
        "strategy": "deterministic reviewed-template baseline through question translation and exact typed execution",
        "rows": [compact_execution(r) for r in rows], "status_counts": counts,
        "all_frozen_key_checks_pass": True, "deterministic_replay": replay,
        "key_check_scope": "target fields, preserved intermediate partition, exact intended rejection reasons, and budget/name outcomes; explanatory theorem-proof fields are not themselves executable tests",
        "feedback": [{"from_question": original, "change": change, "execution": compact_execution(row),
            "new_exposure": "explicit post-key intervention; original outcome preserved", "automatic_promotions": 0}
            for original, change, row in zip(("I265-02", "I265-06"),
                ("Increase checker budget1 to2; fresh execution, no free prefix reuse",
                 "Change question to construct a complete left annihilator, then check it"), feedback)],
        "cost": {"primary_checker_calls": primary_calls, "deterministic_replay_checker_calls": replay_calls,
                 "feedback_checker_calls": feedback_calls, "total_checker_calls": primary_calls+replay_calls+feedback_calls,
                 "calls_are_not_equal_CPU_work": True}, "automatic_promotions": 0,
        "main_mathematical_adjudication_boundary": "native results do not mutate atlas/grammar or prove source-scoped geometry by themselves"}
    all_rows = rows + feedback
    policy = {"schema": "Theory265-verifier-constrained-policy-v1",
        "environment": environment, "environment_digest": digest(environment),
        "source_search_receipt_canonical_digest": digest(search),
        "minimum_lane_action": "version-pinned trajectory export, symbolic baseline and exact feedback evaluation",
        "primary_status_counts": counts, "cost": search["cost"],
        "raw_primary_requests": 12, "post_key_feedback_requests": 2,
        "canonical_episode_records": 14, "declared_mathematical_families": 11,
        "family_grouping": {f: [r["id"] for r in all_rows if r["family_id"] == f]
                            for f in sorted({r["family_id"] for r in all_rows})},
        "effective_independent_samples": "not estimated; eleven instance labels remain correlated across five receiver lineages and disclosed implementation/source exposure",
        "canonicalization": "object aliases normalized and JSON order canonicalized; unique linear template paths have no competing certified commuting orders; no universal alpha/coherence canonicalizer claimed",
        "trajectories": [trajectory(r, digest(environment), "post-key-feedback" if r in feedback else "frozen-instance-exposed") for r in all_rows],
        "baseline": {"arms": 1, "strategy": search["strategy"],
                     "equal_checker_budget_comparison": "same-budget deterministic replay only; no competing learned ranking arm or improvement claim"},
        "guard_retention": {"hostile_cases": ["I265-03", "I265-07", "I265-12"], "native_rejections": 3,
                            "missing_input_abstention": "I265-04", "inconclusive_detection_retained": "I265-06"},
        "holdouts": {"temporal": "none defensible; key exposure and post-question code additions disclosed",
                     "whole_lineage": "none; instances use reviewed existing mathematical families"},
        "training": {"model_training": False, "new_weights": False, "supervised_ready": False,
                     "return_conditioned_ready": False, "RL_ready": False, "model_features_exported": False,
                     "reason": "small correlated exposed suite; no learned-policy holdout gain or calibrated budget advantage"},
        "reopening": ["new whole-lineage raw-input tasks", "prospective temporal freeze before implementation and key exposure",
                      "equal-checker-budget competing proposal policy with unchanged hostile retention"],
        "automatic_promotions": 0}
    return search, policy


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact", choices=("search", "policy", "summary"), default="summary")
    args = parser.parse_args()
    search, policy = build()
    selected = search if args.artifact == "search" else policy if args.artifact == "policy" else {
        "counts": search["status_counts"], "cost": search["cost"],
        "all_frozen_key_checks_pass": search["all_frozen_key_checks_pass"],
        "feedback_statuses": [r["execution"]["status"] for r in search["feedback"]],
        "source_pin_count": len(search["environment"]["source_pins"])}
    print(json.dumps(selected, indent=2, sort_keys=True))
