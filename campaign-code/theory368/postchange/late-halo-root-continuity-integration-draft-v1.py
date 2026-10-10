"""Pure UNADJUDICATED child draft; only new late-halo-* postchange outputs.

Preview freezes substantive receiver preparation. Actual mode consumes an
already prepared root finalizer receipt; it never executes a finalizer, Source,
runtime, index, metadata, native constructor, ledger append or scope install.
"""
from __future__ import annotations
import argparse
import copy
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
MANIFEST = OWN / "late-halo-root-continuity-frozen-inputs-v1.json"
COUNTS = {"parents": 63, "operative_facets": 228, "operative_incidences": 1035,
          "primary_old": 804, "primary_new": 183, "supplement": 32, "late": 16,
          "same_pair_addendum_rows": 21, "subtest_pair_bindings": 24,
          "endpoint_guard_pairs": 4, "parent_action_records": 17}


def require(test, message):
    if not test:
        raise ValueError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def path(value):
    p = Path(value)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    require(p.is_relative_to(ROOT), "Input outside repository")
    return p


def pin(value):
    p = path(value)
    raw = p.read_bytes()
    return {"path": str(p.relative_to(ROOT)), "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest()}


def read(value):
    p = path(value)
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == ".gz" else raw)


def pinned(ref):
    require(isinstance(ref, dict) and set(ref) == {"path", "bytes", "sha256"},
            "Exact physical pin required")
    require(pin(ref["path"]) == ref, "Changed input pin: " + ref["path"])
    return read(ref["path"])


def record_ref(container, pointer, value):
    return {"manifest": copy.deepcopy(container), "json_pointer": pointer,
            "canonical_sha256": digest(value), "full_record_preserved": True}


def module(name, ref):
    pinned_code = path(ref["path"])
    require(pin(pinned_code) == ref, "Changed pure API")
    spec = importlib.util.spec_from_file_location(name, pinned_code)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def load_frozen():
    frozen = read(MANIFEST)
    require(frozen["schema"] == "Theory368LateHaloPureContinuityFrozenInputs-v1" and
            frozen["automatic_promotions"] == 0, "Wrong frozen input schema")
    for ref in frozen["inputs"].values():
        require(pin(ref["path"]) == ref, "Changed frozen input: " + ref["path"])
    sys.path.insert(0, str(ROOT / "campaign-code/theory368/scope-design"))
    code = frozen["inputs"]
    modules = {name: module("late_halo_pure_" + name, code[name])
               for name in ("inventory_api", "recipe_api", "supplement_api", "late_api")}
    return frozen, modules


def latest(scope):
    out = {}
    for qi, parent in enumerate(scope["questions"]):
        cid = parent["commitment_id"]
        for ri, row in enumerate(parent["current_facet_receiver_interpretations"]):
            out[(cid, row["facet_id"])] = (qi, ri, row)
    return out


