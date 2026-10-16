#!/usr/bin/env python3
"""Incremental final batch documentary audit. No Git/public/math commands."""
import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OWN = Path(__file__).resolve().parent
CHECKS = []
CACHE = {}


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": str(path), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def refs(obj, pointer=""):
    if isinstance(obj, dict):
        if isinstance(obj.get("path"), str) and isinstance(obj.get("bytes"), int) and isinstance(obj.get("sha256"), str):
            yield pointer, obj
        for key, value in obj.items():
            yield from refs(value, pointer + "/" + key)
    elif isinstance(obj, list):
        for i, value in enumerate(obj):
            yield from refs(value, pointer + "/" + str(i))


def check(document, pointer, ref):
    key = (ref["path"], ref["bytes"], ref["sha256"])
    if key not in CACHE:
        path = ROOT / ref["path"]
        try:
            if ref["path"] == "discovery-frontier/commitments-v1.jsonl":
                with path.open("rb") as handle:
                    data = handle.read(ref["bytes"])
                ok = len(data) == ref["bytes"] and hashlib.sha256(data).hexdigest() == ref["sha256"]
                result = "PASS-APPEND-ONLY-PREFIX" if ok else "FAIL"
            else:
                actual = pin(ref["path"])
                result = "PASS" if all(actual[k] == ref[k] for k in ["bytes", "sha256"]) else "FAIL"
        except OSError:
            result = "MISSING"
        CACHE[key] = result
    CHECKS.append({"document": document, "pointer": pointer, "reference": ref, "status": CACHE[key]})


def check_document(path, selected=None):
    data = read(path)
    if selected is not None:
        data = {k: data[k] for k in selected if k in data}
    for pointer, ref in refs(data):
        check(path, pointer, ref)
    return data


