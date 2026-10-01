"""Frozen prospective discovery services; proposal output, never promotion.

This module deliberately does not import any Theory343 mathematical receiver.
Artifacts are exclusive-created, canonical lossless JSON, not updated records.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

from atlas_search_driver_v3 import AtlasSearchQueryV3
from theory323_source import DirectQuestionSearch
from theory323_source_index import ManagedChartDriver
from theory324_search import validate_chart

ROOT = Path(__file__).resolve().parents[1]
DECK = "theory343-exploration-questions.json"
FOUNDATION = "f15b1c50c96c401e3232a5c4019dfb87cc44d49b"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def file_digest(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


def emit(path, value):
    """Normal program evidence generation, refusing any historical overwrite."""
    with (ROOT / path).open("x") as stream:
        stream.write(canonical(value) + "\n")
    print(json.dumps({"artifact": path, "sha256": file_digest(path)}), flush=True)


def load_deck():
    deck = json.loads((ROOT / DECK).read_text())
    for path, expected in deck["pins"].items():
        if file_digest(path) != expected:
            raise ValueError("frozen dependency changed: " + path)
    return deck


def requested_chart(deck, question, branch="unseeded-token", channels=()):
    request = dict(deck["v3_common_request"])
    request.update(name=f"T343-{question['id']}-{branch}",
                   channels=[list(channel) for channel in channels],
                   required_tokens=question["v3_tokens"], optional_tokens=[])
    validate_chart(request)
    return request


def flatten_chart(result):
    out = []
    for channel in ("strict", "multi_input", "adapter_relaxed", "horns",
                    "residual_followups", "rejected"):
        for candidate in result[channel]:
            for rid in candidate.get("ids", [candidate.get("id")]):
                if rid:
                    out.append({"id": rid, "channel": channel,
                                "score": candidate.get("score", 0),
                                "candidate": candidate})
    return out


def hydrate(index, rid):
    handle = index.handle(rid)
    return {"id": rid, "source_pointer": asdict(handle),
            "exact_payload": index.load(handle)}


def initial():
    deck = load_deck()
    config = json.loads((ROOT / "theory342-current-config.json").read_text())
    started = datetime.now(timezone.utc).isoformat()
    requests = [requested_chart(deck, question) for question in deck["questions"]]
    # The full request is persisted before the first service call.
    emit("theory343-exploration-initial-issuance.json", {
        "schema": "Theory343ExplorationInitialIssuance-v1",
        "foundation_commit": FOUNDATION, "started": started,
        "questions_sha256": file_digest(DECK), "configuration": config,
        "configuration_sha256": file_digest("theory342-current-config.json"),
        "code_sha256": file_digest("apoly/theory343_exploration.py"),
        "requests": requests, "automatic_promotions": 0,
        "future_343_visibility": False, "native_checker_calls": 0})
    begin = perf_counter()
    source = DirectQuestionSearch(config["data"])
    driver = ManagedChartDriver(ROOT, config["data"]["atlas"])
    rows, all_hydrated = [], {}
    try:
        for question, request in zip(deck["questions"], requests):
            metadata = source.query(question["metadata_query"], limit=4)
            chart = driver.run(AtlasSearchQueryV3.from_dict(request))
            returned = flatten_chart(chart)
            metadata_cards = (metadata["metadata"]["portfolio"] +
                              metadata["reviewed_roles"]["portfolio"])
            all_ids = list(dict.fromkeys(
                [card["id"] for card in metadata_cards] +
                [card["id"] for card in returned]))
            # Hydrate all returned addresses losslessly; root later caps review.
            records, unavailable = [], []
            for rid in all_ids:
                try:
                    if rid not in all_hydrated:
                        all_hydrated[rid] = hydrate(source.global_index, rid)
                    records.append(rid)
                except KeyError:
                    unavailable.append({"id": rid,
                        "reason": "review-registry-only; source pointer retained in raw metadata"})
            rows.append({"id": question["id"], "metadata": metadata,
                         "v3": chart, "hydrated_ids": records,
                         "unavailable_in_current_atlas": unavailable,
                         "join_status": "no-channels-requested-in-unseeded-arm",
                         "review_required": True})
            print(json.dumps({"question": question["id"],
                              "metadata_ids": [card["id"] for card in metadata_cards],
                              "v3_ids": [card["id"] for card in returned[:8]],
                              "coarse_records": chart["stages"]["coarse_records"],
                              "raw_hydrated_records": len(records)}), flush=True)
        emit("theory343-exploration-initial-results.json", {
            "schema": "Theory343ExplorationInitialResults-v1",
            "foundation_commit": FOUNDATION, "baseline_commit": deck["baseline_commit"],
            "started": started, "elapsed_seconds": perf_counter() - begin,
            "questions_sha256": file_digest(DECK), "queries": rows,
            "exact_returned_payloads": all_hydrated,
            "source_initialization_seconds": source.initialization_seconds,
            "cache": driver.atlas.cache_report(),
            "source_pins": source.pins, "automatic_promotions": 0,
            "native_checker_calls": 0, "future_343_visibility": False,
            "result_digest": digest(rows)})
    finally:
        driver.close()
        source.close()


def followup():
    """Execute only the newly frozen source-inspected question branches."""
    from dataclasses import replace
    from atlas_feedback_loop_v2 import run_feedback_v2
    from theory245_sketch_v3 import Constructor, Rule, Seed, Chart, port, sketch_packet

    deck = load_deck()
    path = "theory343-exploration-followup-issuance.json"
    issuance = json.loads((ROOT / path).read_text())
    if file_digest(issuance["prior_results"]["path"]) != issuance["prior_results"]["sha256"]:
        raise ValueError("changed prior results")
    questions = {question["id"]: question for question in deck["questions"]}
    seed_specs = {seed["id"]: seed for seed in deck["seed_ports"]}
    charts = []
    for gate in issuance["source_inspection_gates"]:
        if gate["channels"]:
            request = requested_chart(deck, questions[gate["question"]],
                                      "source-role-hop2", gate["channels"])
            request.update(issuance["common_request_delta"])
            validate_chart(request)
            charts.append(request)
    # Exact tuple ports and rules are serialized before invoking Constructor.
    jobs = []
    for recipe in issuance["sketches"]["recipes"]:
        spec = seed_specs[recipe["seed"]]
        axes = {"coefficient": spec["coefficient"], "branch": spec["branch"],
                "obj": spec["object_context"], "root": spec["root"]}
        entered = port(spec["sort"], realization=spec["realization"], **axes)
        produced = port(recipe["native_output_sort"],
                        realization="unexecuted-native-plan", **axes)
        missing = tuple(port(sort, coefficient=spec["coefficient"],
                          branch=spec["branch"], obj=f"original-{recipe['question']}-receiver",
                          realization="native", root="none")
                        for sort in recipe["missing_ports"])
        target = port(issuance["sketches"]["target_sort"],
                      coefficient=spec["coefficient"], branch=spec["branch"],
                      obj=f"original-{recipe['question']}-receiver",
                      realization="research-recipe", root="none")
        seed = Seed(spec["id"], entered, spec["path"], "supplied-literal-unexecuted",
                    {"sha256": deck["pins"][spec["path"]], "object_id": spec["object_id"]})
        native = Rule(recipe["native_interface"], (entered,), produced,
                      "reviewed-native-interface-unexecuted", "theory342-mechanism-contracts.json",
                      "typed-plan-only", guard_debt=("native-checker-not-run",),
                      residual="no-native-execution-in-exploration")
        research = Rule(f"ResearchRecipe-{recipe['question']}", (produced,) + missing,
                        target, "guarded-cross-lineage-question", ";".join(recipe["research_sources"]),
                        "research-recipe-not-theorem", guard_debt=("receiver-local-adjudication",),
                        residual=recipe["residual"])
        chart = Chart(f"prospective-{recipe['question']}", target, (seed.id,), (),
                      questions[recipe["question"]]["question"])
        jobs.append((recipe["question"], seed, (native, research), chart))
    emit("theory343-exploration-execution-issuance.json", {
        "schema": "Theory343ExplorationExactExecutionIssuance-v1",
        "source_inspected_issuance_sha256": file_digest(path),
        "code_sha256": file_digest("apoly/theory343_exploration.py"),
        "requests": charts,
        "sketch_jobs": [{"question": q, "seed": asdict(seed),
                         "rules": [asdict(rule) for rule in rules], "chart": asdict(chart)}
                        for q, seed, rules, chart in jobs],
        "feedback": issuance["feedback"], "feedback_bounds": issuance["feedback_bounds"],
        "automatic_promotions": 0, "native_checker_calls": 0})
    sketch_results = []
    for q, seed, rules, chart in jobs:
        constructor = Constructor([seed], rules, ())
        candidates = constructor.solve(chart.target, depth=4)
        sketch_results.append({"question": q,
            "packets": [sketch_packet(chart, candidate, index + 1)
                        for index, candidate in enumerate(candidates)],
            "hard_rejections": constructor.rejections,
            "overflow_partials": constructor.overflow_partials,
            "proposal_questions": constructor.proposal_questions,
            "constructor_calls": constructor.calls, "checker_calls": 0,
            "authority": "authored source-reviewed question skeleton, not discovery or proof"})
    config = json.loads((ROOT / "theory342-current-config.json").read_text())
    driver = ManagedChartDriver(ROOT, config["data"]["atlas"])
    chart_results, feedback_search = [], []
    try:
        for request in charts:
            result = driver.run(AtlasSearchQueryV3.from_dict(request))
            chart_results.append(result)
            print(json.dumps({"branch": request["name"], "joins": len(result["multi_input"]),
                              "joint_ids": [row["ids"] for row in result["multi_input"]]}), flush=True)
        feedback_spec = issuance["feedback"]
        request = next(request for request in charts if request["name"].startswith("T343-E4-"))

        def search(overlay, candidate_ids, round_number):
            # Temporary question overlays only; canonical atlas stays untouched.
            driver.overlay = {row["id"]: driver._overlay_record(row) for row in overlay}
            driver._overlay_neighbors = driver._build_overlay_neighbors()
            query = AtlasSearchQueryV3.from_dict({**request,
                "name": f"T343-E4-feedback-round-{round_number}"})
            result = driver.run(query)
            ids = list(dict.fromkeys(row["id"] for row in flatten_chart(result)))
            feedback_search.append({"round": round_number, "request": asdict(query),
                                    "overlay": list(overlay), "result": result})
            return {"retrieved_ids": ids, "digest": result["digest"]}

        feedback = run_feedback_v2(base_overlay=[], search=search,
            initial_seeds=feedback_spec["initial_seeds"], rules=feedback_spec["rules"],
            layer1_templates=feedback_spec["layer1_templates"],
            layer2_templates=feedback_spec["layer2_templates"], **issuance["feedback_bounds"])
        emit("theory343-exploration-followup-results.json", {
            "schema": "Theory343ExplorationFollowupResults-v1",
            "source_inspected_issuance_sha256": file_digest(path),
            "charts": chart_results, "sketches": sketch_results,
            "sketch_abstentions": issuance["sketches"]["abstentions"],
            "feedback": feedback, "feedback_search_raw": feedback_search,
            "cache": driver.atlas.cache_report(), "automatic_promotions": 0,
            "native_checker_calls": 0, "future_343_visibility": False})
    finally:
        driver.close()


def package():
    """Source-complete bounded advisory packet; root adjudicates mathematics."""
    import subprocess
    spec_path = "theory343-exploration-review-spec.json"
    spec = json.loads((ROOT / spec_path).read_text())
    initial_result = json.loads((ROOT / "theory343-exploration-initial-results.json").read_text())
    followup_result = json.loads((ROOT / "theory343-exploration-followup-results.json").read_text())
    deck = json.loads((ROOT / DECK).read_text())
    if len(spec["cards"]) > spec["max_cards"]:
        raise ValueError("root portfolio cap exceeded")
    packed = []
    for card in spec["cards"]:
        records = [initial_result["exact_returned_payloads"][rid]
                   for rid in card["record_ids"]]
        passages = []
        for source in card["sources"]:
            raw = (ROOT / source["path"]).read_bytes()
            baseline = subprocess.run(["git", "show", deck["baseline_commit"] + ":" + source["path"]],
                                      cwd=ROOT, capture_output=True, check=True).stdout
            if raw != baseline:
                raise ValueError("selected source differs from baseline: " + source["path"])
            lines = raw.decode().splitlines(keepends=True)
            start, end = source["start"], source["end"]
            if not 1 <= start <= end <= len(lines):
                raise ValueError("invalid passage bounds: " + source["path"])
            passages.append({**source, "sha256": sha256(raw).hexdigest(),
                "baseline_identical": True, "exact_passage": "".join(lines[start - 1:end])})
        contacts = []
        for question in initial_result["queries"]:
            for channel in ("metadata", "reviewed_roles"):
                for row in question["metadata"][channel]["portfolio"]:
                    if row["id"] in card["record_ids"]:
                        contacts.append({"question": question["id"], "channel": channel,
                                         "exact_returned_card": row})
        packed.append({**card, "exact_records": records,
                       "exact_source_passages": passages,
                       "initial_metadata_contacts": contacts,
                       "authority": "advisory-source-contact-or-research-question",
                       "root_manual_adjudication": "pending; explorer cannot promote",
                       "native_checker_calls": 0})
    emit("theory343-exploration-portfolio.json", {
        "schema": "Theory343SourceCompleteAdvisoryPortfolio-v1",
        "foundation_commit": FOUNDATION, "baseline_commit": deck["baseline_commit"],
        "original_question_deck_sha256": file_digest(DECK),
        "selection_spec_sha256": file_digest(spec_path),
        "chronology_note": spec["chronology_note"],
        "selection_basis": spec["selection_basis"], "cards": packed,
        "exact_record_count": sum(len(card["exact_records"]) for card in packed),
        "distinct_mathematical_family_count": len({card["family"] for card in packed}),
        "initial_full_hydrated_count": len(initial_result["exact_returned_payloads"]),
        "cap": spec["max_cards"], "automatic_promotions": 0,
        "native_checker_calls": 0, "future_343_native_sources_consulted": []})
    receipt()


def receipt():
    """Run children inside the already selected audited chroot, not a nested mount."""
    import subprocess
    followup_result = json.loads((ROOT / "theory343-exploration-followup-results.json").read_text())
    python = "/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python"
    cli = [python, str(ROOT / "apoly/theory342_search.py"),
           "--config", str(ROOT / "theory342-current-config.json"), "info"]
    info = subprocess.run(cli, cwd=ROOT, text=True, capture_output=True, check=True)
    test_cmd = [python, "-m", "unittest", "discover", "-s", str(ROOT / "tests"),
                "-p", "test_theory343_exploration.py", "-v"]
    test = subprocess.run(test_cmd, cwd=ROOT, text=True, capture_output=True)
    emit("theory343-exploration-operational-receipt.json", {
        "schema": "Theory343ExplorationOperationalReceipt-v1",
        "code_sha256": file_digest("apoly/theory343_exploration.py"),
        "tests_sha256": file_digest("tests/test_theory343_exploration.py"),
        "actual_cli_info": {"command": cli, "exit_code": info.returncode,
                            "stdout": json.loads(info.stdout), "stderr": info.stderr,
                            "environment": "child inside the already selected audited glibc chroot"},
        "tests": {"command": test_cmd, "exit_code": test.returncode,
                  "stdout": test.stdout, "stderr": test.stderr},
        "preserved_pre_service_operational_failures": [
            {"command": "sage -python /absolute/apoly/theory343_exploration.py initial",
             "exit_code": 2, "error": "sage: error: unrecognized arguments: -python",
             "artifact_created": False, "search_started": False},
            {"command": "sage /absolute/apoly/theory343_exploration.py initial",
             "exit_code": 1, "error": "ModuleNotFoundError: No module named 'atlas_search_driver_v3'",
             "reason": "Sage script mode did not add the script directory to sys.path",
             "artifact_created": False, "search_started": False}],
        "preserved_packaging_errors": [
            {"error": "invalid passage bounds: n14-nullhomotopy-choice-theorem.md",
             "correction": "review-spec end81 corrected to actual source end76 before portfolio issuance",
             "portfolio_created_before_correction": False},
            {"error": "nested glibc-local-run subprocess returned exit1 inside existing chroot",
             "correction": "receipt children use audited Python directly inside selected chroot",
             "portfolio_preserved_unchanged": True, "search_started": False}],
        "services_executed": {"metadata_questions": 8, "v3_unseeded_questions": 8,
                              "v3_source_role_hop2_branches": 4,
                              "constructor_partials": len(followup_result["sketches"]),
                              "feedback_v2_rounds": len(followup_result["feedback"]["rounds"]),
                              "feedback_question_candidates": len(followup_result["feedback"]["candidates"])},
        "automatic_promotions": 0, "native_checker_calls": 0,
        "spectral_outer_loop": "deferred: no genuine diagnostic client; synthetic stub not used",
        "literature_mirror": "not read or mutated by this role",
        "learned_training": "not run; root owns recurrent trajectory lane",
        "canonical_atlas_mutations": 0, "canonical_grammar_mutations": 0,
        "cache_reused": followup_result["cache"]["reused"]})
    if test.returncode:
        raise ValueError("operational exploration tests failed; receipt retained")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["initial", "followup", "package", "receipt"])
    args = parser.parse_args()
    globals()[args.phase]()
