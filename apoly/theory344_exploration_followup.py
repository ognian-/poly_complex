"""Frozen source-role channels, typed partials and actual feedback on343."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import json
import subprocess
from theory344_exploration import ROOT, DECK, ARMS, emit, file_digest, load_deck, request, flatten, timestamp

SPEC = "theory344-exploration-followup-spec.json"


def passage(path, start, end, baseline):
    raw = (ROOT / path).read_bytes()
    old = subprocess.run(["git", "show", baseline + ":" + path], cwd=ROOT,
                         capture_output=True, check=True).stdout
    if raw != old:
        raise ValueError("source is not baseline-identical: " + path)
    lines = raw.decode().splitlines(keepends=True)
    if not 1 <= start <= end <= len(lines):
        raise ValueError("invalid source passage: " + path)
    return {"path": path, "start": start, "end": end,
            "sha256": file_digest(path), "baseline_identical": True,
            "exact_passage": "".join(lines[start - 1:end])}


def prepare():
    from theory245_sketch_v3 import Seed, Rule, Chart, port
    deck = load_deck()
    spec = json.loads((ROOT / SPEC).read_text())
    prior = spec["initial_results"]
    if file_digest(prior["path"]) != prior["sha256"]:
        raise ValueError("initial results changed")
    initial = json.loads((ROOT / prior["path"]).read_text())
    questions = {q["id"]: q for q in deck["questions"]}
    queries = {q["id"]: q for q in initial["queries"]}
    seeds = {seed["id"]: seed for seed in deck["seed_ports"]}
    charts, reviews = [], []
    for gate in spec["inspections"]:
        q = gate["question"]
        displayed = queries[q]["arms"][ARMS[0]]["displayed"]
        allowed = {row["card"]["id"] for row in displayed}
        if not set(gate["role_ids"]) <= allowed or len(gate["role_ids"]) > 2:
            raise ValueError("source-role inspection exceeds frozen visible/budgeted cards")
        if gate["role_channels"]:
            if len(set(gate["role_families"])) < 2:
                raise ValueError("companion declarations are not distinct families")
            charts.append({"arm": ARMS[0], "question": q,
                           "request": request(deck, questions[q], "role-hop2", gate["role_channels"])})
        generic = queries[q]["arms"][ARMS[1]]["displayed"][:2]
        generic_ids = [row["card"]["id"] for row in generic]
        if len(generic_ids) == 2:
            charts.append({"arm": ARMS[1], "question": q,
                           "request": request(deck, questions[q], "generic-unattested-hop2",
                                              [[rid] for rid in generic_ids])})
        # Exact returned declarations are independently retained for every charged inspection.
        reviews.append({**gate, "role_exact_records": [initial["exact_returned_payloads"][rid]
                                                       for rid in gate["role_ids"]],
                        "generic_ids": generic_ids,
                        "generic_exact_records": [initial["exact_returned_payloads"][rid]
                                                  for rid in generic_ids],
                        "generic_role_status": "lexically retrieved;no native-role attestation",
                        "inspection_spend_each_arm": 2,
                        "authority": "advisory source declaration;not proof or runtime binding"})
    passages = [{**source, **passage(source["path"], source["start"], source["end"],
                                    deck["baseline_commit"])} for source in spec["primary_passages"]]
    jobs = []
    for recipe in spec["sketches"]:
        seed = seeds[recipe["seed"]]
        axes = {"coefficient": seed["coefficient"], "branch": seed["branch"],
                "obj": seed["object_context"], "root": "none"}
        entered = port(seed["sort"], realization=seed["realization"], **axes)
        produced = port(recipe["output_sort"], realization="unexecuted-native-plan", **axes)
        target_axes = {**axes, "obj": "original-" + recipe["question"] + "-question"}
        missing = tuple(port(sort, realization="native", **target_axes)
                        for sort in recipe["missing_ports"])
        target = port("GuardedCrossLineageTestPlan", realization="research-recipe", **target_axes)
        literal = Seed(seed["id"], entered, seed["path"], "supplied-literal-unexecuted",
                       {"sha256": deck["pins"][seed["path"]], "object_id": seed["object_id"]})
        native = Rule(recipe["interface"], (entered,), produced,
                      "reviewed-native-interface-unexecuted", "theory343-mechanism-contracts.json",
                      "typed-plan-only", guard_debt=("native-checker-not-run",),
                      residual="no-native-execution-in-explorer")
        research = Rule("ResearchQuestion-" + recipe["question"], (produced,) + missing, target,
                        "guarded-missing-input-question", SPEC, "research-recipe-not-theorem",
                        guard_debt=("receiver-local-adjudication",), residual=recipe["residual"])
        chart = Chart("prospective-" + recipe["question"], target, (literal.id,), (),
                      questions[recipe["question"]]["question"])
        jobs.append({"question": recipe["question"], "seed": asdict(literal),
                     "rules": [asdict(native), asdict(research)], "chart": asdict(chart)})
    emit("theory344-exploration-followup-issuance.json", {
        "schema": "Theory344ExplorationFollowupIssuance-v1", "issued": timestamp(),
        "spec_sha256": file_digest(SPEC), "initial_results": prior,
        "questions_sha256": file_digest(DECK),
        "code_sha256": file_digest("apoly/theory344_exploration_followup.py"),
        "source_inspections": reviews, "exact_primary_passages": passages,
        "chart_requests": charts, "sketch_jobs": jobs, "feedback": spec["feedback"],
        "feedback_bounds": {"max_rounds": 2, "max_depth": 4, "fact_cap": 32,
                            "macro_cap": 16, "candidate_cap": 8, "novelty_floor": 0.15},
        "automatic_promotions": 0, "native_checker_calls": 0, "future344_visibility": False})


def tuple_terms(value):
    return tuple(tuple_terms(x) for x in value) if isinstance(value, list) else value


def execute():
    from atlas_search_driver_v3 import AtlasSearchQueryV3
    from theory323_source_index import ManagedChartDriver
    from theory245_sketch_v3 import Seed, Rule, Chart, Constructor, sketch_packet, port
    from atlas_feedback_loop_v2 import run_feedback_v2
    deck = load_deck()
    issuance_path = "theory344-exploration-followup-issuance.json"
    issuance = json.loads((ROOT / issuance_path).read_text())
    if file_digest(SPEC) != issuance["spec_sha256"]:
        raise ValueError("issued source inspections changed")
    sketches = []
    for job in issuance["sketch_jobs"]:
        seed = Seed(**{**job["seed"], "term": tuple_terms(job["seed"]["term"])})
        rules = [Rule(**{**rule, "inputs": tuple_terms(rule["inputs"]),
                         "output": tuple_terms(rule["output"]),
                         "hard_guards": tuple(rule["hard_guards"]),
                         "guard_debt": tuple(rule["guard_debt"])}) for rule in job["rules"]]
        chart = Chart(**{**job["chart"], "target": tuple_terms(job["chart"]["target"]),
                         "seed_ids": tuple(job["chart"]["seed_ids"]),
                         "certified_guards": tuple(job["chart"]["certified_guards"])})
        constructor = Constructor([seed], rules, ())
        found = constructor.solve(chart.target, depth=4)
        sketches.append({"question": job["question"],
                         "packets": [sketch_packet(chart, candidate, i + 1)
                                     for i, candidate in enumerate(found)],
                         "hard_rejections": constructor.rejections,
                         "overflow_partials": constructor.overflow_partials,
                         "proposal_questions": constructor.proposal_questions,
                         "constructor_calls": constructor.calls,
                         "authority": "source-reviewed authored question skeleton;no discovery or proof"})
    # A source declaration's incompatible input sort cannot bind an actual cover literal.
    hostile_seed = Seed("literal343-cover-sort-hostile", port("NativeFourDimensionalCoverInput", coefficient="Z"),
                        "frozen343literal", "supplied-literal-unexecuted")
    hostile = Constructor([hostile_seed], (), ())
    hostile_result = hostile.solve(port("RelativeHigherHomInput", coefficient="Q"), depth=1)
    config = json.loads((ROOT / deck["configuration"]).read_text())
    driver = ManagedChartDriver(ROOT, config["data"]["atlas"])
    results, feedback_search = [], []
    try:
        for job in issuance["chart_requests"]:
            result = driver.run(AtlasSearchQueryV3.from_dict(job["request"]))
            results.append({**job, "result": result})
            print(json.dumps({"question": job["question"], "arm": job["arm"],
                              "joins": len(result["multi_input"]),
                              "returned_first": [row["id"] for row in flatten(result)[:4]]}), flush=True)
        feedback_spec = issuance["feedback"]
        query = next(job["request"] for job in issuance["chart_requests"]
                     if job["question"] == "E5" and job["arm"] == ARMS[0])

        def search(overlay, candidate_ids, round_number):
            driver.overlay = {row["id"]: driver._overlay_record(row) for row in overlay}
            driver._overlay_neighbors = driver._build_overlay_neighbors()
            req = {**query, "name": "T344-E5-feedback-round-" + str(round_number)}
            result = driver.run(AtlasSearchQueryV3.from_dict(req))
            ids = list(dict.fromkeys(row["id"] for row in flatten(result)
                                    if row["channel"] != "rejected"))
            feedback_search.append({"round": round_number, "request": req,
                                    "overlay": list(overlay), "result": result})
            return {"retrieved_ids": ids, "digest": result["digest"]}

        feedback = run_feedback_v2(base_overlay=[], search=search,
            initial_seeds=feedback_spec["initial_seeds"], rules=feedback_spec["rules"],
            layer1_templates=feedback_spec["layer1_templates"],
            layer2_templates=feedback_spec["layer2_templates"], **issuance["feedback_bounds"])
        emit("theory344-exploration-followup-results.json", {
            "schema": "Theory344ExplorationFollowupResults-v1",
            "issuance_sha256": file_digest(issuance_path), "charts": results,
            "sketches": sketches, "feedback": feedback, "feedback_search_raw": feedback_search,
            "hostile_wrong_supplied_sort_coefficient": {"result": hostile_result,
                "rejections": hostile.rejections, "proposal_questions": hostile.proposal_questions},
            "cache": driver.atlas.cache_report(), "automatic_promotions": 0,
            "native_checker_calls": 0, "future344_visibility": False})
    finally:
        driver.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["prepare", "execute"])
    globals()[parser.parse_args().phase]()
