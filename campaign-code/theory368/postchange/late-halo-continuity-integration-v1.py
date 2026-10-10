"""Read-only pure scope projection and pending field recipe; no scope install."""
import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "campaign-code/theory368/postchange"
sys.path.insert(0, str(ROOT / "campaign-code/theory368/scope-design"))
from common_v1 import canonical, digest, pin


def module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def read(path):
    return json.loads((ROOT / path).read_bytes())


def save(name, obj):
    target = OUT / name
    assert name.startswith("late-halo-") and not target.exists()
    target.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
    return pin(target)


def full_ref(path, pointer, value):
    return {"manifest": pin(path), "json_pointer": pointer,
            "canonical_sha256": digest(value), "full_record_preserved": True}


prepare_path = "campaign-code/theory368/scope-design/prepare_scope_v1.py"
recipe_code = "campaign-code/theory368/scope-design/successor_recipe_v1.py"
recipe_path = "campaign-code/theory368/postchange/continuity-draft-lossless-recipe-v3.json"
supp_code = "campaign-code/theory368/postchange/publication-supplement-extension-v4.py"
late_code = "campaign-code/theory368/postchange/publication-late-backlog-extension-v3.py"
supp_path = "campaign-code/theory368/postchange/root-supplement-descriptor-v5.json"
late_path = "campaign-code/theory368/postchange/root-late-discovery-backlog-descriptor-v2.json"
admission_path = "campaign-code/theory368/postchange/root-late-discovery-question-admission-v2.json"
subtest_path = "campaign-code/theory368/postchange/root-guarded-successor-subtests-v1.json"
halo_path = "campaign-code/theory368/postchange/root-late-conditioned-halo-adjudication-v1.json"
prepare = module("late_guard_inventory", prepare_path)
recipe = module("late_guard_recipe", recipe_code)
supp_helper = module("late_guard_supp_v4", supp_code)
late_helper = module("late_guard_late_v3", late_code)
base = recipe.materialize(read(recipe_path))
sd = read(supp_path)
supp_projection = {
    "schema": "Theory368RootSourceReopeningSupplement-v2", "adjudicated_by": "root",
    "automatic_promotions": 0, "questions": copy.deepcopy(sd["questions"]),
    "root_review": pin("campaign-code/theory368/postchange/root-supplement-mathematical-review-v1.json"),
    "advisory_projection_only": True
}
combined = supp_helper.extend_successor_questions(base, supp_projection, pin(supp_path))
whole = late_helper.extend_successor_questions(
    combined, read(late_path), pin(late_path), read(admission_path), pin(admission_path),
    lambda path: (ROOT / path).read_bytes())
before = prepare.full_inventory(whole)
pairs = {(fid, cid) for fid, row in before[2].items() for cid in row["parents"]}
assert (len(before[0]), len(before[2]), len(pairs)) == (63, 228, 1035)
subtests = read(subtest_path)
halo = read(halo_path)
assert subtests["new_facets"] == subtests["new_parent_facet_incidences"] == 0

questions = {q["commitment_id"]: (i, q) for i, q in enumerate(whole["questions"])}
latest = {}
for cid, (qi, q) in questions.items():
    for ri, row in enumerate(q["current_facet_receiver_interpretations"]):
        latest[(row["facet_id"], cid)] = (qi, ri, row)

binding_recipes, excluded, attachments, parent_actions = [], [], {}, {}
for si, test in enumerate(subtests["subtests"]):
    assert test["status"] == "pending" and not test["semantic_executable"]
    ref = full_ref(subtest_path, "/subtests/" + str(si), test)
    rows = []
    for fid in test["existing_facet_ids"]:
        for cid in test["parent_ids"]:
            pair = (fid, cid)
            if pair not in pairs:
                excluded.append({"subtest_id": test["id"], "existing_facet_id": fid,
                                 "commitment_id": cid, "reason": "No existing operative pair; carry this parent's subtest through its other already-bound listed facets."})
                continue
            qi, ri, row = latest[pair]
            rows.append({"existing_facet_id": fid, "commitment_id": cid,
                         "predecessor_row_pointer": f"/questions/{qi}/current_facet_receiver_interpretations/{ri}",
                         "predecessor_row_canonical_sha256": digest(row)})
            attachments.setdefault(pair, {"subtests": [], "endpoint_guards": []})["subtests"].append({
                "subtest_id": test["id"], "full_subtest": ref, "completion_test": test["completion_test"],
                "guards": copy.deepcopy(test["guards"]), "status": "pending",
                "authority_class": "guarded-prospective-subtest", "semantic_executable": False,
                "actual_construction_completed": False, "automatic_promotions": 0})
    for cid in test["parent_ids"]:
        support = sorted(r["existing_facet_id"] for r in rows if r["commitment_id"] == cid)
        assert support
        parent_actions.setdefault(cid, []).append({
            "subtest_id": test["id"], "full_subtest": ref,
            "existing_supporting_facet_ids": support,
            "next_action": test["completion_test"], "guards": copy.deepcopy(test["guards"]),
            "status": "pending", "actual_current_watch_execution_claimed": False,
            "semantic_executable": False, "automatic_promotions": 0})
    binding_recipes.append({"subtest_id": test["id"], "full_subtest": ref,
                            "valid_existing_pairs": rows, "valid_pair_count": len(rows)})