def append_guards(scope, subtests, halo, subtest_pin, halo_pin):
    old = latest(scope)
    parents = {q["commitment_id"]: q for q in scope["questions"]}
    additions, actions, excluded = {}, {}, []
    counts = []
    require(subtests["new_facets"] == subtests["new_parent_facet_incidences"] == 0,
            "Subtest admission would add a facet/incidence")
    for ti, test in enumerate(subtests["subtests"]):
        require(test["status"] == "pending" and test["semantic_executable"] is False,
                "Subtest status promoted")
        ref = record_ref(subtest_pin, "/subtests/" + str(ti), test)
        valid = []
        for fid in test["existing_facet_ids"]:
            for cid in test["parent_ids"]:
                pair = (cid, fid)
                if pair not in old:
                    excluded.append({"subtest_id": test["id"], "commitment_id": cid,
                                     "existing_facet_id": fid})
                    continue
                valid.append(pair)
                record = {"subtest_id": test["id"], "full_subtest": ref,
                          "completion_test": test["completion_test"],
                          "guards": copy.deepcopy(test["guards"]), "status": "pending",
                          "authority_class": "guarded-prospective-subtest",
                          "semantic_executable": False, "actual_construction_completed": False,
                          "automatic_promotions": 0}
                additions.setdefault(pair, {"subtests": [], "endpoint": []})["subtests"].append(record)
        counts.append(len(valid))
        for cid in test["parent_ids"]:
            support = sorted(fid for parent, fid in valid if parent == cid)
            require(support, "Parent has no existing subtest support")
            actions.setdefault(cid, []).append({"subtest_id": test["id"], "full_subtest": ref,
                "existing_supporting_facet_ids": support, "next_action": test["completion_test"],
                "guards": copy.deepcopy(test["guards"]), "status": "pending",
                "actual_current_watch_execution_claimed": False, "semantic_executable": False,
                "automatic_promotions": 0})
    for gi, guard in enumerate(halo["successor_guard_addenda"]):
        pair = (guard["commitment_id"], guard["facet_id"])
        require(pair in old and parents[pair[0]]["completion_test"] == guard["completion_test_unchanged"],
                "Endpoint guard does not preserve an existing pair/test")
        record = {"guard_id": "endpoint-constant-interval-maps",
                  "full_guard_addendum": record_ref(halo_pin, "/successor_guard_addenda/" + str(gi), guard),
                  "guard": guard["additional_guard"], "status": "pending",
                  "actual_current_watch_execution_claimed": False, "automatic_promotions": 0}
        additions.setdefault(pair, {"subtests": [], "endpoint": []})["endpoint"].append(record)
        actions.setdefault(pair[0], []).append({**record,
            "existing_supporting_facet_ids": [pair[1]], "next_action": guard["additional_guard"]})
    require(counts == [9, 5, 5, 5] and len(excluded) == 6 and len(additions) == 21 and
            sum(len(v) for v in actions.values()) == 17 and len(actions) == 11,
            "Frozen existing-pair guard coverage changed")
    result = copy.deepcopy(scope)
    new_parents = {q["commitment_id"]: q for q in result["questions"]}
    for pair, extra in sorted(additions.items()):
        prior = old[pair][2]
        row = copy.deepcopy(prior)
        require(row["status"] == "pending" and row["automatic_promotions"] == 0,
                "Guard addendum cannot promote its question")
        require(not any(k in row for k in ("root_guarded_successor_subtests_from_theory368",
                    "root_endpoint_constant_map_guard_addenda_from_theory368")), "Duplicate guard application")
        row["root_guarded_successor_subtests_from_theory368"] = copy.deepcopy(extra["subtests"])
        row["root_endpoint_constant_map_guard_addenda_from_theory368"] = copy.deepcopy(extra["endpoint"])
        suffix = "".join(" Pending guarded subtest " + r["subtest_id"] + ": " + r["completion_test"]
                         for r in extra["subtests"])
        suffix += "".join(" Endpoint-relative guard: " + r["guard"] for r in extra["endpoint"])
        # These 21 specific pending supplement/late rows have textual operands.
        # Do not normalize any of the 804 typed inherited operands or guards.
        require(isinstance(row["current_remaining_operand"], str) and
                isinstance(row["receiver_specific_next_probe"], str), "Changed guarded row operand type")
        row["current_remaining_operand"] += suffix
        row["receiver_specific_next_probe"] += suffix
        debt = row.setdefault("current_remaining_debt", {})
        require(isinstance(debt, dict) and not {"guarded_successor_subtests", "endpoint_constant_map_guard"} & set(debt),
                "Changed guarded debt schema")
        debt["guarded_successor_subtests"] = copy.deepcopy(extra["subtests"])
        debt["endpoint_constant_map_guard"] = copy.deepcopy(extra["endpoint"])
        new_parents[pair[0]]["current_facet_receiver_interpretations"].append(row)
    for cid, records in actions.items():
        field = "root_theory368_guarded_successor_next_actions"
        require(field not in new_parents[cid], "Duplicate parent action addenda")
        new_parents[cid][field] = copy.deepcopy(records)
    return result, excluded


def conserved(before, after, inventory):
    a, b = inventory.full_inventory(before), inventory.full_inventory(after)
    pairs = lambda v: {(cid, fid) for fid, row in v[2].items() for cid in row["parents"]}
    require(len(a[0]) == len(b[0]) == 63 and len(a[2]) == len(b[2]) == 228 and
            len(pairs(a)) == len(pairs(b)) == 1035 and pairs(a) == pairs(b), "Operative inventory changed")
    require(set(a[1]) == set(b[1]), "Historical facet IDs changed")
    variants = lambda v: {(fid, r["canonical_sha256"]) for fid, x in v[1].items() for r in x["variants"]}
    require(variants(a) <= variants(b), "Historical variant lost")
    for old, new in zip(before["questions"], after["questions"]):
        for key, value in old.items():
            require(new[key][:len(value)] == value if key == "current_facet_receiver_interpretations"
                    else new[key] == value, "Historical parent field altered: " + key)
    require({k: v for k, v in before.items() if k != "questions"} ==
            {k: v for k, v in after.items() if k != "questions"}, "Top-level history changed")


