"""Independent read-only Theory361 conservation audit; no mathematical replay.

Read current evidence only after root has published the final successor.  The
only writes are new immutable receipts inside this reviewer's owned directory.
Passing coverage does not commit or close Theory361 or open Theory362.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import argparse
import json
import re
import shlex
import subprocess

ROOT = Path(__file__).resolve().parents[4]
OWNED = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text())


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def members(values):
    return {canonical(value) for value in values}


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": path, "sha256": sha256(data).hexdigest(), "bytes": len(data)}


def records(path):
    return [json.loads(line) for line in (ROOT / path).read_text().splitlines() if line]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    if not args.run_id.replace("-", "").replace("_", "").isalnum():
        raise SystemExit("run-id must contain letters, digits, dashes or underscores")
    out = OWNED / (args.run_id + ".json")
    if out.exists():
        raise SystemExit("Refusing to overwrite immutable audit receipt")
    checks, inputs = [], []

    def check(label, passed, detail=None):
        checks.append({"check": label, "passed": bool(passed), "detail": detail})

    def load(path):
        inputs.append(pin(path))
        return read(path)

    def subset(label, old, new):
        missing = sorted(members(old) - members(new))
        check(label, not missing, {"old_count": len(old), "new_count": len(new), "missing_count": len(missing)})

    opening = load("campaign-code/theory361/execution-scope.json")
    root = load("theory361-commitment-adjudication-v3.json")
    successor = load("planning/after-theory361/scope-v1.json")
    executed = load("campaign-code/theory361/execution-scope-v2.json")
    closure = load("theory361-frontier-closure-inputs.json")
    old = {row["commitment_id"]: row for row in opening["questions"]}
    adjudicated = {row["commitment_id"]: row for row in root["rows"]}
    future = {row["commitment_id"]: row for row in successor["questions"]}
    check("same 63 exact question identities", len(old) == 63 and set(old) == set(adjudicated) == set(future))
    check("no full parent closes", not root["full_parent_closures"] and closure["full_parent_closures"] == 0)
    conserved = ["retained_facets", "retained_guards", "dependencies", "watch_inputs", "watch_lines",
                 "source_ids", "source_context_refs", "accepted_source_facets", "accepted_actual_math_facets",
                 "accepted_cross_facets", "new_facets_from_theory357", "new_facets_from_theory358",
                 "new_facets_from_theory359", "new_facets_from_theory360", "new_facets_from_theory361",
                 "local_evidence", "integrated_local_advances"]
    for cid in sorted(old):
        before, accepted, after = old[cid], adjudicated[cid], future[cid]
        for key in ["commitment_id", "question", "completion_test", "original_registered_next_action",
                    "original_registration_sequence", "lines"]:
            check(cid + " original " + key, after[key] == before[key] == accepted[key])
        check(cid + " literal predecessor next action", after.get("historical_theory360_next_action") == before["next_action"])
        check(cid + " literal current root action", after["root_theory361_next_action"] == accepted["next_action"])
        historical = after.get("historical_theory361_root_record", {})
        check(cid + " complete documentary V3 row", historical.get("manifest") == pin("theory361-commitment-adjudication-v3.json") and historical.get("commitment_id") == cid)
        check(cid + " superseded prospective history retained", after.get("historical_pending_prospective_facets") == accepted.get("pending_prospective_facets", []))
        check(cid + " history not repeated live debt", after.get("current_local_debt_separate_from_historical_advice") is True)
        check(cid + " partial authority", after["status"] == "partial" and after.get("authority") == accepted["authority"])
        for field in conserved:
            subset(cid + " opening " + field, before.get(field, []), after.get(field, []))
            subset(cid + " root accepted " + field, accepted.get(field, []), after.get(field, []))
        for field in ["remaining_full_question", "exact_missing_operand", "concrete_new_probe"]:
            check(cid + " current " + field, after.get(field) == accepted[field])
        check(cid + " historical source refs", after["historical_source_context_refs"] == before["source_context_refs"])
        check(cid + " exact active source context", after["current_source_context_manifest"] == pin("theory361-source-context-manifest-v3.json"))
        check(cid + " exact current compact guard qualification", after["current_compact_guard_refinement"] == pin("theory361-compact-guard-refinement.json"))
    facets = root["new_parent_attached_facets"]
    incidences = sum(len(facet["parents"]) for facet in facets)
    check("33 complete mathematical/source facets and 146 attachments", len(facets) == 33 and incidences == 146)
    for facet in facets:
        check(facet["facet_id"] + " explicit authority and pending parent", bool(facet.get("authority")) and not facet.get("full_parent_closed") and facet.get("automatic_promotions") == 0)
        for cid in facet["parents"]:
            subset(cid + " new complete facet " + facet["facet_id"], [facet], future[cid]["accepted_cross_facets"])
            subset(cid + " new facet watches " + facet["facet_id"], facet.get("watch_inputs", []), future[cid]["watch_inputs"])
    requests_path = "campaign-code/theory361/review/candidate-integrity/facet-proposals-v2.json"
    requests = load(requests_path)
    request_rows = {row["facet_id"]: row for row in requests["facets"]}
    check("33 reviewed distinct bounded facet requests", len(request_rows) == 33 and len({row["query"] for row in request_rows.values()}) == 33 and all(row["unique_shlex_token_count"] <= 32 for row in request_rows.values()))
    for facet in facets:
        request = request_rows[facet["facet_id"]]
        for cid in facet["parents"]:
            interpretations = [row for row in future[cid]["current_facet_receiver_interpretations"] if row["facet_id"] == facet["facet_id"]]
            check(cid + " one current facet interpretation " + facet["facet_id"], len(interpretations) == 1)
            if interpretations:
                interpretation = interpretations[0]
                check(cid + " exact current facet interpretation " + facet["facet_id"], interpretation["current_remaining_operand"] == request["current_remaining_operand"] and interpretation["interpretation_notes"] == request["current_interpretation_notes"] and interpretation["explicit_prospective_request"] == request["query"] and interpretation["full_raw_facet_preserved"] and interpretation["request_origin"] == pin(requests_path))

    proposal = load("theory361-projector-successor-candidate.json")
    packet = load("campaign-code/theory361/cm-projector-probe/advisory-packet-v1.json")
    followup = load("theory361-projector-candidate-followup.json")
    primary = set(proposal["parents"])
    guarded = {row["commitment_id"] for row in packet["guard_only_parent_receipts"]} - primary
    check("projector seven primary plus two distinct guard-only receivers", len(primary) == 7 and len(guarded) == 2)
    check("candidate question only", proposal["status"] == "candidate" and proposal["semantic_executable"] is False and proposal["automatic_promotions"] == 0)
    check("candidate actual followup no admission", followup["query_executed"] and not followup["mathematical_promotions"])
    check("all CP1-CP9 literal tests", len(packet["literal_tests"]) == 9 and {test["id"].split("-")[0] for test in packet["literal_tests"]} == {"CP" + str(i) for i in range(1, 10)})
    check("five complete next actions", len(proposal["next_actions"]) == 5)
    for cid in sorted(primary | guarded):
        row = future[cid]
        extras = [facet for facet in row.get("pending_candidate_extensions", []) if facet["facet_id"] == proposal["candidate_id"]]
        check(cid + " one complete persistent candidate", len(extras) == 1)
        if not extras:
            continue
        extra = extras[0]
        for field, expected in [("question", proposal["question"]), ("completion_test", proposal["completion_test"]),
                                ("next_actions", proposal["next_actions"]), ("retained_guards", proposal["guards"]),
                                ("advisory_literal_tests", packet["literal_tests"]), ("required_residuals", packet["required_residuals"]),
                                ("advisory_bounded_results", packet["bounded_results"])]:
            check(cid + " exact candidate " + field, extra.get(field) == expected)
        check(cid + " candidate remains unpromoted", extra["status"] == "pending" and extra["automatic_promotions"] == 0 and extra["receiver_local_admission_required"] and not extra["advisory_pending_flags_are_root_closures"])
        check(cid + " receiver role", extra["receiver_role"] == ("primary persistent question" if cid in primary else "unchanged guarded receiver; actual bridge remains an obligation"))
        subset(cid + " candidate view retained", [extra], row["accepted_cross_facets"])
        subset(cid + " candidate watches", extra["watch_inputs"], row["watch_inputs"])
        check(cid + " exact action convenience copy", row["projector_successor_actions"] == proposal["next_actions"])
        check(cid + " exact literal-test convenience copy", row["projector_successor_literal_tests"] == packet["literal_tests"])

    prym_path = "theory361-prym-conic-successor-candidates.json"
    prym = load(prym_path)
    prym_packet = load(prym["full_packet"]["path"])
    prym_manifest = load(prym["proof_manifest"]["path"])
    prym_queries_path = "campaign-code/theory361/prym-current-queries/receipt.json"
    prym_queries = load(prym_queries_path)
    prym_parent_ids = set(prym["parents"])
    check("five complete Prym questions across eleven receivers", prym["new_question_count"] == len(prym["questions"]) == 5 and len(prym_parent_ids) == 11 and prym["existing_parent_attachments"] == 55)
    check("six total pending candidate extensions and 62+2 attachments", closure["additional_candidate_extensions"] == 6 and closure["candidate_primary_attachments"] == 62 and closure["candidate_guard_only_attachments"] == 2 and len(successor["new_discoveries"]["additional_candidate_extensions"]) == 6)
    check("Prym complete P1-P9 literal tests", prym["literal_test_ids"] == ["P" + str(i) for i in range(1, 10)] and prym["literal_next_tests_full_text"] == prym_packet["literal_next_tests_full_text"])
    check("Prym candidate-only no native or mathematical authority", prym["automatic_promotions"] == 0 and prym["mathematical_promotions"] == 0 and prym["native_execution_authority"] is False and prym["full_parent_closures"] == 0)
    check("Prym whole proof packet pins", prym["full_packet"] == pin(prym["full_packet"]["path"]) and prym["proof_manifest"] == pin(prym["proof_manifest"]["path"]))
    for artifact in prym_manifest["artifacts"]:
        check("Prym advisory artifact " + artifact["path"], pin(artifact["path"]) == artifact)
    web_source = next(source for source in prym["source_provenance"] if source["id"] == "arxiv:0806.1507v2")
    check("0806v2 versioned web-only source boundary", web_source["raw_pdf_byte_digest"] is None and web_source["physical_mirror_access"] is False and web_source["url"] == "https://arxiv.org/pdf/0806.1507v2" and bool(web_source["digest_boundary"]))
    check("Prym new source/packet not falsely indexed", "not themselves inserted" in prym["index_status"] and prym_queries["external_source_indexed"] is False)
    query_by_id = {query["candidate_id"]: query for query in prym_queries["queries"]}
    check("all five Prym actual bounded queries, zero constructors/promotions", prym_queries["status"] == "PASS" and len(query_by_id) == 5 and prym_queries["native_checker_calls"] == 0 and prym_queries["mathematical_promotions"] == 0 and prym_queries["automatic_promotions"] == 0 and prym_queries["full_literal_tests_and_guards_conserved"])
    for question in prym["questions"]:
        check(question["id"] + " exact full query question", query_by_id[question["id"]]["full_question"] == question)
        check(question["id"] + " eleven primary receivers", set(question["parent_ids"]) == prym_parent_ids)
        for cid in sorted(prym_parent_ids):
            row = future[cid]
            extras = [extra for extra in row.get("pending_candidate_extensions", []) if extra["facet_id"] == question["id"]]
            check(cid + " one persistent Prym question " + question["id"], len(extras) == 1)
            if not extras:
                continue
            extra = extras[0]
            for field, expected in [("question", question), ("completion_test", question["completion_test"]),
                                    ("all_literal_tests_full_text", prym["literal_next_tests_full_text"]),
                                    ("literal_test_ids", prym["literal_test_ids"]), ("source_provenance", prym["source_provenance"]),
                                    ("index_status", prym["index_status"]), ("full_packet", prym["full_packet"]),
                                    ("proof_manifest", prym["proof_manifest"]), ("source", pin(prym_path)),
                                    ("actual_current_query", pin(prym_queries_path))]:
                check(cid + " exact Prym " + question["id"] + " " + field, extra.get(field) == expected)
            check(cid + " unpromoted Prym " + question["id"], extra["status"] == "pending" and extra["automatic_promotions"] == 0 and extra["mathematical_promotions"] == 0 and extra["native_execution_authority"] is False)
            subset(cid + " accepted Prym question " + question["id"], [extra], row["accepted_cross_facets"])
            subset(cid + " complete Prym watches " + question["id"], extra["watch_inputs"], row["watch_inputs"])
            subset(cid + " separate advisory source provenance " + question["id"], prym["source_provenance"], row["pending_advisory_source_provenance"])
            check(cid + " P1-P9 exact convenience text", row["prym_conic_literal_tests_full_text"] == prym["literal_next_tests_full_text"])

    assembled_path = "campaign-code/theory361/lane-prep/runs/active-complete-v2/completion.json"
    assembled = load(assembled_path)
    check("actual derived complete lane counts", assembled["status"] == "PASS" and assembled["lane"] == "all" and assembled["successful_profiles"] == 11 and assembled["successful_original_questions"] == 63 and assembled["revised_facets"] == 33 and assembled["revised_parent_attachments"] == 146)
    check("initial facet failure preserved, no replay or example inflation", assembled["no_successful_constructor_or_original_query_replays"] and assembled["original_failed_facet_mapping_not_counted_as_complete"] and assembled["first_origin_or_independent_sample_inflation"] is False and assembled["current_backend_and_mathematical_data_unchanged"])
    for field in ["original_run_failure", "successful_new_facet_metadata_run", "successful_original_phases", "independent_software_review"]:
        check("exact lane provenance " + field, assembled[field] == pin(assembled[field]["path"]))
    for receipt in assembled["receipts"]:
        check("exact assembled receipt " + receipt["path"], receipt == pin(receipt["path"]))
    for name in ["profiles-receipt.json", "canonical-literal-trajectories.json", "conditioned-halo.json", "native-inventory.json", "original-questions-receipt.json", "equal-budget-policy-receipt.json"]:
        original_path = "campaign-code/theory361/lane-prep/runs/active-v1/" + name
        assembled_receipt = read("campaign-code/theory361/lane-prep/runs/active-complete-v2/" + name)
        check("exact original successful phase raw pin " + name, assembled_receipt.pop("assembled_receipt_origin", None) == pin(original_path))
        check("explicit original successful phase without replay " + name, assembled_receipt.pop("assembled_without_execution_replay", None) is True)
        check("all original successful phase fields unchanged " + name, assembled_receipt == read(original_path))

    raw = (ROOT / "discovery-frontier/commitments-v1.jsonl").read_bytes()
    check("opening prefix byte-preserved", sha256(raw[:opening["opening_prefix"]["bytes"]]).hexdigest() == opening["opening_prefix"]["sha256"])
    events = [json.loads(line) for line in raw.splitlines()]
    attempts = [event for event in events if event.get("event") == "attempt" and event.get("scope_id") == opening["scope_id"]]
    check("423 ledger events, 63 actual partial attempts", len(events) == 423 and len(attempts) == 63 and {event["commitment_id"] for event in attempts} == set(old))
    for event in attempts:
        cid = event["commitment_id"]
        check(cid + " attempt literal question/test and root authority", event["question_addressed"] == old[cid]["question"] and event["completion_test_addressed"] == old[cid]["completion_test"] and event["adjudicated_by"] == "root" and event["outcome"] == "partial" and event["automatic_promotions"] == 0)
        for field in ["retained_facets", "retained_guards", "dependencies", "watch_inputs", "watch_lines", "source_ids", "accepted_cross_facets"]:
            subset(cid + " event " + field, future[cid][field], event[field])
    check("successor prospective, clean next baseline outstanding", successor["execution_status"] == "prospective" and not executed["campaign_commits_complete"] and not closure["campaign_commits_complete"])

    main_publication = load("theory361-publication.json")
    compact_publication = load("theory361-compact-publication.json")
    counts = {key: main_publication["new_counts"][key] + compact_publication["new_counts"][key] for key in main_publication["new_counts"]}
    expected_counts = {"nodes": 110, "edges": 362, "higher_cells": 0, "proof_routes": 100, "residual_signatures": 100}
    check("combined 361 admitted phase counts", counts == expected_counts, counts)
    for phase in ["theory361", "theory361-compact"]:
        manifest = load("atlas-deltas/" + phase + "/atlas/manifest.json")
        for collection, delta in manifest["deltas"].items():
            check(phase + " " + collection + " physical count", len(records(delta["path"])) == delta["record_count"] == manifest["collections"][collection]["delta_length"])
            check(phase + " " + collection + " exact file pin", pin(delta["path"])["sha256"] == delta["file_sha256"])
    grammar = [load("atlas-deltas/" + phase + "/grammar-manifest.json") for phase in ["theory361", "theory361-compact"]]
    check("45 grammar productions", sum(manifest["delta_length"] for manifest in grammar) == 45)
    for manifest in grammar:
        check(manifest["delta_path"] + " physical count", len(records(manifest["delta_path"])) == manifest["delta_length"])
        check(manifest["delta_path"] + " exact pin", pin(manifest["delta_path"])["sha256"] == manifest["delta_sha256"])
    coordinates = [load("theory361-coordinate-delta.json"), load("theory361-compact-coordinate-delta.json")]
    check("12 coordinates", sum(coordinate["new_count"] for coordinate in coordinates) == 12)
    for coordinate in coordinates:
        check(coordinate["jsonl"] + " physical count", len(records(coordinate["jsonl"])) == coordinate["new_count"])
        check(coordinate["jsonl"] + " exact pin", pin(coordinate["jsonl"])["sha256"] == coordinate["jsonl_sha256"])
    check("38 literal work records", all((ROOT / ("work-" + str(i) + ".md")).exists() for i in range(41698, 41736)))
    specification = load("theory361-publication-spec.json")
    for component in specification["components"]:
        check(component["slug"] + " authority", bool(component["metadata"].get("authority")) and not component["metadata"].get("native_realization_of_full_question"))
    cfg_path = successor["current_search_configuration"]["path"]
    manual_path = successor["current_manual"]["path"]
    cfg = load(cfg_path)
    check("final successor chooses reviewed cfg3/manual3", cfg_path == "theory361-search-current-v3.json" and manual_path == "theory361-search-manual-v3.md")
    check("actual global configuration is byte-exact successor selection", (ROOT / "search-current.json").read_bytes() == (ROOT / cfg_path).read_bytes())
    check("actual global manual is byte-exact successor selection", (ROOT / "search-manual.md").read_bytes() == (ROOT / manual_path).read_bytes())
    check("default active backend and automatic_promotions=0", cfg["backend"] == "theory361_live_search_current" and cfg["entrypoint"] == "apoly/theory361_search.py" and cfg["automatic_promotions"] == 0)
    check("successor exact final cfg/manual pins", successor["current_search_configuration"] == pin(cfg_path) and successor["current_manual"] == pin(manual_path))
    operational_cfg2 = load("theory361-search-current-v2.json")
    operational_final = deepcopy(cfg)
    for mapping in [operational_cfg2, operational_final]:
        mapping.pop("documentation_revision", None)
        mapping.pop("manual", None)
    check("doc3 changes no operational configuration", operational_final == operational_cfg2)
    def recipe_argv(path):
        text = (ROOT / path).read_text()
        blocks = re.findall(r"```bash\n(.*?)```", text, re.S)
        return [shlex.split(line) for block in blocks for line in block.splitlines() if line.strip()]
    previous_recipes = recipe_argv("theory361-search-manual-v2.md")
    final_recipes = recipe_argv(manual_path)
    check("all seven recipe argv unchanged under doc3", len(previous_recipes) == 7 and final_recipes == previous_recipes)
    optional = load("atlas-deltas/theory361-projector-candidate/atlas/manifest.json")
    for collection, expected in {"nodes": 1, "edges": 7, "higher_cells": 0, "proof_routes": 0, "residual_signatures": 1}.items():
        check("candidate delta " + collection, optional["collections"][collection]["delta_length"] == expected)
    candidate_nodes = records(optional["deltas"]["nodes"]["path"])
    check("candidate view explicit guarded question authority", len(candidate_nodes) == 1 and candidate_nodes[0]["payload"]["status"] == "candidate" and candidate_nodes[0]["payload"]["semantic_executable"] is False and bool(candidate_nodes[0]["payload"]["authority"]))

    source_context = load("theory361-source-context-manifest-v3.json")
    check("source identity union 86", source_context["source_identity_union"] == 86 and len(source_context["sources"]) == 86)
    check("154 selected passage associations and 59 fresh selected spans", sum(len(source["selected_passages"]) for source in source_context["sources"]) == 154 and source_context["fresh_selected_spans"] + source_context["additional_root_source_spans"] == 59)
    check("no full source imports", source_context["full_source_proofs_verified"] is False and source_context["source_mirrors_read_only"] is True)
    physical_paths = set()
    for source in source_context["sources"]:
        physical = source["physical_source"]
        physical_paths.add(physical["path"])
        check(source["source_id"] + " physical current pin", pin(physical["path"])["sha256"] == physical["sha256"])
        physical_lines = (ROOT / physical["path"]).read_bytes().splitlines(keepends=True)
        for passage in source["selected_passages"]:
            check(source["source_id"] + " selected current pin " + passage["path"], pin(passage["path"])["sha256"] == passage["sha256"])
            start = passage.get("source_line_start", passage.get("start_line"))
            end = passage.get("source_line_end", passage.get("end_line"))
            if start is not None and end is not None:
                extracted = b"".join(physical_lines[start - 1:end])
                check(source["source_id"] + " exact primary line span " + passage["path"], sha256(extracted).hexdigest() == passage["sha256"])
    check("67 distinct current primary physical sources", len(physical_paths) == 67)
    check("Schwartz excerpt raw bytes distinct from full source", pin("campaign-code/theory361/source-excerpts/schwartz-pointwise-1210-1275.tex")["sha256"] == "a321a0faed0bcff78447320c5a77e6ea040cf797b0f63a43829767f6cc0d63de" and pin("../poly-assist/sources/arxiv/2609.24681v1/source/main.tex")["sha256"] == "7316a41a4c3e66c41bbd903eefa62f053d42c07371be947c837ea39e1fe3bb12")
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    groups = [
        {"purpose": "Integrate scoped receiver-local mathematics and append-only main/compact atlas", "families": ["period/integral/complements", "Work2/Heisenberg/higher", "actual crossed carrier/original clock", "EML/source hostiles", "compact CM map/cones", "works41698-41735", "grammar/coordinate deltas"]},
        {"purpose": "Activate reviewed typed current search and guarded candidate view", "families": ["backend/API/CLI/source/runtime dependency pins", "native registry and contracts", "cfg2/manual2", "runtime independent tests", "zero-row current-context metadata", "candidate-only projector view"]},
        {"purpose": "Synthesize recurrent lanes and conserved complete successor", "families": ["blind/conditioned four-client halo", "corpus/source-context evidence", "trajectory policy", "all63 commitments/postchange passes", "complete33-facet plus projector handoff", "validation/synthesis/roadmap/recovery notes"]},
    ]
    passed = all(item["passed"] for item in checks)
    receipt = {"schema": "Theory361IndependentFinalConservationAudit-v1", "status": "PASS" if passed else "FAIL",
               "reviewer": "closure-integrity", "read_only_authoritative_artifacts": True,
               "constructor_calls": 0, "proof_replays": 0, "mathematical_promotions": 0,
               "automatic_promotions": 0, "checks": checks, "check_count": len(checks),
               "failed_checks": [item for item in checks if not item["passed"]], "input_pins": inputs,
               "head": head, "campaign_closed": False, "next_campaign_opened": False,
               "four_campaign_goal_complete": False, "commit_constraint": "Actual .git write failure is a separate root recovery receipt; this read-only audit does not repair or bypass it.",
               "semantic_commit_group_suggestions": groups,
               "boundary": "Coverage and exact physical provenance checks do not prove mathematics, supply an integral/affine/standing-target adapter, commit a campaign, or finish the four-campaign goal."}
    out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(receipt["status"], len(checks), "checks;", len(receipt["failed_checks"]), "failures; receipt", str(out.relative_to(ROOT)))
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
