"""Root one-shot complete successor after final activated-backend probes exist.

The original ledger prefix and all full questions are immutable. Local successes
are integrated evidence, rather than invitations to replay completed work.
"""
import json
from copy import deepcopy
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, sha256=sha256(raw).hexdigest(), bytes=len(raw))


def write(path, value):
    target = ROOT / path
    assert not target.exists(), path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def union(*lists):
    result, seen = [], set()
    for values in lists:
        for value in values:
            key = json.dumps(value, sort_keys=True, separators=(",", ":"))
            if key not in seen:
                seen.add(key)
                result.append(deepcopy(value))
    return result


opening = read("campaign-code/theory360/execution-scope.json")
adjudication = read("theory360-commitment-adjudication-v3.json")
rows = {r["commitment_id"]: r for r in adjudication["rows"]}
runtime = "campaign-code/theory360/review/runtime/active/"
required = [runtime + path for path in (
    "profiles-receipt.json", "native-hostile-receipt.json", "intent-controls.json",
    "original-questions-receipt.json", "current69-policy-receipt.json",
    "conditioned-halo.json", "manual-recipes-receipt.json", "mechanism-receipt.json",
    "current-metadata-receipt.json", "registry.json")]
assert all((ROOT / p).is_file() for p in required), "Actual current passes required"
q = read(runtime + "original-questions-receipt.json")
assert q["original_full_questions"] == 63 and len(q["queries"]) == 63
assert q["exact_original_questions_not_replaced"] and q["source_context_associations_conserved"]
assert q["current_backend"] == "theory360_live_search_current_v2"
assert q["native_checker_calls"] == 0 and not q["full_parent_closure_claimed"]
by_question = {r["commitment_id"]: r for r in q["queries"]}
assert set(by_question) == set(opening["carried_commitment_ids"]) == set(rows)
profiles = read(runtime + "profiles-receipt.json")
assert len(profiles["profiles"]) == 10
assert all(p["status"] == "constructed" and p["checker_calls"] == 1 for p in profiles["profiles"])
assert len(profiles["controls"]) == 30 and all(p["rejected"] for p in profiles["controls"])
recipes = read(runtime + "manual-recipes-receipt.json")
assert len(recipes["commands"]) == 9 and all(p["exit_code"] == 0 for p in recipes["commands"])
policy = read(runtime + "current69-policy-receipt.json")
assert policy["equal_limit_episodes"] == 189 and len(policy["comparisons"]) == 63
assert policy["native_constructor_calls"] == 0 and not policy["learned_training"]
halo = read(runtime + "conditioned-halo.json")
assert len(halo["clients"]) == 4 and halo["hard_gates"] == 15 and halo["global_targets"] == 4
assert halo["unchanged_client_spec_guard_and_residual_bytes"] and halo["all_inherited_signatures_unchanged"]
assert all(c["hard_discharges"] == 0 and not c["typed_trigger"] for c in halo["clients"])
mechanisms = read(runtime + "mechanism-receipt.json")
assert all(mechanisms[k]["rejected"] for k in ("missing_pin", "stale_pin", "pin_after_events"))
metadata = read(runtime + "current-metadata-receipt.json")
assert metadata["mathematical_rows_added"] == metadata["mathematical_rows_rewritten"] == 0
assert metadata["actual_registry_records"] == 69 and metadata["actual_registry_interface_count"] == 30
assert all(read(p)["automatic_promotions"] == 0 for p in required)
raw = (ROOT / "discovery-frontier/commitments-v1.jsonl").read_bytes()
assert len(raw.splitlines()) == opening["opening_event_count"] == 292
assert sha256(raw).hexdigest() == opening["opening_prefix"]["sha256"]
events = [json.loads(line) for line in raw.splitlines()]
publication = [pin(p) for p in ("theory360-publication.json", "theory360-current-context-publication.json")]
activation = [pin(p) for p in ("theory360-native-activation.json", "theory360-current-context-activation.json")]
events.append(dict(
    schema="ResearchCommitmentEvent-v1", sequence=len(events) + 1,
    event="change", scope_id=opening["scope_id"],
    reason="New actual period/weight/deck, coupled Work2/nonabelian, original-clock Mellin, complex support, source and EML constructions activated before all63 current original-question probes",
    changes=dict(lines=sorted({line for r in opening["questions"] for line in r["lines"]}),
                 inputs=["full84actualperiods; producerindex729; pureweightindex3^73",
                         "balanced13parameter two-star Hall cone and actualD8 integralcover/filtration",
                         "originalclock complexmomentstrip and scalar/Bochner Mellin inversion",
                         "complexSchmidt2 support-log and infiniteinitialentropyproduction",
                         "crystallinepoint derivedtorsion, cubeconditionallaw, intrinsiclocalgroupoid and EMLmacro",
                         "69bindings,81sourceidentities,62physicalpaths and finalcurrentmetadata"],
                 commitment_ids=opening["carried_commitment_ids"]),
    evidence=publication + activation + [pin(runtime + "original-questions-receipt.json")],
    automatic_promotions=0))