def write_new(name, value):
    path = OWN / name
    with path.open("x") as handle:
        handle.write(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    return pin(str(path.relative_to(ROOT)))


def main():
    prior_paths = [
        "campaign-code/batch418-422-audit/progressive-audit-v1.json",
        "campaign-code/batch418-422-audit/progressive421-audit-v1.json",
    ]
    first, fourth = [read(p) for p in prior_paths]
    for i, c in enumerate(first["campaigns"]):
        for j, ref in enumerate(c["receipt_pins"]):
            check(prior_paths[0], f"/campaigns/{i}/receipt_pins/{j}", ref)
    for p, audit in zip(prior_paths, [first, fourth]):
        check(p, "/reference_checks", audit["reference_checks"])
    for i, ref in enumerate(fourth["document_pins"]):
        check(prior_paths[1], f"/document_pins/{i}", ref)

    before_scope = read("planning/after-theory417/scope-v1.json")
    previous_op = read(before_scope["operative_view"]["path"])
    previous_sources = read(before_scope["complete_current_inputs"]["source_followups"]["path"])
    previous_parents = set(before_scope["carried_commitment_ids"])
    previous_goal = None
    campaign_reports = []
    sum_protected = Fraction(0)
    sum_total = Fraction(0)
    baseline_services = read("atlas-deltas/theory417/checked-source-services-v1.json")["services"]
    baseline_validation = read("theory417-validation-v1.json")
    baseline_library = baseline_validation["current_library"]
    prior_discovery_pairs = None
    prior_source_pairs = None
    current_scope_keys = [
        "complete_current_inputs", "current_execution_test_portfolio",
        "operative_view", "current_accepted_discovery_backlog",
        "current_manual", "current_search_configuration", "local_debt_lifecycle",
    ]

    for n in range(418, 423):
        prefix = f"campaign-code/theory{n}/"
        base_path, val_path = f"theory{n}-baseline.json", f"theory{n}-validation-v1.json"
        scope_path = f"planning/after-theory{n}/scope-v1.json"
        clean_path = prefix + "actual-clean-closure-v1.json"
        ready_path = "campaign-code/batch418-422-audit/theory422-actual-final-readiness-v1.json" if n == 422 else f"campaign-code/theory{n+1}/root/predecessor-final-readiness-v1.json"
        base, val, scope, clean, ready = [read(p) for p in [base_path, val_path, scope_path, clean_path, ready_path]]
        paths = [base_path, val_path, f"theory{n}-closure-v1.json", clean_path, ready_path,
                 val["protected_effort"]["path"], val["halo"]["path"],
                 val["source_context"]["path"], val["official_closure"]["path"],
                 val["official_successor"]["path"], val["trajectory_evaluation"]["path"]]
        start = len(CHECKS)
        for path in paths:
            check_document(path)
        check_document(scope_path, current_scope_keys)
        public = read(val["public_validation"]["path"])
        if n == 422:
            check_document(val["public_validation"]["path"])
        effort, halo, sources_manifest = [read(val[k]["path"]) for k in ["protected_effort", "halo", "source_context"]]
        official = read(val["official_closure"]["path"])
        successor_check = read(val["official_successor"]["path"])
        portfolio = read(scope["complete_current_inputs"]["portfolio"]["path"])
        op = read(scope["operative_view"]["path"])
        life = read(scope["complete_current_inputs"]["local_debt_lifecycle"]["path"])
        sources = read(scope["complete_current_inputs"]["source_followups"]["path"])
        source_rows = read(portfolio["source_consumer_probes"]["path"])["rows"]
        discovery = read(portfolio["new_discovery_handoff"]["path"])["questions"]
        goals = read(base["goal"]["path"])["goal"]
        config = read(f"theory{n}-search-current-v1.json")
        registry = read(config["checked_source_services"]["manifest"]["path"])["services"]
        source_pairs = {(str(x["source_id"]), x["consumer_test_ordinal"]) for x in source_rows}
        discovery_pairs = {(x["id"], t) for x in discovery for t in x["tests"]}
        protected = sum(Fraction(str(x["protected"])) for x in effort["rows"])
        total = sum(Fraction(str(x["total"])) for x in effort["rows"])
        sum_protected += protected
        sum_total += total
        op_sets = {k: set(map(tuple, op[k])) for k in ["all_historical_pairs", "completed_local_pairs", "operative_pairs"]}
        parents = set(scope["carried_commitment_ids"])
        octic = next(t for t in portfolio["tests"] if t["ordinal"] == 77)
        trajectory = read(val["trajectory_evaluation"]["path"])
        learning_clear = (val.get("training_ESS") == 0 and val.get("readiness_gate") is False) if n < 422 else (
            trajectory["learned_policy"] is False and trajectory["RL_enabled"] is False and trajectory["return_conditioning_enabled"] is False)
        checks = {
            "exact_receipt_scope_and_public_pins": all(x["status"].startswith("PASS") for x in CHECKS[start:]),
            "authorized_five_campaign_index": base["authorized_campaigns"] == list(range(418,423)) and base["campaign_index"] == n-417,
            "same_goal_thread_and_exact_objective": previous_goal is None or goals["threadId"] == previous_goal["threadId"] and goals["objective"] == previous_goal["objective"],
            "actual_clean_synthesis_observed": clean["clean_tree"] and clean["status_porcelain"] == "",
            "documentary_commit_and_remote_push_observed": ready["status"] == "PASS" and ready["clean_tree"] and ready["documentary_receipt_committed"] and ready["head"] == ready["upstream_head"] == ready["remote_head"],
            "ancestry_per_exact_root_final_readiness": ready["baseline_is_ancestor"] and ready["synthesis_is_ancestor"],
            "official_closure_and_successor_pass": official["status"] == successor_check["status"] == "PASS" and successor_check["all_pending_in_scope"],
            "all63_parents_attempted_and_pending": official["attempted"] == 63 and parents == set(official["pending"]) == previous_parents and all(x["status"] == "pending" for x in life["parent_lifecycle"]),
            "exact2430_partition_and158_completed2272_pending": len(op_sets["all_historical_pairs"]) == 2430 and len(op_sets["completed_local_pairs"]) == 158 and len(op_sets["operative_pairs"]) == 2272 and op_sets["all_historical_pairs"] == op_sets["completed_local_pairs"] | op_sets["operative_pairs"] and not op_sets["completed_local_pairs"] & op_sets["operative_pairs"],
            "all_historical_binding_sets_preserved": all(op_sets[k] == set(map(tuple, previous_op[k])) for k in op_sets),
            "all89_tests_and_original_octic_discussion_retained": len(portfolio["tests"]) == 89 and {x["ordinal"] for x in portfolio["tests"]} == set(range(1,90)) and "hodge-transfer-explicit-marked-octic-cycle" in scope["mandatory_discussion_question_ids"] and "octic" in octic["actual_receiver"].lower(),
            "no_broader_parent_or_new_whole_binding_closure": life["new_whole_binding_closures"] == 0 and all(x["broader_parents_remain_open"] for x in portfolio["tests"]) and all(not x["whole_parent_closed"] for x in discovery),
            "original46_source_array_and_supplemental_prefix_exact": sources["source_actions"] == previous_sources["source_actions"] and sources["additional_source_followups"][:len(previous_sources["additional_source_followups"])] == previous_sources["additional_source_followups"],
            "source_identities_unique": len({x["id"] for x in sources["additional_source_followups"]}) == len(sources["additional_source_followups"]),
            "inherited_source_consumers_retained": prior_source_pairs is None or prior_source_pairs <= source_pairs,
            "inherited_discovery_consumers_retained": prior_discovery_pairs is None or prior_discovery_pairs <= discovery_pairs,
            "exact_effort_rows_and_point_floor": protected == Fraction(effort["protected_implementation_units"]) and total == Fraction(effort["total_substantive_units"]) and protected/total == Fraction(effort["protected_fraction"]) >= Fraction(1,4),
            "fresh_four_client_blind_before_literature_and15_open_gates": len(halo["clients"]) == 4 and halo["blind_before_literature"] and halo["hard_gates"] == 15 and halo["hard_gates_closed"] == 0,
            "read_only_corpus_and_separate_written_callable_native_authority": sources_manifest["mirrors_read_only"] and effort["written_results_remain_separate"] and val["new_native_rules"] == val["new_native_interfaces"] == 0,
            "actual_public_commands_pass_under_exact_snapshot": public["status"] == "PASS" and public["actual_literal_policy_prepare_and_run"] and public["literal_fenced_commands"] == len(public["manual_commands"]) == val["literal_manual_commands"] and all(x["passed"] for x in public["manual_commands"] + public["extra_invocations"]),
            "public_native_controls_and_service_count": len(public["native_invocations"]) == 4 and all(x["passed"] for x in public["native_invocations"]) and public["checked_services_discovered"] == len(registry) == val["checked_services_total"],
            "exact281_service_baseline_preserved": len(baseline_services) == 281 and registry[:281] == baseline_services,
            "no_learned_gain_or_RL_readiness_promotion": learning_clear,
            "complete_next_successor_frozen_unopened": scope["successor_campaign"] == portfolio["successor_campaign"] == n+1 and not scope["successor_opened"] and not portfolio["successor_opened"],
            "complete_batch_prefix": scope["completed_campaigns_in_batch"] == list(range(418,n+1)),
            "enclosing_goal_not_closed_early": not scope["goal_complete"] and not ready["goal_complete"] and ready["enclosing_goal_still_active"],
        }
        campaign_reports.append({
            "campaign": n, "status": "PASS" if all(checks.values()) else "REVIEW",
            "checks": checks, "receipt_pins": [pin(p) for p in paths + [scope_path, val["public_validation"]["path"]]],
            "baseline_commit": base["repository_commit"], "synthesis_commit": clean["synthesis_commit"],
            "documentary_pushed_commit": ready["head"], "historical_clean_push_observed_utc": ready["observed_utc"],
            "source_identities": len(sources["source_actions"])+len(sources["additional_source_followups"]),
            "source_consumer_pairs": len(source_pairs), "discovery_identities": len(discovery), "discovery_consumer_pairs": len(discovery_pairs),
            "paper_execution": {"protected": str(protected), "total": str(total), "fraction": str(protected/total), "percent": float(100*protected/total), "unit": effort["unit"], "uncertainty": "Retrospective point estimate with stated exclusions; not measured wall time or a statistical lower bound."},
            "atlas_search": {"scoped_records_added": val["scoped_records"], "library_total": val["current_library"], "services_total": len(registry), "services_added": val["new_checked_services"], "new_native_rules":0, "new_native_interfaces":0, "native_entrypoint_union":[val["current_entrypoint_rule_union"],val["current_entrypoint_interface_union"]], "manual_commands":len(public["manual_commands"]), "checked_service_public_invocations":len(public["checked_invocations"]), "native_controls":4},
            "octic_successor":{"actual_receiver":octic["actual_receiver"],"next_exact_test":octic["next_exact_test"],"broader_parents_remain_open":octic["broader_parents_remain_open"]},
            "recurrent_lanes":{"benchmark_halo":"ran; all four clients,15 broad gates remain open","corpus_and_source_implementation":"ran; read-only mirror, exact source authorities and qualified effort floor","orthogonal_surprise":"retained in pinned blind/continuity packet","trajectory":"ran; deterministic bounded evaluation, no learned promotion or RL readiness"}
        })
        previous_op, previous_sources, previous_parents, previous_goal = op, sources, parents, goals
        prior_source_pairs, prior_discovery_pairs = source_pairs, discovery_pairs

    extra_paths = [
        "campaign-code/theory422/review-publication/closure-schema-review-v2.json",
        "campaign-code/theory422/trajectory/runtime-version-qualification-v1.json",
        "campaign-code/theory422/root/callable-metadata-qualification-v1.json",
        "campaign-code/theory421/root/successor-header-semantics-qualification-v1.json",
        "campaign-code/batch418-422-audit/mathematical-synthesis-advisory-manifest-v1.json",
    ]
    for p in extra_paths:
        check_document(p)
    helper_review = read(extra_paths[0])
    version = read(extra_paths[1])
    latest = read("theory422-validation-v1.json")
    public = read(latest["public_validation"]["path"])
    schema = read("campaign-code/theory422/review-publication/closure-schema-review-v1.json")
    scope = read("planning/after-theory422/scope-v1.json")
    final_ready = read("campaign-code/batch418-422-audit/theory422-actual-final-readiness-v1.json")
    batch_synthesis = (ROOT/"batch418-422-synthesis-v1.md").read_text()
    total_records = sum(x["atlas_search"]["scoped_records_added"] for x in campaign_reports)
    batch_checks = {
        "all_five_campaign_checks_pass": all(x["status"] == "PASS" for x in campaign_reports),
        "all_direct_pin_checks_pass": all(x["status"].startswith("PASS") for x in CHECKS),
        "five_times89_scoped_records_added": total_records == 445 and latest["current_library"]-baseline_library ==445,
        "library3732_is3487_scoped_plus245_pending": latest["current_library"] == 3732 and latest["current_scoped"] ==3487 and latest["current_pending"] ==245,
        "services281_to303_exact_plus22": len(baseline_services)==281 and latest["checked_services_total"]==303 and sum(x["atlas_search"]["services_added"] for x in campaign_reports)==22,
        "all_native_union436_443_unchanged": all(x["atlas_search"]["native_entrypoint_union"]==[436,443] for x in campaign_reports),
        "current_aliases_match_installed422": (ROOT/"search-current.json").read_bytes()==(ROOT/"theory422-search-current-v1.json").read_bytes() and (ROOT/"search-manual.md").read_bytes()==(ROOT/"theory422-search-manual-v1.md").read_bytes(),
        "public15_manual22_service4_native_controls": len(public["manual_commands"])==15 and len(public["checked_invocations"])==22 and len(public["native_invocations"])==4,
        "current_final_helper_v9_and_independent_schema_v2": latest["closure_implementation"]["path"].endswith("finish_campaign_v9.py") and final_ready["final_check_implementation"]==latest["closure_implementation"] and helper_review["status"]=="PASS-ADVISORY" and helper_review["entire_AST_equal_after_reversing_exact_allowed_changes"] and len(helper_review["unchanged_functions"])==28 and helper_review["hostile_count"]==8,
        "historical30_trajectory_runs_not_relabelled44_current_tests": not version["actual_old_episodes_reexecuted"] and not version["current_service_execution_claimed_for_old_episodes"] and schema["historical_trajectory_episodes"]==30 and schema["current_runtime_calls"]==44 and not latest["current_version_trajectory_execution"],
        "unopened423_has_full_final_counts": scope["successor_campaign"]==423 and not scope["successor_opened"] and scope["counts"]["tests"]==89 and scope["counts"]["pending_pairs"]==2272 and scope["counts"]["completed_input_pairs"]==158 and scope["counts"]["pending_facets"]==557 and scope["counts"]["pending_parents"]==63 and scope["counts"]["contexts"]==5353 and scope["counts"]["active_sources"]==179 and scope["counts"]["source_consumer_pairs"]==1237 and scope["counts"]["discovery_groups"]==1132 and scope["counts"]["discovery_consumer_pairs"]==6373,
        "root_batch_synthesis_checked_growth_and_boundaries": all(t in batch_synthesis for t in ["445 scoped atlas records","22 separately callable checked services","3,487 scoped results and 245 pending questions","original 98 closed periods","2,272 pending compound bindings","general Hodge conjecture"]),
        "root_tool_goal_completion_still_separate": not final_ready["eligible_for_tool_goal_completion"] and not final_ready["goal_complete"] and final_ready["enclosing_goal_completion_requires_aggregate_review"],
    }
    result = {
        "schema":"Batch418422IndependentFinalScopeAudit-v1",
        "observed_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "status":"PASS-INDEPENDENT-FIVE-CAMPAIGN-SCOPE-AUDIT" if all(batch_checks.values()) else "REVIEW-REQUIRED",
        "independent_of_campaign_authors":True,"root_adjudicated":False,"automatic_promotions":0,
        "authority":"Documentary conservation and authority-boundary audit of exact campaign receipts, hashes, sets, arithmetic, final public observations and root mathematical admissions. No new mathematical proof, source implementation, independent discovery count, native admission or general Hodge conclusion.",
        "completed_campaigns_reviewed":[418,419,420,421,422],"remaining_authorized_campaigns":[],
        "five_campaign_scope_ready_for_root_adoption":all(batch_checks.values()),"tool_goal_complete":False,
        "root_adoption_commit_push_and_fresh_live_clean_remote_check_required":True,
        "checks":batch_checks,"campaigns":campaign_reports,
        "prior_progressive_audits":[pin(p) for p in prior_paths],
        "exact_final_readiness_stdout":pin("campaign-code/batch418-422-audit/theory422-actual-final-readiness-v1.json"),
        "current_successor":pin("planning/after-theory422/scope-v1.json"),
        "current_synthesis":pin("batch418-422-synthesis-v1.md"),
        "final_revision_inputs":[pin(p) for p in extra_paths],
        "last_pre_audit_clean_remote_revision":final_ready["head"],
        "last_pre_audit_clean_remote_observed_utc":final_ready["observed_utc"],
        "growth":{"scoped_records_added":445,"independent_discoveries_inferred":False,"baseline_library":baseline_library,"final_library":3732,"final_scoped_results":3487,"pending_questions":245,"baseline_services":281,"final_services":303,"services_added":22,"new_native_rules":0,"new_native_interfaces":0,"native_entrypoint_union":[436,443]},
        "effort":{"protected_total":str(sum_protected),"substantive_total":str(sum_total),"weighted_fraction":str(sum_protected/sum_total),"weighted_percent":float(sum_protected/sum_total*100),"every_campaign_individually_above25_percent":True,"authority":"Common-unit retrospective point estimates; uncertainty and exclusions retained. Aggregate bookkeeping receives no mathematical/source effort credit."},
        "substantive_research_effort":0,"paper_execution_credit":0,
        "qualification":["Clean/pushed facts describe the exact archived observations; this audit creates new files and does not assert that its uncommitted workspace is clean.","Frozen earlier closure/scope pending wording is superseded by later actual-clean and documentary-push receipts, without rewriting historical evidence.","The v8 report metadata collision was repaired by v9; independent AST and hostile checks preserve mathematical validators. The old30 wrapperv1 trajectories and44 repaired-service tests retain separate versions.","All63 broad parents,2272 compound predicates and15 benchmark gates remain open; completed local operands remain inputs.","No public, official, mathematical or Git command was replayed by this final audit. Hash/set/arithmetic checks are documentary only."],
        "authoritative_adoption_recommendations":["Root may adopt this exact final audit and the already accepted batch synthesis as completion of the authorized418–422 campaign scope.","Commit and push the aggregate audit/adoption artifacts, then capture a fresh actual clean HEAD=upstream=live-remote check on that resulting revision.","Only after that fresh check should root complete the existing tool goal. Keep Theory423 unopened and retain the complete89-test successor and every remaining parent."],
        "reference_occurrences":len(CHECKS),"unique_reference_triples":len(CACHE),
        "pin_failures":[x for x in CHECKS if not x["status"].startswith("PASS")],
        "implementation":pin("campaign-code/batch418-422-audit/final_audit_v1.py")
    }
    if not all(batch_checks.values()):
        print(json.dumps({"status":result["status"],"batch_failures":[k for k,v in batch_checks.items() if not v],"campaign_failures":{str(c["campaign"]):[k for k,v in c["checks"].items() if not v] for c in campaign_reports},"pin_failures":result["pin_failures"]},indent=2))
        return
    result["reference_checks"]=write_new("final-receipt-pin-checks-v1.json",{"schema":"Batch418422FinalReceiptPinChecks-v1","checks":CHECKS})
    out=write_new("final-scope-audit-v1.json",result)
    print(json.dumps({"status":result["status"],"report":out,"reference_checks":result["reference_checks"],"reference_occurrences":len(CHECKS),"unique_reference_triples":len(CACHE),"goal_complete":False},indent=2))


if __name__ == "__main__":
    main()