def scientific_refs(frozen, fid, cid, science, by_facet):
    inputs = frozen["inputs"]
    indices = by_facet.get(fid)
    if indices is None:
        indices = [i for i, c in enumerate(science["components"])
                   if fid in c.get("metadata", {}).get("affected_facet_ids", []) and
                   cid in c.get("metadata", {}).get("affected_parent_ids", [])]
    return [{"full_component": record_ref(inputs["root_science"], "/components/" + str(i), science["components"][i]),
             "scoped_result": science["components"][i]["result"],
             "root_admission_statement": science["components"][i]["root_admission_statement"],
             "proof": science["components"][i]["proof"], "guards": science["components"][i]["guards"],
             "remaining_debt": science["components"][i]["debt"]} for i in indices]


def feedback_templates(scope, scope_pin, frozen):
    inputs = frozen["inputs"]
    facets = read(inputs["new_facets"]["path"])["facets"]
    science = read(inputs["root_science"]["path"])
    fixed = [[i] for i in range(31)] + [[34, 35], [31], [32, 33], [36], [37], [40], [38], [39], [41], [42], [43]]
    require(len(facets) == len(fixed) == 42 and len(science["components"]) == 44,
            "Frozen42 question/44 component binding changed")
    by_facet = {f["facet_id"]: indices for f, indices in zip(facets, fixed)}
    new_ids = set(by_facet)
    supplement = {q["id"]: (i, q) for i, q in enumerate(read(inputs["supplement_descriptor"]["path"])["questions"])}
    late = {q["id"]: (i, q) for i, q in enumerate(read(inputs["late_descriptor"]["path"])["questions"])}
    rows, by_lineage = [], {"primary-old804": 0, "primary-new183": 0, "supplement32": 0, "late16": 0}
    for (cid, fid), (qi, ri, row) in sorted(latest(scope).items()):
        parent = scope["questions"][qi]
        lineage = "supplement32" if fid in supplement else "late16" if fid in late else "primary-new183" if fid in new_ids else "primary-old804"
        by_lineage[lineage] += 1
        inherited_math = row.get("current_interpretation_notes", row.get("receiver_interpretation"))
        require(bool(inherited_math) and bool(row["current_remaining_operand"]), "Missing substantive inherited mathematics")
        local = None
        if fid in supplement or fid in late:
            source_key, collection = ("supplement_descriptor", supplement) if fid in supplement else ("late_descriptor", late)
            i, question = collection[fid]
            bi, binding = next((bi, b) for bi, b in enumerate(question["parent_bindings"]) if b["commitment_id"] == cid)
            local = {"full_pending_question": record_ref(inputs[source_key], "/questions/" + str(i), question),
                     "full_parent_binding": record_ref(inputs[source_key], f"/questions/{i}/parent_bindings/{bi}", binding),
                     "receiver_interpretation": binding["receiver_interpretation"], "next_actual_test": binding["next_probe"],
                     "falsifier": question["falsifier"], "authority_class": question["authority_class"],
                     "guards": question["guards"], "binding_guards": binding.get("guards"),
                     "scoped_local_result": question.get("scoped_local_result"),
                     "bounded_local_result": question.get("bounded_local_result"),
                     "local_input_authority": question.get("local_input_authority"),
                     "bounded_evidence": question.get("bounded_evidence"),
                     "direction_remaining_debt": question.get("remaining_operand", question.get("remaining_debt"))}
        guards = {k: copy.deepcopy(row[k]) for k in ("current_receiver_guards", "guards", "direction_guards",
                  "scoped_local_guards", "root_current_guard_supplements") if k in row}
        rows.append({"commitment_id": cid, "facet_id": fid, "lineage": lineage,
            "original_question": parent["question"], "original_completion_test": parent["completion_test"],
            "full_current_parent": record_ref(scope_pin, "/questions/" + str(qi), parent),
            "full_current_receiver_row": record_ref(scope_pin, f"/questions/{qi}/current_facet_receiver_interpretations/{ri}", row),
            "prepared_receiver_local_math": copy.deepcopy(inherited_math),
            "prepared_changed_producer_inputs": scientific_refs(frozen, fid, cid, science, by_facet),
            "prepared_scoped_direction_input": copy.deepcopy(local), "prepared_typed_guard_analysis_inputs": guards,
            "receiver_pending_mathematics": {"full_original_question": parent["question"],
                "original_completion_test": parent["completion_test"],
                "inherited_typed_remaining_operand": copy.deepcopy(row["current_remaining_operand"]),
                "inherited_current_remaining_debt": copy.deepcopy(row.get("current_remaining_debt")),
                "receiver_specific_next_actual_test": copy.deepcopy(row.get("receiver_specific_next_probe")),
                "guarded_successor_subtests": copy.deepcopy(row.get("root_guarded_successor_subtests_from_theory368", [])),
                "endpoint_constant_map_guards": copy.deepcopy(row.get("root_endpoint_constant_map_guard_addenda_from_theory368", []))},
            "inherited_actual_root_receiver_feedback": copy.deepcopy(row.get("actual_root_receiver_feedback")),
            "root_completion_fields_pending": {"receiver_local_math": None, "changed_producer_application": None,
                "guard_analysis": None, "remaining_operand": None, "evidence": []},
            "actual_receiver_pass_completed": False, "actual_current_watch_execution_claimed": False,
            "root_review_completed": False, "actual_current_receipts": [], "full_original_parent_closed": False,
            "native_realization_pending": True, "new_native_ports": 0, "semantic_executable": False,
            "automatic_promotions": 0})
    require(by_lineage == {"primary-old804": 804, "primary-new183": 183, "supplement32": 32, "late16": 16},
            "Receiver template lineage coverage changed")
    return {"schema": "Theory368LateHaloSubstantiveReceiverPreparation-v1", "status": "UNADJUDICATED",
            "automatic_promotions": 0, "actual_execution_claimed": False, "parent_closures": 0,
            "scope": scope_pin, "lineage_counts": by_lineage, "receiver_rows": rows,
            "authority": "Frozen receiver mathematics and precise operands prepared for root review; populated inherited mathematics is not a completed new receiver pass."}