endpoint_recipes = []
for ai, guard in enumerate(halo["successor_guard_addenda"]):
    fid, cid = guard["facet_id"], guard["commitment_id"]
    pair = (fid, cid)
    assert pair in pairs
    qi, ri, row = latest[pair]
    assert questions[cid][1]["completion_test"] == guard["completion_test_unchanged"]
    ref = full_ref(halo_path, "/successor_guard_addenda/" + str(ai), guard)
    record = {"guard_id": "endpoint-constant-interval-maps", "full_guard_addendum": ref,
              "guard": guard["additional_guard"], "status": "pending",
              "actual_current_watch_execution_claimed": False, "automatic_promotions": 0}
    attachments.setdefault(pair, {"subtests": [], "endpoint_guards": []})["endpoint_guards"].append(record)
    endpoint_recipes.append({"existing_facet_id": fid, "commitment_id": cid,
                             "predecessor_row_pointer": f"/questions/{qi}/current_facet_receiver_interpretations/{ri}",
                             "predecessor_row_canonical_sha256": digest(row), "full_guard_addendum": ref})
    parent_actions.setdefault(cid, []).append({**record, "existing_supporting_facet_ids": [fid],
        "next_action": guard["additional_guard"]})

projected = copy.deepcopy(whole)
projected_questions = {q["commitment_id"]: q for q in projected["questions"]}
row_recipes = []
for (fid, cid), extra in sorted(attachments.items(), key=lambda item: (questions[item[0][1]][0], item[0][0])):
    qi, ri, old = latest[(fid, cid)]
    new = copy.deepcopy(old)
    assert new["status"] == "pending" and new["automatic_promotions"] == 0
    assert "root_guarded_successor_subtests_from_theory368" not in new
    assert "root_endpoint_constant_map_guard_addenda_from_theory368" not in new
    new["root_guarded_successor_subtests_from_theory368"] = copy.deepcopy(extra["subtests"])
    new["root_endpoint_constant_map_guard_addenda_from_theory368"] = copy.deepcopy(extra["endpoint_guards"])
    suffix = "".join(" Pending guarded subtest " + r["subtest_id"] + ": " + r["completion_test"] for r in extra["subtests"])
    suffix += "".join(" Endpoint-relative guard: " + r["guard"] for r in extra["endpoint_guards"])
    new["current_remaining_operand"] = old["current_remaining_operand"] + suffix
    new["receiver_specific_next_probe"] = old["receiver_specific_next_probe"] + suffix
    debt = new.setdefault("current_remaining_debt", {})
    assert isinstance(debt, dict) and "guarded_successor_subtests" not in debt and "endpoint_constant_map_guard" not in debt
    debt["guarded_successor_subtests"] = copy.deepcopy(extra["subtests"])
    debt["endpoint_constant_map_guard"] = copy.deepcopy(extra["endpoint_guards"])
    parent = projected_questions[cid]
    append_index = len(parent["current_facet_receiver_interpretations"])
    parent["current_facet_receiver_interpretations"].append(new)
    row_recipes.append({"existing_facet_id": fid, "commitment_id": cid,
        "predecessor_row_pointer": f"/questions/{qi}/current_facet_receiver_interpretations/{ri}",
        "predecessor_row_canonical_sha256": digest(old),
        "new_row_pointer_if_recipe_order_is_used": f"/questions/{qi}/current_facet_receiver_interpretations/{append_index}",
        "subtest_ids": [r["subtest_id"] for r in extra["subtests"]],
        "endpoint_guard_count": len(extra["endpoint_guards"]), "status": "pending"})

parent_recipes = []
for cid, actions in parent_actions.items():
    qi, original = questions[cid]
    key = "root_theory368_guarded_successor_next_actions"
    assert key not in original
    projected_questions[cid][key] = copy.deepcopy(actions)
    parent_recipes.append({"commitment_id": cid, "append_field_pointer": f"/questions/{qi}/{key}",
                           "pending_actions": actions, "original_completion_test_unchanged": original["completion_test"]})