# These two successor refinements consume independently reconstructed facts.
# All original actions and historical advice remain separately frozen below.
action_refinements = {
    "ricci-spectral-rdic-bridge": "Consume the proved repeated-eigenvalue rotation invariance of spectral functions and fixed-state weighted heat/logdet. Construct an actual geometric form/measure-to-normalized-RDIC algebra/state/domain map; test an additional noncommuting attachment observer or changed state with its exact carrier guards. Repeating spectral rotation alone supplies no bridge.",
    "retained-splitting-parallel-transfer": "Consume the new index3^73 obstruction to integral deck-equivariant pure-weight splitting alongside the index2^11 and index3^10 examples and the filtered2x2 hostile. Construct the actual parallel comparison maps and track dependence on retained complements; ordinary integral complements still exist. Seek a genuine equivariant repair or bounded obstruction without replacing full complement fibres by taxonomy.",
}
debt_refinements = {
    "ricci-spectral-rdic-bridge": dict(
        remaining_full_question="An actual same-carrier geometric form/measure and normalized RDIC algebra/state/domain comparison, with any additional attachment observer or state change explicitly retained.",
        exact_missing_operand="Unital algebra/state/domain map on the actual geometric carrier; a noncommuting observer if the proposed detector is not spectral.",
        concrete_new_probe="Compare the retained spectral-invariance result with one supplied noncommuting attachment observer under a literal carrier/state map, checking normalization, zero modes and form domains."),
    "retained-splitting-parallel-transfer": dict(
        remaining_full_question="Actual parallel comparison maps and full complement fibres, including equivariant repair or bounded obstruction for the measured integral pure-weight defect.",
        exact_missing_operand="Actual integral comparison/complement maps preserving the specified deck action; ordinary complements alone do not repair the index3^73 equivariant defect.",
        concrete_new_probe="Transport one explicitly chosen integral complement along an actual comparison and compute its deck-commutation defect, retaining the original choice fibre and earlier coefficient/filtration guards."),
}
attempts = []
successor_questions = []
for old in opening["questions"]:
    cid = old["commitment_id"]
    r, probe = rows[cid], by_question[cid]
    assert probe["original_question"] == old["question"]
    assert probe["literal_source_identity_conserved"] and probe["original_registered_next_action_conserved"]
    assert r["question"] == old["question"] and r["completion_test"] == old["completion_test"]
    assert r["original_registered_next_action"] == old["original_registered_next_action"]
    result = " ".join([r["source_finding"]] + r["actual_new_advances"] + [
        r["receiver_local_adjudication"],
        "Actual finalV2 original-question/source/binding/context probe executed after reviewed activation; the full parent remains partial."])
    evidence = [pin("theory360-commitment-adjudication-v3.json"), pin(runtime + "original-questions-receipt.json"),
                probe["raw"]] + publication + activation
    next_action = action_refinements.get(cid, r["next_action"])
    preserved = {key: union(old.get(key, []), r.get(key, [])) for key in (
        "retained_facets", "retained_guards", "dependencies", "watch_inputs", "watch_lines",
        "source_ids", "source_context_refs", "accepted_source_facets", "accepted_actual_math_facets")}
    for key in ("new_facets_from_theory357", "new_facets_from_theory358", "new_facets_from_theory359", "new_facets_from_theory360"):
        preserved[key] = union(old.get(key, []), r.get(key, []))
    item = deepcopy(old)
    item.update(preserved)
    item.update(status="partial", next_action=next_action,
                root_theory360_next_action=r["next_action"],
                remaining_full_question=r["remaining_full_question"],
                exact_missing_operand=r["exact_missing_operand"],
                concrete_new_probe=r["concrete_new_probe"],
                last_root_result=result, last_attempt_evidence=evidence,
                accepted_cross_facets=union(old.get("accepted_cross_facets", []), r["accepted_cross_facets"]),
                historical_source_context_refs=deepcopy(old["source_context_refs"]),
                integrated_local_advances=union(old.get("integrated_local_advances", []), r["inherited_integrated_local_advances"], r["actual_new_advances"]),
                local_evidence=union(old.get("local_evidence", []), r["proofs"]),
                authority=r["authority"],
                final_root_adjudication=pin("theory360-commitment-adjudication-v3.json"),
                historical_opening_scope=pin("campaign-code/theory360/execution-scope.json"),
                facet_state_note="Historical descriptions and original actions remain immutable. Actual rational84periods, complexsupport, D8 and balancedtwo-star constructions are integrated inputs; their unsupplied integral/general/domain/target maps remain pending. All new parent-attached facets require pursuit; priorities only sequence work.")
    if cid in debt_refinements:
        item["historical_theory360_debt"] = {key: r[key] for key in debt_refinements[cid]}
        item.update(debt_refinements[cid])
    successor_questions.append(item)
    attempt = dict(
        schema="ResearchCommitmentEvent-v1", sequence=len(events) + 1,
        event="attempt", scope_id=opening["scope_id"], commitment_id=cid,
        question_addressed=old["question"], completion_test_addressed=old["completion_test"],
        result=result, outcome="partial", adjudicated_by="root", evidence=evidence,
        next_action=next_action, original_registered_next_action=old["original_registered_next_action"],
        retained_facets=item["retained_facets"], retained_guards=item["retained_guards"],
        dependencies=item["dependencies"], source_ids=item["source_ids"],
        accepted_source_facets=item["accepted_source_facets"],
        accepted_actual_math_facets=item["accepted_actual_math_facets"],
        accepted_cross_facets=item["accepted_cross_facets"],
        new_facets_from_theory360=item["new_facets_from_theory360"],
        integrated_local_advances=item["integrated_local_advances"],
        atlas_disposition=dict(status="published", node="t360-question-" + cid,
                               final_disposition="t360-theory", final_root_adjudication=pin("theory360-commitment-adjudication-v3.json"), actual_full_question_constructor=False,
                               authority=r["authority"]),
        revisit_triggers=union(item["watch_inputs"], item["watch_lines"]),
        watch_inputs=item["watch_inputs"], watch_lines=item["watch_lines"],
        changes=dict(lines=[], inputs=[], commitment_ids=[]), automatic_promotions=0)
    events.append(attempt)
    attempts.append(attempt)