def build(input_obj):
    require(input_obj.get("schema") == "Theory368LateHaloPureContinuityInput-v1" and
            input_obj.get("automatic_promotions") == 0 and input_obj.get("root_adjudication") is None,
            "Draft input must remain UNADJUDICATED")
    frozen, modules = load_frozen()
    require(input_obj.get("frozen_inputs") == pin(MANIFEST), "Frozen input manifest mismatch")
    refs = frozen["inputs"]
    old = read(refs["source293"]["path"])
    require(old["status"] == "PASS" and old["request_count"] == 293 and old["all_actual_owners_closed"] is True and
            not old["unexpected_error_branches"] and not old["pending_request_ids"] and old["uncaptured_branches"] == 0,
            "Actual prepublication Source293 not closed")
    mode = input_obj.get("mode")
    base_receipt, actual_refs = None, None
    if mode == "preview-from-frozen-primary-recipe":
        require(input_obj.get("base_ready_pin") is None and input_obj.get("published_supplement_pin") is None,
                "Preview cannot disguise actual preparation")
        recipe = read(refs["primary_preview_recipe"]["path"])
        descriptor = read(refs["supplement_descriptor"]["path"])
        supplement = {"schema": "Theory368RootSourceReopeningSupplement-v2", "adjudicated_by": "root",
                      "automatic_promotions": 0, "questions": copy.deepcopy(descriptor["questions"]),
                      "root_review": refs["supplement_review"], "advisory_projection_only": True}
        supplement_pin = refs["supplement_descriptor"]
    elif mode == "after-actual-base-finalizer":
        base_receipt = pinned(input_obj["base_ready_pin"])
        require(base_receipt.get("schema") == "Theory368ContinuityPreparedForRootReview-v1" and
                base_receipt.get("status") == "PASS" and base_receipt.get("root_scientific_adjudication") == refs["root_science"] and
                base_receipt.get("counts") == {"parents": 63, "original_incidences": 804, "new_facets": 42,
                    "new_bindings": 183, "historical_variants": 1508, "original_events": 835, "prepared_events": 899} and
                base_receipt.get("broad_parent_closures") == 0 and base_receipt.get("campaign_closed") is False,
                "Wrong actual base finalizer receipt")
        for key in ("root_additions", "successor_recipe", "ledger_plan", "conservation", "actual_receiver_feedback"):
            pinned(base_receipt[key])
        feedback = pinned(base_receipt["actual_receiver_feedback"])
        require(feedback.get("execution_status") == "ACTUAL-ROOT-REVIEW-COMPLETE" and
                feedback.get("adjudicated_by") == "root" and feedback.get("actual_execution_claimed") is True and
                feedback.get("plan_only") is False, "Base feedback is not actual root feedback")
        actual_refs = feedback["actual_receipts"]
        for ref in actual_refs.values():
            require(pinned(ref).get("status") == "PASS", "Actual base execution receipt not PASS")
        recipe = pinned(base_receipt["successor_recipe"])
        supplement_pin = input_obj["published_supplement_pin"]
        supplement = pinned(supplement_pin)
        require(supplement["questions"] == read(refs["supplement_descriptor"]["path"])["questions"],
                "Published supplement question payload differs from frozen v5")
    else:
        raise ValueError("Unknown pure integration mode")
    base = modules["recipe_api"].materialize(recipe)
    require(len(latest(base)) == 987, "Actual base does not contain all987 operative incidences")
    combined = modules["supplement_api"].extend_successor_questions(base, supplement, supplement_pin)
    combined = modules["late_api"].extend_successor_questions(combined,
        read(refs["late_descriptor"]["path"]), refs["late_descriptor"],
        read(refs["late_admission"]["path"]), refs["late_admission"], lambda p: path(p).read_bytes())
    integrated, excluded = append_guards(combined, read(refs["subtests"]["path"]), read(refs["halo"]["path"]),
                                         refs["subtests"], refs["halo"])
    conserved(combined, integrated, modules["inventory_api"])
    return integrated, {"schema": "Theory368LateHaloPureContinuityIntegrationDraft-v1", "status": "UNADJUDICATED",
        "automatic_promotions": 0, "mode": mode, "frozen_inputs": pin(MANIFEST),
        "consumed_actual_base_ready": input_obj.get("base_ready_pin"), "consumed_actual_execution_receipts": actual_refs,
        "counts": COUNTS, "excluded_cartesian_pairs": excluded, "historical_rows_exact_prefix": True,
        "original_questions_tests_and_watches_unchanged": True, "new_facets": 0, "new_incidences": 0,
        "new_research_questions": 0, "child_actual_execution_claimed": False, "global_writes": 0,
        "Source_imports": 0, "runtime_imports": 0, "index_imports": 0, "metadata_calls": 0,
        "native_constructor_calls": 0, "actual_ledger_mutations": 0, "authoritative_scope_mutations": 0,
        "campaign_closed": False, "successor_opened": False, "root_adjudication": None}, frozen


def write_new(tag, suffix, value):
    require(re.fullmatch(r"late-halo-[a-z0-9-]+", tag) is not None, "Child-only output tag required")
    target = OWN / (tag + "-" + suffix)
    require(target.resolve().parent == OWN and not target.exists(), "Output must be new child postchange artifact")
    raw = canonical(value) + b"\n"
    with target.open("xb") as handle:
        handle.write(gzip.compress(raw, mtime=0) if target.suffix == ".gz" else raw)
    return pin(target)


def prepare(input_path, tag):
    input_obj = read(input_path)
    scope, report, frozen = build(input_obj)
    report["draft_input"] = pin(input_path)
    report["execution_helper"] = pin(__file__)
    scope_pin = write_new(tag, "scope-UNADJUDICATED.json.gz", scope)
    templates = feedback_templates(scope, scope_pin, frozen)
    template_pin = write_new(tag, "receiver-preparation-UNADJUDICATED.json.gz", templates)
    report.update(scope_draft=scope_pin, substantive_receiver_preparation=template_pin)
    return write_new(tag, "report-UNADJUDICATED.json", report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--tag", required=True)
    args = parser.parse_args()
    print(json.dumps(prepare(args.input, args.tag), sort_keys=True))
