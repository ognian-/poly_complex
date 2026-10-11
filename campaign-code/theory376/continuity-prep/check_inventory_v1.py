"""Math-free exact addressing, ownership, and recursive-namespace checks."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

from read_inventory_v1 import Adapter, BUNDLE, EXPECTED_COUNTS, SOURCE_ACTION_LANE_ORDINALS
from read_successor_inventory_draft_v1 import canonical, LANES

HERE = Path(__file__).resolve().parent


def pin(path, root):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(root)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(name, value):
    raw = canonical(value) + b"\n"
    target = HERE / name
    if target.exists() and target.read_bytes() != raw:
        raise ValueError("Refusing to rewrite existing check artifact: " + name)
    target.write_bytes(raw)
    return pin(target, HERE.parents[2])


def independent_original(reader, entry, documents):
    """Reconstruct separately, switching to the owning namespace at every hop."""
    identity = entry["commitment_id"], entry["facet_id"]
    seen = set()
    hops = 0
    while "guards" not in entry or "remaining_operand" not in entry:
        assert (entry["commitment_id"], entry["facet_id"]) == identity
        if "inherited_operative_record" in entry:
            ref = entry["inherited_operative_record"]
            document_pin = documents[ref["document"]]
            token = document_pin["sha256"], ref["json_pointer"]
            assert token not in seen
            seen.add(token)
            owning_document = reader.load(document_pin)
            entry = reader.resolve(ref, documents)
            if "guards" not in entry or "remaining_operand" not in entry:
                documents = owning_document["documents"]
        else:
            ref = entry.get("new_registered_context_ref", entry.get("new_theory371_operative_record"))
            context = reader.resolve(ref, documents)
            assert context["facet_id"] == identity[1]
            entry = dict(commitment_id=identity[0], facet_id=identity[1],
                         remaining_operand=context["current_remaining_operand"],
                         guards=context["literal_registered_guards"],
                         prior_receiver=dict(manifest=documents[ref["document"]],
                                             json_pointer=ref["json_pointer"], full_record_preserved=True))
        hops += 1
    assert (entry["commitment_id"], entry["facet_id"]) == identity
    return entry, hops


def semantic_pointers(value, pointer=""):
    if isinstance(value, dict):
        for key, child in value.items():
            child_pointer = pointer + "/" + str(key).replace("~", "~0").replace("/", "~1")
            if any(term in key.lower() for term in ("question", "test", "action")):
                yield child_pointer
            yield from semantic_pointers(child, child_pointer)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from semantic_pointers(child, pointer + "/" + str(index))


def main():
    adapter = Adapter()
    reader, inventory = adapter.reader, adapter.inventory
    documents = inventory["documents"]
    scope = reader.load(documents["opening_scope"])
    previous_inventory = reader.load(documents["previous_operative_inventory"])
    old_scope = reader.load(previous_inventory["documents"]["opening_scope"])
    old_questions = {q["commitment_id"]: q for q in old_scope["questions"]}
    questions = scope["questions"]
    assert len(questions) == 63
    assert set(old_questions) == set(adapter.parents)
    assert set(scope["carried_commitment_ids"]) == set(adapter.parents)
    assert set(scope["must_attempt_commitment_ids"]) == set(adapter.parents)
    direct = reader.load(inventory["literal_parent_fields"])["fields"]
    direct_map = {(r["commitment_id"], r["key"]): r for r in direct}
    assert len(direct_map) == len(direct) == 8005
    seen_contexts, seen_actions = [], []
    context_guard_fields = Counter()
    literal_parent_checks = 0
    for index, question in enumerate(questions):
        cid = question["commitment_id"]
        old = old_questions[cid]
        for key in ("question", "completion_test", "next_action", "accepted_pending_source_actions_from_theory368"):
            assert question.get(key, []) == old.get(key, [])
            literal_parent_checks += 1
        prior_contexts = old["current_facet_receiver_interpretations"]
        contexts = question["current_facet_receiver_interpretations"]
        assert contexts[:len(prior_contexts)] == prior_contexts
        parent_ref = adapter.parents[cid]["question_record"]
        assert parent_ref["json_pointer"] == f"/questions/{index}"
        assert reader.resolve(parent_ref, documents) == question
        for key, value in question.items():
            ref = direct_map[cid, key]
            escaped = key.replace("~", "~0").replace("/", "~1")
            assert ref["json_pointer"] == f"/questions/{index}/{escaped}"
            assert reader.resolve(ref, documents) == value
        for occurrence, context in enumerate(contexts):
            ref = adapter.contexts[len(seen_contexts)]
            assert ref["commitment_id"] == cid and ref["facet_id"] == context["facet_id"]
            assert ref["occurrence_index"] == occurrence
            assert ref["json_pointer"] == f"/questions/{index}/current_facet_receiver_interpretations/{occurrence}"
            assert reader.resolve(ref, documents) == context
            context_guard_fields.update(k for k in context if "guard" in k.lower())
            seen_contexts.append(ref)
        for ordinal, action in enumerate(question.get("accepted_pending_source_actions_from_theory368", [])):
            row = adapter.actions[len(seen_actions)]
            assert row["commitment_id"] == cid and row["action_index"] == ordinal
            assert row["literal_action"] == action == reader.resolve(row["full_action_ref"], documents)
            seen_actions.append(row)
    assert len(seen_contexts) == 5218 and len(seen_actions) == 46
    for ref in inventory["top_fields"]:
        assert reader.resolve(ref, documents) == scope[ref["key"]]
    semantic = reader.load(inventory["historical_question_test_action_fields"])["fields"]
    assert Counter(r["json_pointer"] for r in semantic) == Counter(semantic_pointers(scope))
    for ref in semantic:
        reader.resolve(ref, documents)
    assert len(semantic) == 40929
    chain_lengths = Counter()
    historical, operative, completed = set(), set(), set()
    original_digest = sha256()
    for entry in inventory["incidences"]:
        pair = entry["commitment_id"], entry["facet_id"]
        assert pair not in historical
        historical.add(pair)
        if entry["operative_assignment_required"]:
            operative.add(pair)
            assert not entry["completed_local_input_only"]
        else:
            completed.add(pair)
            assert entry["completed_local_input_only"]
        refs = [adapter.contexts[i] for i in entry["context_indices"]]
        assert refs and entry["latest_context_ref"] == refs[-1]
        assert all((r["commitment_id"], r["facet_id"]) == pair for r in refs)
        original, chain = reader.original_operative(entry, documents)
        independent, hops = independent_original(reader, entry, documents)
        assert original == independent and len(chain) == hops
        assert "guards" in original and "remaining_operand" in original
        chain_lengths[hops] += 1
        original_digest.update(canonical(original) + b"\n")
    assert len(historical) == 2295 and len(operative) == 2259 and len(completed) == 36
    assert len({fid for _, fid in operative}) == 554
    view = reader.load(documents["operative_binding_view"])
    lifecycle = reader.load(documents["local_debt_lifecycle"])
    assert historical == {tuple(r) for r in view["all_historical_pairs"]}
    assert operative == {tuple(r) for r in view["operative_pairs"]}
    assert completed == {tuple(r) for r in view["completed_local_pairs"]}
    assert completed == {(r["commitment_id"], r["facet_id"]) for r in lifecycle["completed_bindings"]}
    assigned, owned_parents, owned_actions = [], [], []
    lane_counts = {}
    for lane in LANES:
        assignment = adapter.assignment(lane)
        selected = [inventory["incidences"][i] for i in assignment["owned_incidence_indices"]]
        assert all(r["operative_assignment_required"] and not r["completed_local_input_only"] for r in selected)
        assigned.extend((r["commitment_id"], r["facet_id"]) for r in selected)
        owned_parents.extend(assignment["primary_parent_ids"])
        owned_actions.extend(assignment["owned_source_action_indices"])
        assert assignment["owned_source_action_indices"] == SOURCE_ACTION_LANE_ORDINALS[lane]
        lane_counts[lane] = adapter.counts(lane)
        # Check the compact API on a real binding without materializing a repeated full scope.
        example = selected[0]
        payload = adapter.binding_payload(example["commitment_id"], example["facet_id"])
        assert "complete_context_occurrences" not in payload
        assert len(payload["all_context_refs"]) == len(example["context_indices"])
    assert len(assigned) == len(set(assigned)) == 2259 and set(assigned) == operative
    assert len(owned_parents) == len(set(owned_parents)) == 63
    assert sorted(owned_actions) == list(range(46))
    verified = adapter.verify()
    input_pins = [dict(path=path, bytes=size, sha256=digest,
                      kind="generated_output" if path.startswith("campaign-code/theory376/continuity-prep/generated/")
                      else "inherited_reference_input")
                  for path, size, digest in sorted(reader.cache)]
    for path in (HERE/"input-spec-v1.json", HERE/"build_successor_inventory_draft_v1.py",
                 HERE/"read_successor_inventory_draft_v1.py"):
        input_pins.append(dict(pin(path, reader.root), kind="direct_engineering_input"))
    for name in ("build_successor_inventory_draft_v1.py", "read_successor_inventory_draft_v1.py"):
        source = reader.root/"campaign-code/theory375/continuity-prep"/name
        assert source.read_bytes() == (HERE/name).read_bytes()
        input_pins.append(dict(pin(source, reader.root), kind="verified_source_script"))
    inputs_pin = freeze("input-byte-pins-v1.json", dict(schema="Theory376InventoryEngineeringInputPins-v1",
                       pins=input_pins, corpus_read=False, mathematics_executed=False, root_adjudicated=False, automatic_promotions=0))
    receipt = dict(schema="Theory376InventoryStructuralChecks-v1", status="PASS", bundle=BUNDLE,
                   counts=inventory["counts"], lane_counts=lane_counts,
                   literal_parent_comparisons=literal_parent_checks,
                   all_parent_fields_verified=len(direct), all_full_context_refs_verified=len(seen_contexts),
                   guard_bearing_context_field_counts=dict(sorted(context_guard_fields.items())),
                   original_registered_guard_rows_verified=len(historical),
                   all_semantic_refs_verified=len(semantic), all_source_actions_verified=len(seen_actions),
                   independently_reconstructed_historical_bindings=len(historical),
                   reconstruction_chain_length_counts=dict(sorted(chain_lengths.items())),
                   ordered_original_rows_canonical_sha256=original_digest.hexdigest(),
                   completed_inputs_excluded_from_operative_assignments=True,
                   source_action_ownership_is_exact_partition=True, parent_ownership_is_exact_partition=True,
                   copied_builder_reader_bytes_unchanged=True, verified_loaded_documents=verified,
                   input_byte_pins=inputs_pin, execution_scope=None, corpus_read=False,
                   mathematics_executed=False, root_adjudicated=False, authority_mutations=0, automatic_promotions=0)
    result = freeze("structural-checks-v1.json", receipt)
    print(json.dumps(dict(checks=result, status="PASS", counts=EXPECTED_COUNTS,
                         reconstruction_chain_length_counts=receipt["reconstruction_chain_length_counts"]), sort_keys=True))


if __name__ == "__main__":
    main()