newraw = raw + "".join(json.dumps(e, sort_keys=True) + "\n" for e in events[292:]).encode()
assert len(events) == 356 and len(attempts) == 63
(ROOT / "discovery-frontier/commitments-v1.jsonl").write_bytes(newraw)
successor = deepcopy(opening)
for key in ("baseline", "closure_evidence"):
    successor.pop(key, None)
successor.update(
    scope_id="theory361-complete-successor-v1", execution_status="prospective",
    opening_event_count=len(events), opening_prefix=pin("discovery-frontier/commitments-v1.jsonl"),
    parent_scope=pin("campaign-code/theory360/execution-scope.json"),
    primary_frontier="Consume actual full84period/deck, coupled/nonabelian Work2, originalclock inversion, complexsupport and source-native constructions through their remaining integral, geometric, law/state/domain and cross-line maps, while advancing all63originalquestions and137newparentattachments",
    priority_order=[
        "Primitive actual cycles or family obstruction for index729; integral compactification and index3^73 deck-equivariant weight comparisons; actual characteristic0/CM/KS target maps",
        "Same-carrier marked law/Jacobian/metric/normalized algebra-state-domain maps and intrinsicgroupoid-to-categorical/Floer/closedambient maps",
        "Unbalanced/mixedsign/global Work2 phases; actual D8/cover inputs to general integral H-series/A-filtration, higher nonabelian and exterior comparisons",
        "Actual original-law cells and certified Mellin/Stein/FoxH evaluation; faithful/positive-time complete entropy and diffuse/infinite-domain transfer",
        "Distinct EML primitive pair and stable nongenerator invariant; complete recorder/Fold/history/floor/wholebox chains and semantic-versus-physical clocks",
        "Every retained Rees/Jacobian/definable/building/prismatic/field/filtration/general-filler facet and all newly attached source relations; no priority omission"],
    current_search_configuration=pin("theory360-search-current-v2.json"),
    current_manual=pin("theory360-search-manual-v2.md"),
    questions=successor_questions,
    new_discoveries=dict(queue=pin("theory360-discovery-candidates.json"),
                         admitted=pin("theory360-commitment-adjudication-v3.json"),
                         new_facets=17, existing_parent_attachments=137, new_full_questions=0),
    authority_boundary="Every original question/action/facet/source/guard/dependency/watch survives. Local constructions shrink local debt, not full parents. Ranking/source proximity never promotes; automatic_promotions=0.")
