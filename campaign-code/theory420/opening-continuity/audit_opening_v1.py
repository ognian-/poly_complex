"""Independent, read-only administrative check of the frozen Theory420 routing.

Writes only its own receipt. It performs no mathematical/source execution.
"""
import collections
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
ADVISORY = "campaign-code/theory420/root/opening-routing-advisory-v1.json"
BASELINE = "191b700b93f7664efd79846b702bb1d4b70f29a7"
cache, manifests, pointers, checks = {}, {}, set(), []


def load(path):
    if path not in cache:
        raw = (ROOT / path).read_bytes()
        cache[path] = json.loads(gzip.decompress(raw) if path.endswith(".gz") else raw)
    return cache[path]


def check(name, condition, detail=None):
    checks.append(dict(check=name, passed=bool(condition), **({"detail": detail} if detail is not None else {})))


def manifest(m):
    key = (m["path"], m["sha256"], m["bytes"])
    if key not in manifests:
        raw = (ROOT / m["path"]).read_bytes()
        manifests[key] = len(raw) == m["bytes"] and hashlib.sha256(raw).hexdigest() == m["sha256"]
    return manifests[key]


def resolve(ref):
    assert manifest(ref["manifest"]), ref
    value = load(ref["manifest"]["path"])
    for part in ref["json_pointer"].split("/")[1:]:
        part = part.replace("~1", "/").replace("~0", "~")
        value = value[int(part)] if isinstance(value, list) else value[part]
    pointers.add((ref["manifest"]["path"], ref["json_pointer"]))
    return value


def walk_refs(obj):
    if isinstance(obj, dict):
        if {"path", "sha256", "bytes"} <= obj.keys():
            manifest(obj)
        if {"manifest", "json_pointer"} <= obj.keys():
            resolve(obj)
        for value in obj.values():
            walk_refs(value)
    elif isinstance(obj, list):
        for value in obj:
            walk_refs(value)


a = load(ADVISORY)
inputs = a["inputs"]
get = lambda key: load(inputs[key]["path"])
portfolio = load(a["root_input_roles"]["successor_portfolio"]["path"])
bindings, routing = get("complete_binding_handoff")["rows"], get("complete_receiver_routing")["rows"]
contexts = get("complete_context_inventory")["contexts"]
discovery = get("new_discovery_handoff")["questions"]
sources = get("source_consumer_probes")["rows"]
followups = get("source_followups")
discussions = get("mandatory_discussion_consumer_results")["rows"]
supplement = get("mandatory_discussion_supplement")["commitments"]
scope, pointer = get("complete_scope"), get("current_pointer")
lifecycle = load(a["root_input_roles"]["local_debt_lifecycle"]["path"])
selected = get("current_root_qualified_records")["records"]
roles = a["role_views"]

walk_refs(a)
check("all_advisory_manifests_and_pointers_resolve", all(manifests.values()))
check("actual_clean_baseline_is_pinned", a["repository_commit"] == BASELINE == a["actual_final_readiness"]["head"] == a["actual_final_readiness"]["remote_head"])
check("complete_89_test_partition", collections.Counter(n for v in roles.values() for n in v["ordinal_list"]) == collections.Counter(range(1, 90)))
check("pending_binding_identity_and_order", len(bindings) == len(routing) == 2272 and all((b["binding_index"], b["commitment_id"], b["facet_id"]) == (r["binding_index"], r["commitment_id"], r["facet_id"]) for b, r in zip(bindings, routing)))
check("full_parent_facet_and_context_universe", len({b["commitment_id"] for b in bindings}) == 63 and len({b["facet_id"] for b in bindings}) == 557 and len(contexts) == 5353)
check("158_completed_inputs_retained_exactly", len(portfolio["completed_literal_inputs"]) == 158 and portfolio["completed_literal_inputs"] == lifecycle["completed_bindings"])
check("all_original_parents_still_pending", len(scope["questions"]) == 63 and all(q["status"] != "complete" for q in scope["questions"]) and all(not b["full_parent_closed"] and not b["full_literal_completion_supported"] for b in bindings))

