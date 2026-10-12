"""Advisory Theory387 capture and complete assignments; root alone opens/adopts."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import importlib.util
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "41e7f581721a6115b1001485f7c8d9141022e03d"
LANES = ("integral-history", "geometry", "analytic")

def require(ok, message):
    if not ok:
        raise ValueError(message)

def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode()

def pin(path):
    path = Path(path)
    target = (ROOT / path).resolve()
    require(target.is_relative_to(ROOT), "Uncontained input")
    raw = target.read_bytes()
    return dict(path=str(target.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def read(ref):
    require(pin(ref["path"]) == {k: ref[k] for k in ("path", "bytes", "sha256")}, "Changed pin " + ref["path"])
    return json.loads((ROOT / ref["path"]).read_bytes())

def freeze(name, value, raw=False):
    data = value if raw else canonical(value)
    target = OUT / name
    require(len(data) < 100_000_000, "Git artifact cap")
    target.parent.mkdir(parents=True, exist_ok=True)
    require(not target.exists() or target.read_bytes() == data, "Frozen artifact changed " + name)
    target.write_bytes(data)
    return pin(target.relative_to(ROOT))

def test_lane(index, test):
    if test["primary_lane"] != "root":
        return test["primary_lane"]
    return "analytic" if index + 1 in (26, 27) else "integral-history" if index + 1 == 51 else "geometry"

def main():
    require(subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip() == BASELINE, "Opening HEAD changed")
    pointer_raw = subprocess.check_output(["git", "show", BASELINE + ":research-frontier-current.json"], cwd=ROOT)
    pointer = json.loads(pointer_raw)
    predecessor_pointer = freeze("predecessor-pointer-at-baseline-v1.json", pointer_raw, raw=True)
    require(pointer["active_campaign"] == 386 and pointer["active_campaign_status"] == "actual-clean-closed", "Wrong predecessor")
    scope_ref = pointer["commitment_scope"]
    scope = read(scope_ref)
    supplement_ref, = pointer["pending_discussion_supplements"]
    supplement = read(supplement_ref)
    require(supplement["base_scope"] == scope_ref and supplement["opening_integration_required"], "Discussion does not extend exact scope")
    goal = pin("theory387-goal-v1.json")
    require(read(goal)["goal"]["status"] == "active", "Current goal not active")
    closure = read(pointer["actual_clean_closure"])
    require(closure["campaign"] == 386 and closure["clean_tree"] is True, "Predecessor lacks clean observation")
    subprocess.run(["git", "merge-base", "--is-ancestor", closure["synthesis_commit"], BASELINE], cwd=ROOT, check=True)
    ledger_ref = pin("discovery-frontier/commitments-v1.jsonl")
    ledger_raw = (ROOT / ledger_ref["path"]).read_bytes()
    frontier = read(pointer["frontier_manifest"])
    historical_prefix = frontier["event_prefix"]
    historical_raw = ledger_raw[:historical_prefix["bytes"]]
    require(sha256(historical_raw).hexdigest() == historical_prefix["sha256"], "Historical ledger prefix changed")
    historical_events = len(historical_raw.splitlines())
    opening_events = len(ledger_raw.splitlines())
    require(historical_events == frontier["event_count"] == scope["opening_event_count"] == 2116, "Historical count")
    suffix = [json.loads(line) for line in ledger_raw[len(historical_raw):].splitlines()]
    require(opening_events == 2117 and len(suffix) == 1, "Unreviewed ledger suffix")
    require(suffix[0]["sequence"] == 2117 and suffix[0]["event"] == "change" and supplement_ref in suffix[0]["evidence"], "Wrong discussion suffix")
    require(frontier["successor"] == scope_ref, "Historical successor changed")
    pub_ref = pointer["active_publication"]
    pub = read(pub_ref)
    roles_ref = pub["root_input_versions"]
    roles = read(roles_ref)
    for ref in roles["inputs"].values():
        read(ref)
    require(roles["root_adjudicated"] is True and roles["automatic_promotions"] == 0, "Current root roles")
    portfolio_ref = roles["inputs"]["successor_portfolio"]
    portfolio = read(portfolio_ref)
    whole_ref = pin("campaign-code/theory386/root/successor-whole-view-assignment-v1.json")
    whole = read(whole_ref)
    view = read(scope["operative_binding_view"])
    life = read(scope["local_debt_lifecycle"])
    operative = {tuple(x) for x in view["operative_pairs"]}
    done = {tuple(x) for x in view["completed_local_pairs"]}
    historical = {tuple(x) for x in view["all_historical_pairs"]}
    require(not operative & done and operative | done == historical, "Binding partition")
    require(done == {(r["commitment_id"], r["facet_id"]) for r in life["completed_bindings"]}, "Exact completed inputs")
    counts = dict(parents=len(scope["questions"]), facets=len({f for _, f in operative}), bindings=len(operative), completed_inputs=len(done), contexts=sum(len(q["current_facet_receiver_interpretations"]) for q in scope["questions"]), source_actions=sum(len(q.get("accepted_pending_source_actions_from_theory368", [])) for q in scope["questions"]), new_prior_scoped_clauses=life["new_completed_scoped_clauses"], newest_root_successor_tests=len(portfolio["tests"]))
    require(counts == dict(parents=63, facets=556, bindings=2290, completed_inputs=94, contexts=5307, source_actions=46, new_prior_scoped_clauses=48, newest_root_successor_tests=54), "Unexpected complete inventory")
    require({(r["commitment_id"], r["facet_id"]) for r in whole["operative_binding_assignments"]} == operative, "Whole assignment not current")
    require(set(supplement["cross_line_parent_ids"]) <= set(scope["carried_commitment_ids"]), "Supplement invents parent")
    require({(r["commitment_id"], r["facet_id"]) for r in supplement["existing_bindings"]} <= operative, "Supplement loses exact binding")
    prior_bundle_ref = portfolio["complete_assignment_bundle"]
    prior_bundle = read(prior_bundle_ref)
    prior_assignment = read(next(iter(prior_bundle["assignments"].values())))
    docs = dict(latest_complete_coverage=pointer["current_receiver_coverage"], latest_residual_decisions=roles["inputs"]["residual_decisions"], latest_residual_handoff=roles["inputs"]["residual_handoff"], latest_scoped_records=pub["records"], latest_successor_test_portfolio=portfolio_ref, latest_authoritative_input_roles=roles_ref, latest_selected_input=roles["inputs"]["selected_records"], latest_reviewed_mathematics=roles["inputs"]["reviewed_mathematics"], latest_record_assembly=roles["inputs"]["record_assembly"], latest_additive_analytic_qualifications=portfolio["additive_analytic_source_qualifications"], latest_additive_geometry_qualifications=portfolio["additive_geometry_review_qualifications"], latest_special_stein_qualification=portfolio["special_stein_facet_qualification"], latest_source_association_correction=pin("campaign-code/theory386/root/source-association-completion-v1.json"), latest_source_precision=pin("campaign-code/theory386/root/source-residual-precision-v1.json"), latest_source_adjuncts=portfolio["current_source_adjuncts"], latest_coverage_precedence=portfolio["current_coverage_precedence"])
    spec = dict(campaign=387, predecessor_scope=scope_ref, execution_scope=scope_ref, previous_inventory=prior_bundle["inventory"], ownership_crosswalk=prior_assignment["assignment_crosswalk"], current_adjudication_documents=docs)
    work_ref = pin("theory386-work-evidence-manifest-v1.json")
    works = read(work_ref)
    registry = read(pub["checked_service_registry"])
    search = read(pointer["operational_search"])
    capture = dict(schema="StandaloneCampaignPreparation-v1", campaign=387, previous_campaign=386, successor_campaign=388, automatic_promotions=0, root_opening_required=True, root_adjudicated=False, successor_opened=False, goal_complete=False, campaign_goal=goal, repository_commit=BASELINE, actual_predecessor_closure=pointer["actual_clean_closure"], predecessor_pointer=predecessor_pointer, predecessor_pointer_original_path="research-frontier-current.json", complete_predecessor_scope=scope_ref, previous_bundle=prior_bundle_ref, ledger_prefix=ledger_ref, ledger_events=opening_events, historical_closed_ledger_prefix=historical_prefix, historical_closed_ledger_events=historical_events, discussion_extension=dict(accepted_supplements=[supplement_ref], exact_suffix_events=suffix, no_new_parent_or_facet=True, historical_prefix_unchanged=True, opening_integration_required=True), historical_metadata_qualification="Theory386 is complete. Its frontier manifest retains opening counts2298/557/86 and closed ledger2116; current exact operative view/lifecycle give2290/556/94, and the authorized discussion adds event2117. Those historical fields must not be silently rewritten or used as current counts. Frozen inner reference_documents remain their own historical namespace.", counts=counts, previous_publication=pub_ref, previous_work_manifest=work_ref, first_work_number=max(int(r["path"][5:-3]) for r in works["works"]) + 1, previous_checked_service_count=len(registry["services"]), checked_service_prefix=pub["checked_service_registry"], previous_frontier_manifest=pointer["frontier_manifest"], next_manifest_version=int(Path(pointer["frontier_manifest"]["path"]).stem.split("-v")[1]) + 1, current_manual=pointer["current_manual"], current_search=pointer["operational_search"], current_root_input_versions=roles_ref, search_counts=dict(total=pub["cumulative_reviewed_records"], scoped=pub["cumulative_scoped"], pending=pub["cumulative_pending"], native_rules=search["runtime_revision"]["native_rules"], native_interfaces=search["runtime_revision"]["native_interfaces"]), inventory_spec=spec, accepted_discussion_supplements=[supplement_ref], preparation_scope="Evidence addressing only; no mathematical execution, source consumption, search, admission, ledger write, authoritative opening or goal transition.")
    capture_ref = freeze("predecessor-capture-v1.json", capture)
    freeze("input-spec-v1.json", spec)
    deps = json.loads((ROOT / "campaign-code/theory386/continuity-prep/dependencies-v1.json").read_bytes())
    freeze("dependencies-v1.json", deps)
    for name in ("read_successor_inventory_draft_v1", "build_successor_inventory_draft_v1"):
        ref = deps[name]
        require(pin(ref["path"]) == ref, "Changed portable inventory dependency")
        modspec = importlib.util.spec_from_file_location(name, ROOT / ref["path"])
        module = importlib.util.module_from_spec(modspec)
        sys.modules[name] = module
        modspec.loader.exec_module(module)
    bundle_ref = sys.modules["build_successor_inventory_draft_v1"].build_inventory(**spec, output_dir=OUT / "generated", repo_root=ROOT)
    freeze("bundle-pin-v1.json", bundle_ref)
    freeze("adapter-input-v1.json", dict(schema="CurrentCampaignInventoryAdapter-v1", campaign=387, previous_campaign=386, capture=capture_ref, bundle=bundle_ref, root_adjudicated=False, automatic_promotions=0))
    tests = portfolio["tests"]
    owned_tests = {lane: [i for i, t in enumerate(tests) if test_lane(i, t) == lane] for lane in LANES}
    assignment_refs = {}
    covered = {(r["commitment_id"], r["facet_id"]) for t in tests for r in t["existing_bindings"]} & operative
    for lane in LANES:
        indices = owned_tests[lane]
        parents = [r for r in whole["parent_assignments"] if r["primary_lane"] == lane]
        bindings = [r for r in whole["operative_binding_assignments"] if r["primary_lane"] == lane]
        sources = [r for r in whole["source_action_assignments"] if r["primary_lane"] == lane]
        related = sorted({j for i in indices for j in tests[i]["source_action_ordinals"]})
        payload = dict(schema="Theory387CompleteLaneAssignmentCandidate-v1", authority="Advisory complete assignment; no execution or admission", automatic_promotions=0, lane=lane, inputs=dict(portfolio=portfolio_ref, whole_view=whole_ref, exact_scope=scope_ref, current_capture=capture_ref, current_inventory=bundle_ref, supplement=supplement_ref), historical_reference_documents_unchanged=whole["reference_documents"], current_adjudication_documents=docs, all_qualification_fields_from_parent_manifest_required=True, test_ordinals_one_based=[i + 1 for i in indices], tests=[dict(original_ordinal=i + 1, assigned_primary_lane=lane, original_test=tests[i]) for i in indices], original_parent_assignments=parents, original_binding_assignments=bindings, original_literal_source_action_assignments=sources, owned_global_source_action_ordinals=[r["inventory_ordinal"] for r in sources], dependent_global_source_action_ordinals=related, complete_historical_contexts=whole["all5307_historical_contexts"], completed_inputs=whole["completed_whole_inputs"], all_original_completion_tests_guards_and_residuals_retained=True, parent_or_test_context_is_not_binding_execution=True, exact_changed_input_receiver_pass_required=True, source_only_reading_or_assignment_credit=False, postchange_cross_lane_revisits_required=True, new_metric_extensions=([dict(supplement_test_ordinal=1, exact_test=supplement["next_test"][0]), dict(supplement_test_ordinal=2, exact_test=supplement["next_test"][1])] if lane == "integral-history" else [dict(supplement_test_ordinal=3, exact_test=supplement["next_test"][2])] if lane == "analytic" else []), metric_cross_lane_dependency=("Produce exact marked Gram/CM, incidence and transport data; send actual adapters and collisions to analytic and geometry." if lane == "integral-history" else "Receive actual metric profiles; test Gamma/volume and coefficient guards, then return any actual compiler-compatible tensor." if lane == "analytic" else "Consume actual metric or attachment producers only through explicit marked algebraic/geometric maps; test compiler pruning/obstruction or a realizable construction, retaining H1/cycle effectivity debt."))
        assignment_refs[lane] = freeze("assignment-" + lane + "-v1.json", payload)
    ownership = dict(schema="Theory387CompleteAssignmentCandidate-v1", root_adoption_required=True, automatic_promotions=0, capture=capture_ref, whole_view=whole_ref, portfolio=portfolio_ref, supplement=supplement_ref, assignments=assignment_refs, counts=counts, test_ownership={lane: [i + 1 for i in indices] for lane, indices in owned_tests.items()}, original_binding_ownership=dict(Counter(r["primary_lane"] for r in whole["operative_binding_assignments"])), original_source_ownership=dict(Counter(r["primary_lane"] for r in whole["source_action_assignments"])), all54_tests_exactly_once=True, all2290_literal_bindings_exactly_once=True, all46_literal_source_actions_exactly_once=True, direct_tests_cover_live_bindings=len(covered), other_live_bindings_still_require_actual_receiver_pass=len(operative - covered), unchanged_qualifications={k: whole[k] for k in ("additive_analytic_source_qualifications", "additive_geometry_review_qualifications", "source_precision_qualifications", "special_stein_facet_qualification", "separately_scoped_source_adjuncts", "root_postchange_peer_applications")}, source_action_dependent_test_owners=[dict(ordinal=r["inventory_ordinal"], literal_owner=r["primary_lane"], commitment_id=r["commitment_id"], dependent_tests=[dict(ordinal=i + 1, id=t["id"], assigned_lane=test_lane(i, t)) for i, t in enumerate(tests) if r["inventory_ordinal"] in t["source_action_ordinals"]], original_literal_action=r) for r in whole["source_action_assignments"]])
    assignment_ref = freeze("complete-assignment-v1.json", ownership)
    overlay = dict(schema="Theory387ExtendedScopeCandidateOverlay-v1", authority="Advisory overlay; root adoption and baseline still required", root_adopted=False, automatic_promotions=0, base_scope=scope_ref, actual_opening_commit=BASELINE, opening_event_count=opening_events, opening_prefix={k: ledger_ref[k] for k in ("bytes", "sha256")}, historical_closed_ledger_prefix=historical_prefix, historical_closed_ledger_events=historical_events, accepted_discussion_supplements_for_theory387=[supplement_ref], discussion_supplement_integration=dict(status="candidate-merged-awaiting-root-adoption", all_three_exact_tests_retained=True, existing_test_ids=supplement["existing_successor_test_ids"], all_hostile_controls_retained=supplement["hostile_controls"], all_other_literal_obligations_remain_mandatory=True), complete_assignment=assignment_ref, current_goal=goal, primary_frontier="Extend all54 predecessor tests and every literal inherited receiver, with exact Work2 and native-cell metric/Gram/Cayley-Menger profiles, period-carrier Gamma/volume adapters, metric transport and fold residuals, and discovery-driven compiler connections through actual marked maps.", new_user_extension="Integrate reviewed useful metric constructions and guarded obstructions into typed search, discover further cross-line relations including geometric compiler, and retain all new unfinished producers in the complete Theory388 handoff.", questions_unchanged=True, mathematical_execution_claimed=False)
    overlay_ref = freeze("extended-scope-overlay-v1.json", overlay)
    candidate = dict(scope)
    candidate.update(scope_id="theory387-complete-execution-scope-candidate-v1", campaign="Theory387", campaign_index=387, opening_event_count=opening_events, opening_prefix=overlay["opening_prefix"], execution_status="Candidate extended complete scope; root opening required", root_adopted=False, root_finalization_pending=True, successor_opened=False, parent_complete_scope=scope_ref, actual_clean_baseline_commit=BASELINE, active_goal=goal, goal_complete=False, goal_scope_achieved=False, primary_frontier=overlay["primary_frontier"], accepted_discussion_supplements_for_theory387=[supplement_ref], theory387_discussion_integration=overlay_ref, theory387_candidate_assignment=assignment_ref, candidate_operational_metadata_precedence="Only Theory387 candidate overlay supplies proposed current metadata. All inherited operating labels remain historical until root freezes fresh baseline, blind packet, scope and paper allocation.")
    candidate_ref = freeze("extended-execution-scope-candidate-v1.json", candidate)
    require(candidate["questions"] == scope["questions"], "Question mutation")
    freeze("validation-v1.json", dict(schema="Theory387AdvisoryPreparationValidation-v1", automatic_promotions=0, capture=capture_ref, complete_assignment=assignment_ref, overlay=overlay_ref, candidate_scope=candidate_ref, counts=counts, historical_events=historical_events, opening_events=opening_events, questions_unchanged=True, historical_namespaces_preserved=True, original_sources_unchanged=True, completed_inputs_consumed_not_reopened=True, test_partition_complete=sorted(i for v in owned_tests.values() for i in v) == list(range(54)), no_mathematical_execution=True, no_global_mutations=True))
    print(json.dumps(dict(capture=capture_ref, assignment=assignment_ref, candidate_scope=candidate_ref, counts=counts, test_counts={k: len(v) for k, v in owned_tests.items()}, direct_live_bindings=len(covered), additional_live_bindings=len(operative - covered)), sort_keys=True))

if __name__ == "__main__":
    main()