successor_path = "planning/after-theory360/scope-v1.json"
write(successor_path, successor)
md = ["# Complete frontier after Theory360\n",
      "The searchable typed atlas remains the primary deliverable. All 63 original full questions stay partial; their original registration actions, accepted history, 81 source identities, guards, dependencies and watches are conserved. The 17 new facets have 137 explicit parent attachments. Priorities sequence the full scope.\n",
      "Integrated inputs: actual rational full84 cycle/form/deck comparison (producer index729; separate pure-weight splitting index3^73), a balanced13parameter Work2 Hall cone, actual integral D8 filtration and105generator cover, original-clock scalar/Bochner Mellin inversion, genuine complex support-log ancillas, crystallinepoint derivedtorsion, a conditional cube curve law, local symplecticgroupoid and guarded EML exp-pluslog macro. These are not to be replayed as missing producers.\n",
      "The [complete machine scope](planning/after-theory360/scope-v1.json) carries every original facet plus each new relation. Missing target cycles, integral repairs, general phases, same-carrier maps, full histories and analytic domains are executable research questions under their guards. Fresh blind/conditioned four-client halo, corpus readers and verifier-constrained trajectory evaluation recur.\n"]
for item in successor_questions:
    md += ["## " + item["commitment_id"] + "\n", item["question"] + "\n", "Next: " + item["next_action"] + "\n",
           "Full conserved original action, facets, source identities, local evidence, guards, dependencies and watches are in the machine scope.\n"]
next_md = "next-campaign-after-theory360.md"
assert not (ROOT / next_md).exists()
(ROOT / next_md).write_text("\n".join(md))
write("discovery-frontier/manifest-v8.json", dict(
    schema="ResearchFrontierManifest-v8", campaign="Theory360",
    parent_manifest=pin("discovery-frontier/manifest-v7.json"), event_count=len(events),
    event_prefix=pin("discovery-frontier/commitments-v1.jsonl"), questions=78, closed=15, pending=63,
    root_adjudication=pin("theory360-commitment-adjudication-v3.json"),
    publication=publication, scope=pin(successor_path), successor=pin(next_md), automatic_promotions=0))
pointer = read("research-frontier-current.json")
pointer.update(schema="ResearchFrontierCurrent-v6", frontier_manifest=pin("discovery-frontier/manifest-v8.json"),
               scope=pin(next_md), commitment_scope=pin(successor_path),
               closure="python3 apoly/research_commitments.py closure --scope campaign-code/theory360/execution-scope-v2.json",
               validate="python3 apoly/research_commitments.py validate --scope " + successor_path,
               status="Theory360:63substantive and actualpostchange passes;15historicallyclosed63partial;17newfacets137parentattachments;fullconserved successor",
               native_execution_added=True,
               operational_search=pin("theory360-search-current-v2.json"))
(ROOT / "research-frontier-current.json").write_text(json.dumps(pointer, indent=2, sort_keys=True) + "\n")
executed = deepcopy(opening)
executed.update(execution_status="executed", prospective_descriptor=pin("campaign-code/theory360/execution-scope.json"),
                closure_evidence=dict(
                    prospective_search=[pin(runtime + "original-questions-receipt.json"),
                                        pin("campaign-code/theory360/corpus/questions-before-retrieval.json"),
                                        pin(runtime + "current69-policy-receipt.json")],
                    source_mechanisms=[pin("campaign-code/theory360/corpus/packet-freeze.json"),
                                       pin("theory360-source-context-manifest-v2.json"),
                                       pin("theory360-commitment-adjudication-v3.json"),
                                       pin("theory360-mechanism-contracts.json")],
                    atlas_publication=publication, successor_scope=[pin(successor_path)]))
write("campaign-code/theory360/execution-scope-v2.json", executed)
write("theory360-frontier-closure-inputs.json", dict(
    schema="Theory360FrontierClosureInputs-v1", automatic_promotions=0, attempts=63,
    event_count=len(events), new_full_registrations=0, new_facets=17, parent_attachments=137,
    successor=pin(successor_path), execution_scope=pin("campaign-code/theory360/execution-scope-v2.json"),
    original292eventprefix=opening["opening_prefix"], runtime_receipts=[pin(p) for p in required]))
print("APPENDED63actualpostchange attempts;356events;complete63question/137attachment successor")