test_role = {n: role for role, v in roles.items() for n in v["ordinal_list"]}
role_counts = {}
for role, view in roles.items():
    ordinals = set(view["ordinal_list"])
    literal = view["literal_binding_obligations"]
    owned = {i for i, row in enumerate(routing) if row["execution_owner"] == role}
    watched = {i for i, row in enumerate(routing) if ordinals.intersection(row["current_changed_producer_test_ordinals"])}
    peers = owned - watched
    check(role + ":exact_test_references", [resolve(r)["ordinal"] for r in view["tests"]] == view["ordinal_list"])
    check(role + ":exact_historical_ownership_and_current_watches", set(literal["owned_literal_binding_indices"]) == owned and set(literal["watched_literal_binding_indices"]) == watched - owned and set(literal["mandatory_literal_binding_indices"]) == owned | watched)
    check(role + ":peer_only_owned_obligations_retained", {p["current_array_index"] for p in literal["peer_only_owned_bindings"]} == peers)
    for p in literal["peer_only_owned_bindings"]:
        i = p["current_array_index"]
        assert p["historical_owner"] == p["opening_owner"] == role
        assert not p["own_line_execution_inferred"]
        assert resolve(p["exact_binding"]) == bindings[i]
        assert resolve(p["exact_routing"]) == routing[i]
        assert set(p["current_producer_roles"]) == {test_role[n] for n in routing[i]["current_changed_producer_test_ordinals"]}
        assert [resolve(t)["ordinal"] for t in p["current_producer_tests"]] == p["current_producer_test_ordinals"] == routing[i]["current_changed_producer_test_ordinals"]
    expected_d = {(q["id"], int(n)) for q in discovery for n in q["declared_primary_next_questions_by_consumer"] if int(n) in ordinals}
    actual_d = {(r["discovery_id"], r["consumer_test_ordinal"]) for r in view["complete_current_discovery_consumers"]}
    check(role + ":exact_discovery_partition", expected_d == actual_d and len(actual_d) == len(view["complete_current_discovery_consumers"]))
    expected_s = {(r["source_kind"], str(r["source_id"]), r["consumer_test_ordinal"]) for r in sources if r["consumer_test_ordinal"] in ordinals}
    actual_s = {(r["source_kind"], str(r["source_id"]), r["consumer_test_ordinal"]) for r in view["complete_source_consumers"]}
    check(role + ":exact_source_partition", expected_s == actual_s and len(actual_s) == len(view["complete_source_consumers"]))
    check(role + ":source_pointer_identity", all((r["source_kind"], r["source_id"], r["consumer_test_ordinal"]) == tuple(resolve(r["full_record"])[k] for k in ["source_kind", "source_id", "consumer_test_ordinal"]) for r in view["complete_source_consumers"]))
    expected_disc = {(r["persistent_question_id"], r["consumer_test_ordinal"]) for r in discussions if r["consumer_test_ordinal"] in ordinals}
    actual_disc = {(resolve(r["full_record"])["persistent_question_id"], r["test_ordinal"]) for r in view["complete_discussion_consumers"]}
    check(role + ":exact_discussion_partition", expected_disc == actual_disc and len(actual_disc) == len(view["complete_discussion_consumers"]))
    role_counts[role] = dict(tests=len(ordinals), owned=len(owned), current_producer_matches=len(watched), watched_outside_owned=len(watched-owned), mandatory=len(owned | watched), peer_only_owned=len(peers), discovery_consumers=len(actual_d), source_consumers=len(actual_s), discussion_consumers=len(actual_disc))

check("discovery_1004_identities_5474_consumers", len(discovery) == len({q["id"] for q in discovery}) == 1004 and sum(len(q["declared_primary_next_questions_by_consumer"]) for q in discovery) == 5474)
check("discovery_consumer_tests_match_current_questions", all(set(map(int, q["declared_primary_next_questions_by_consumer"])) == set(q["tests"]) and (q.get("all_historical_questions_and_guards_preserved") or (q.get("full_new_question_and_guards") and q.get("full_primary_discovery") and q.get("original_question_preserved"))) and not q["whole_parent_closed"] for q in discovery))
expected_sources = {(kind, str(s[identity]), n) for kind, array, identity in [("literal", "source_actions", "source_action_ordinal"), ("supplemental", "additional_source_followups", "id")] for s in followups[array] for n in s.get("candidate_successor_test_ordinals", s.get("consumer_test_ordinals", []))}
actual_sources = {(r["source_kind"], str(r["source_id"]), r["consumer_test_ordinal"]) for r in sources}
previous_sources = load(sources[0]["full_inherited_source_consumer"]["manifest"]["path"])["rows"]
updates = load(get("source_consumer_probes")["current_source_updates"]["path"])["rows"]
inherited_plus_updates = {(r["source_kind"], str(r["source_id"]), r["consumer_test_ordinal"]) for r in previous_sources} | {(r["source_kind"], str(r["source_id"]), n) for r in updates for n in r["consumer_test_ordinals"]}
check("173_source_identities_1131_complete_consumers", len(followups["source_actions"]) == 46 and len(followups["additional_source_followups"]) == 127 and len({p[:2] for p in actual_sources}) == 173 and len(sources) == len(actual_sources) == 1131 and expected_sources <= actual_sources and actual_sources == inherited_plus_updates)
expected_disc = {(s["persistent_question_id"], n) for s in supplement for n in s["consumer_test_ordinals"]}
actual_disc = {(r["persistent_question_id"], r["consumer_test_ordinal"]) for r in discussions}
check("five_discussions_54_exact_consumers_and_original_predicates", len(supplement) == 5 and len(discussions) == len(actual_disc) == 54 and actual_disc == expected_disc and all(resolve(r["full_original_question"])["success_predicate"] == r["full_original_success_predicate"] and not r["persistent_question_closed"] for r in discussions))
canonical = lambda xs: {json.dumps(x, sort_keys=True) for x in xs}
carry = a["discussion_carry"]
check("historical_union_current_discussion_carry", canonical(carry["historical_consumed_discussion_supplements"]) == canonical(scope.get("historical_consumed_discussion_supplements", []) + scope.get("consumed_discussion_supplements", [])) and canonical(carry["consumed_discussion_supplements"]) == canonical(pointer.get("pending_discussion_supplements", [])))