after = prepare.full_inventory(projected)
after_pairs = {(fid, cid) for fid, row in after[2].items() for cid in row["parents"]}
assert pairs == after_pairs and set(before[1]) == set(after[1]) and set(before[2]) == set(after[2])
before_variants = {(fid, v["canonical_sha256"]) for fid, row in before[1].items() for v in row["variants"]}
after_variants = {(fid, v["canonical_sha256"]) for fid, row in after[1].items() for v in row["variants"]}
assert before_variants <= after_variants
for old, new in zip(whole["questions"], projected["questions"]):
    for key, value in old.items():
        if key == "current_facet_receiver_interpretations":
            assert new[key][:len(value)] == value
        else:
            assert new[key] == value
assert {k:v for k,v in whole.items() if k != "questions"} == {k:v for k,v in projected.items() if k != "questions"}
assert [len(r["valid_existing_pairs"]) for r in binding_recipes] == [9,5,5,5]
assert len(excluded) == 6 and len(endpoint_recipes) == 4 and len(row_recipes) == 21
assert sum(len(v) for v in parent_actions.values()) == 17 and len(parent_actions) == 11

artifact = save("late-halo-continuity-integration-advisory-v1.json", {
    "schema": "Theory368LateHaloGuardedContinuityIntegrationAdvisory-v1", "automatic_promotions": 0,
    "authority": "bounded advisory field recipes plus pure in-memory inventory conservation; root alone integrates",
    "scope_not_written_or_frozen": True, "new_research_questions": 0,
    "projection_inputs": [pin(p) for p in [recipe_path, supp_path, late_path, admission_path, subtest_path, halo_path]],
    "pure_api_pins": [pin(p) for p in [prepare_path, recipe_code, supp_code, late_code]],
    "api_order": ["materialize(primary lossless recipe)", "supplement-v4.extend_successor_questions(base, root question projection, exact supplement pin)", "late-v3.extend_successor_questions(combined, exact descriptor/pin, exact admission/pin, local read_bytes)", "append same-facet pending interpretation clones and parent pending-action lists; do not reapply either extension"],
    "api_limitations": "Both extension APIs add their fixed question bindings once and reject existing top-level extension markers/current facets. They do not carry the new four subtests or endpoint addenda automatically. Late-v3 validates exact admitted hashes; do not patch the old descriptor or admission.",
    "inventory_rule": "full_inventory selects the last current_facet_receiver_interpretations row for each existing parent/facet. Documentary-only subtests do not become current receiver operands. Adding another row with the same facet_id/parent preserves the incidence set.",
    "field_recipe": {
        "append_not_replace": "Deep-copy each listed latest current row once, append it to the same parent's current_facet_receiver_interpretations, and retain all original rows as an exact prefix.",
        "existing_fields_to_extend_in_new_clone": ["current_remaining_operand = old text + exact pending test/guard text", "receiver_specific_next_probe = old text + exact pending test/guard text", "current_remaining_debt retains every old key and appends guarded_successor_subtests plus endpoint_constant_map_guard"],
        "new_clone_fields": ["root_guarded_successor_subtests_from_theory368", "root_endpoint_constant_map_guard_addenda_from_theory368"],
        "parent_append_field": "root_theory368_guarded_successor_next_actions",
        "preserve_exact": ["facet_id", "all nine original guards and direction/scoped guards", "original parent question/completion test/registered action", "all historical next_action/watch_lines/watch_inputs fields", "full original question and binding references/payloads", "all source/local/authority evidence and prior watch receipts"],
        "status_and_authority": "status=pending; authority_class=pending-research-question; semantic_executable=false; new_native_ports=0; source_theorem_imported=false; actual_current_watch_execution_claimed=false; parent_closed/full_parent_closed=false; automatic_promotions=0",
        "id_discipline": "Use subtest_id/guard_id and existing_facet_id or existing_supporting_facet_ids inside added action records. Never use a subtest ID as facet_id, and never create any excluded Cartesian pair."
    },
    "subtest_binding_recipes": binding_recipes, "excluded_cartesian_pairs": excluded,
    "endpoint_guard_binding_recipes": endpoint_recipes, "operative_append_recipes": row_recipes,
    "parent_next_action_recipes": parent_recipes,
    "checked_counts": {"parents_before_after": 63, "operative_facets_before_after": 228,
        "operative_incidences_before_after": 1035, "valid_subtest_pair_bindings": 24,
        "endpoint_guard_pairs": 4, "new_same_pair_current_rows": 21,
        "affected_parents": 11, "parent_pending_action_records": 17,
        "new_facet_ids": 0, "new_incidence_pairs": 0, "new_research_questions": 0,
        "all_prior_variants_preserved": True, "all_old_current_rows_exact_prefix": True},
    "remaining_root_work": "Adopt reviewed append fields in the full successor, retain typed guarded-action references on affected unpublished atlas question records, then run the actual successor conservation/closure checker. This projection certifies neither publication nor closure.",
    "forbidden_calls": {"Source": 0, "index": 0, "metadata": 0, "native": 0, "global_writes": 0}
})
print(json.dumps({"artifact": artifact, "checked_counts": read(artifact["path"])["checked_counts"]}, indent=2))