check("literal_predicates_and_original_guard_records_retained", all(b["original_question"] and b["original_completion_test"] and b["original_parent_question"] and b["original_parent_completion_test"] and b["original_question_ref"].get("json_pointer") and b["literal_question_and_guard_input"].get("full_record_preserved") for b in bindings))
check("all_bindings_apply_current_completed_operand_precedence", all(b["original_required_producer_is_historical_and_current_completed_inputs_take_precedence"] for b in bindings) and all(r["current_operative_qualification"]["completed_same_operands_supersede_stale_missing_prose_globally"] for r in routing))
check("all_source_and_discovery_consumers_apply_current_precedence", all(r["current_operative_qualification"]["completed_same_operands_supersede_stale_missing_prose_globally"] and r["source_specific_original_question_preserved"] for r in sources) and all(q["current_operative_qualification"]["completed_same_operands_supersede_stale_missing_prose_globally"] and all(v.get("completed_same_operands_are_inputs") or (v.get("consumer_map_not_inferred") and v.get("current_qualified_discovery_question") and v.get("full_original_new_question")) for v in q["declared_primary_next_questions_by_consumer"].values()) for q in discovery))
check("89_tests_keep_current_completed_inputs_and_exact_residuals", all(t["completed_results_are_inputs"] and t["historical_missing_operands_are_inputs_not_reasserted"] and not t["replay_completed_proofs_as_new_work"] and t["current_exact_residuals"] and t["current_qualified_guards"] and t["full_inherited_question_and_guards_ref"]["full_record_preserved"] for t in portfolio["tests"]))
check("current_binding_completed_and_missing_references_are_separate", all([resolve(r) for r in b["current_completed_scoped_inputs"]] == [selected[n-1]["statement"] for n in b["current_changed_producer_test_ordinals"]] and [resolve(r) for r in b["exact_current_missing_interfaces"]] == [selected[n-1]["remaining_operand"] for n in b["current_changed_producer_test_ordinals"]] for b in bindings))

# Verify the exact frozen question and context targets, without recursively
# replaying historical research or reading any paper corpus.
for b in bindings:
    for key in ["original_question_ref", "literal_question_and_guard_input", "historical_binding"]:
        resolve(b[key])
for q in discovery:
    if "historical_discovery" in q:
        resolve(q["historical_discovery"])
check("all_exact_literal_and_historical_discovery_question_targets_resolve", True)
check("no_manifest_digest_mismatch", all(manifests.values()))
check("administrative_and_advisory_authority_only", a["automatic_promotions"] == a["mathematical_execution_credit"] == a["source_execution_credit"] == 0 and not a["root_adjudicated"] and not a["successor_opened"])

receipt = dict(schema="Theory420IndependentOpeningContinuityAudit-v1", status="PASS" if all(c["passed"] for c in checks) else "FAIL", baseline_commit=BASELINE, audited_manifest=dict(path=ADVISORY, bytes=(ROOT / ADVISORY).stat().st_size, sha256=hashlib.sha256((ROOT / ADVISORY).read_bytes()).hexdigest()), checks=checks, role_partition_counts=role_counts, verified_unique_manifest_count=len(manifests), resolved_unique_pointer_count=len(pointers), inherited_counts=a["inherited_counts"], mathematical_execution_credit=0, source_execution_credit=0, automatic_promotions=0, root_adjudicated=False, global_file_writes=0, limitations=["Administrative continuity audit; no mathematical truth or substantive attempt credit is inferred.", "Current completion precedence is checked structurally against exact selected-record statement/residual fields; this does not re-adjudicate their mathematics.", "This freezes the routing advisory; root opening scope and actual peer execution require later operational checks."], actionable_handoff=["Adopt all six role views including historical-owner peer-only obligations; current producer roles do not replace execution ownership.", "Retain historical union current discussion supplements and all five original predicates/54 consumers when publishing the opening scope.", "Keep 158 completed local bindings as inputs, all 2272 pending literal bindings, and exact current completed statement/residual separation.", "Do not claim substantive execution from this audit or from role distribution."])
(OUT / "advisory-v1.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
print(json.dumps({"status": receipt["status"], "checks": len(checks), "failures": [c for c in checks if not c["passed"]], "role_counts": role_counts, "manifest_count": len(manifests), "pointer_count": len(pointers)}, indent=2))
