"""Advisory-only, lossless continuity inventory; never mutates research authority."""
from pathlib import Path
from collections import Counter, defaultdict
from hashlib import sha256
import gzip
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
OPENING = "campaign-code/theory372/execution-scope-v1.json"
PREDECESSOR = "planning/after-theory371/scope-v1.json"
OLD_INVENTORY = "campaign-code/theory371/root/operative-inventory-v1.json"
LANES = ("analytic", "geometry", "integral-history")


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode()


def pin(path):
    raw = (ROOT / path).read_bytes()
    return {"path": path, "bytes": len(raw), "sha256": sha256(raw).hexdigest()}


def read(path):
    return json.loads((ROOT / path).read_bytes())


def freeze(name, value, compressed=False):
    raw = canonical(value) + b"\n"
    payload = gzip.compress(raw, compresslevel=9, mtime=0) if compressed else raw
    path = OUT / name
    assert len(payload) < 100_000_000
    if path.exists():
        assert path.read_bytes() == payload, name
    else:
        path.write_bytes(payload)
    result = pin(str(path.relative_to(ROOT)))
    if compressed:
        result.update(encoding="gzip", uncompressed_bytes=len(raw),
                      uncompressed_sha256=sha256(raw).hexdigest())
    return result


def escape(key):
    return str(key).replace("~", "~0").replace("/", "~1")


def content_ref(document, pointer, value):
    raw = canonical(value)
    return {"document": document, "json_pointer": pointer,
            "canonical_bytes": len(raw), "canonical_sha256": sha256(raw).hexdigest(),
            "full_record_preserved": True}


def walk(value, pointer=""):
    yield pointer, value
    if isinstance(value, dict):
        for key, child in value.items():
            yield from walk(child, pointer + "/" + escape(key))
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from walk(child, pointer + "/" + str(i))


opening = read(OPENING)
previous = read(PREDECESSOR)
old_inventory = read(OLD_INVENTORY)
documents = {"opening_scope": pin(OPENING), "predecessor_scope": pin(PREDECESSOR),
             "previous_operative_inventory": pin(OLD_INVENTORY)}
assert opening["questions"] == previous["questions"]
assert len(opening["questions"]) == 63
parent_ids = {q["commitment_id"] for q in opening["questions"]}
assert set(opening["carried_commitment_ids"]) == parent_ids
assert set(opening["must_attempt_commitment_ids"]) == parent_ids
assert all(q["status"] != "closed" for q in opening["questions"])

# Whole-record refs preserve every literal value, including fields not named by
# today's ontology. The field index makes all historical question/test/action
# payloads addressable without copying or summarizing their text.
parent_rows = []
parent_fields = []
semantic_fields = []
top_fields = []
contexts = []
context_groups = defaultdict(list)
source_actions = []
for key, value in opening.items():
    top_fields.append(dict(key=key, **content_ref("opening_scope", "/" + escape(key), value)))
for i, q in enumerate(opening["questions"]):
    cid = q["commitment_id"]
    qp = f"/questions/{i}"
    parent_rows.append(dict(commitment_id=cid, lines=q["lines"],
                            original_question=q["question"],
                            original_completion_test=q["completion_test"],
                            question_record=content_ref("opening_scope", qp, q),
                            predecessor_record=content_ref("predecessor_scope", qp, previous["questions"][i]),
                            full_parent_closed=False))
    for key, value in q.items():
        parent_fields.append(dict(commitment_id=cid, key=key,
                                  **content_ref("opening_scope", qp + "/" + escape(key), value)))
    for j, f in enumerate(q["current_facet_receiver_interpretations"]):
        ref = content_ref("opening_scope", qp + f"/current_facet_receiver_interpretations/{j}", f)
        row = dict(commitment_id=cid, facet_id=f["facet_id"], occurrence_index=j, **ref)
        contexts.append(row)
        context_groups[cid, f["facet_id"]].append(len(contexts) - 1)
    for j, action in enumerate(q.get("accepted_pending_source_actions_from_theory368", [])):
        source_actions.append(dict(commitment_id=cid, action_index=j,
                                   literal_action=action,
                                   full_action_ref=content_ref("opening_scope", qp + f"/accepted_pending_source_actions_from_theory368/{j}", action)))
for pointer, value in walk(opening):
    if isinstance(value, dict):
        for key, child in value.items():
            if any(term in key.lower() for term in ("question", "test", "action")):
                semantic_fields.append(dict(key=key, **content_ref("opening_scope", pointer + "/" + escape(key), child)))

assert len(context_groups) == 1609
assert len({fid for cid, fid in context_groups}) == 402
assert len(contexts) == 4525
assert len(source_actions) == 46
old_by_key = {(r["commitment_id"], r["facet_id"]): (i, r)
              for i, r in enumerate(old_inventory["incidences"])}
assert len(old_by_key) == 1421 and set(old_by_key) <= set(context_groups)

# Preserve the actual old registered guard/receiver row, not a selected newer
# paraphrase. All duplicate context variants remain separately addressable.
incidences = []
for cid, fid in sorted(context_groups):
    indices = context_groups[cid, fid]
    latest_ref = contexts[indices[-1]]
    row = dict(commitment_id=cid, facet_id=fid, context_indices=indices,
               latest_context_ref=latest_ref,
               original_registered_guard_and_receiver_must_be_retained=True,
               original_target_execution_inferred=False)
    if (cid, fid) in old_by_key:
        i, original = old_by_key[cid, fid]
        row["inherited_operative_record"] = content_ref(
            "previous_operative_inventory", f"/incidences/{i}", original)
        row["historical_operative_row_preserved_as_full_input"] = True
    else:
        row["new_theory371_operative_record"] = latest_ref
    incidences.append(row)

# Primary ownership preserves the previously complete partition. Secondary
# memberships surface cross-line questions without creating duplicate evidence.
primary = {}
for lane in LANES:
    assignment = read(f"campaign-code/theory371/root/assignment-{lane}-v1.json")
    for cid in assignment["parent_ids"]:
        assert cid not in primary
        primary[cid] = lane
assert set(primary) == parent_ids
analytic_lines = {"gamma", "rdic", "ricci", "spectral", "fox-h"}
geometry_lines = {"hodge", "categorical-kahler", "normalization"}
integral_lines = {"poly", "object", "object-per-dimension", "eml", "fold", "work2",
                  "discrete-lie", "condensed-perfectoid", "higher-relations", "factorization"}
crosswalk = []
for parent in parent_rows:
    cid = parent["commitment_id"]
    lines = set(parent["lines"])
    lanes = {primary[cid]}
    if lines & analytic_lines:
        lanes.add("analytic")
    if lines & geometry_lines:
        lanes.add("geometry")
    if lines & integral_lines:
        lanes.add("integral-history")
    if "all-lines" in lines or "search" in lines:
        lanes.update(LANES)
    crosswalk.append(dict(commitment_id=cid, primary_lane=primary[cid],
                          secondary_lanes=sorted(lanes - {primary[cid]}),
                          full_question_ref=parent["question_record"], lines=parent["lines"],
                          substantive_primary_pass_required=True,
                          shared_family_is_not_independent_evidence=True))

field_ref = freeze("literal-parent-field-index-v1.json.gz",
                   dict(schema="Theory372AdvisoryLiteralParentFieldIndex-v1", documents=documents,
                        fields=parent_fields, authority="Exact recovery/addressing only; no mathematics",
                        automatic_promotions=0), compressed=True)
semantic_ref = freeze("historical-question-test-action-index-v1.json.gz",
                      dict(schema="Theory372AdvisoryHistoricalLiteralSemanticFieldIndex-v1",
                           documents=documents, fields=semantic_fields,
                           selector="Every dictionary key containing question, test or action, recursively; full payload hashes, not summaries.",
                           all_unselected_payloads_preserved_by_whole_record_and_top_field_pins=True,
                           automatic_promotions=0), compressed=True)
context_ref = freeze("all-context-occurrences-v1.json",
                     dict(schema="Theory372AdvisoryFullContextOccurrenceInventory-v1", documents=documents,
                          contexts=contexts, occurrences=4525, independent_examples_inferred=0,
                          automatic_promotions=0))
source_ref = freeze("all-literal-source-actions-v1.json",
                    dict(schema="Theory372AdvisoryLiteralSourceActions-v1", documents=documents,
                         source_actions=source_actions, source_actions_count=46,
                         mirror_content_consumed=False, automatic_promotions=0))
inventory_ref = freeze("operative-inventory-v1.json",
                       dict(schema="Theory372AdvisoryLosslessCompleteContinuityInventory-v1",
                            documents=documents, parent_records=parent_rows, top_fields=top_fields,
                            incidences=incidences, context_occurrences=context_ref,
                            literal_parent_fields=field_ref, historical_question_test_action_fields=semantic_ref,
                            literal_source_actions=source_ref,
                            counts=dict(parents=63, facets=402, operative_bindings=1609,
                                        context_occurrences=4525, direct_parent_fields=len(parent_fields),
                                        recursive_question_test_action_fields=len(semantic_fields),
                                        literal_source_actions=46, inherited_bindings=1421,
                                        newly_added_theory371_bindings=188),
                            authority="Advisory recovery/assignment only; no promotion, closure or execution claim.",
                            automatic_promotions=0))
crosswalk_ref = freeze("assignment-crosswalk-v1.json",
                       dict(schema="Theory372AdvisoryFullParentAssignmentCrosswalk-v1", inventory=inventory_ref,
                            documents=documents, crosswalk=crosswalk,
                            constructor_lanes=dict(analytic="state/Gamma/Fox-H/RDIC/Ricci/metric",
                                                   geometry="compiler/Hodge/categorical/retained choices",
                                                   **{"integral-history": "integral/poly/object/EML/Fold/Work2/group/history/prismatic/search"}),
                            primary_ownership_counts=dict(Counter(primary.values())),
                            automatic_promotions=0))
for lane in LANES:
    owned = {cid for cid, owner in primary.items() if owner == lane}
    secondary = {r["commitment_id"] for r in crosswalk if lane in r["secondary_lanes"]}
    selected = [i for i, r in enumerate(incidences) if r["commitment_id"] in owned]
    selected_actions = [i for i, r in enumerate(source_actions) if r["commitment_id"] in owned]
    freeze(f"assignment-{lane}-v1.json",
           dict(schema="Theory372AdvisoryCompactCompleteLaneAssignment-v1", lane=lane,
                inventory=inventory_ref, documents=documents, context_inventory=context_ref,
                literal_source_action_inventory=source_ref, assignment_crosswalk=crosswalk_ref,
                primary_parent_ids=sorted(owned), secondary_parent_ids=sorted(secondary),
                full_primary_parent_records=[r for r in parent_rows if r["commitment_id"] in owned],
                owned_incidence_indices=selected, owned_source_action_indices=selected_actions,
                owned_facet_ids=sorted({incidences[i]["facet_id"] for i in selected}),
                full_context_access="Resolve inventory documents plus RFC6901 pointer; validate canonical value hash. No context text is replaced by an abstract label.",
                historical_proofs_are_inputs_not_replay_tasks=True,
                automatic_promotions=0))

# The current reviewed arm supplies already-adjudicated guarded INPUTS. Its
# pending-question records retain their separate obligations; none closes a parent.
manifest_path = "atlas-deltas/theory371/reviewed-frontier-manifest-v1.json"
manifest = read(manifest_path)
producer_inputs = []
pending_inputs = []
for library in manifest["libraries"]:
    library_path = library["records"]["path"]
    assert pin(library_path) == library["records"]
    for i, record in enumerate(read(library_path)["records"]):
        ref = dict(manifest=library["records"],
                   **content_ref("reviewed_record_library", f"/records/{i}", record))
        row = dict(record_id=record["id"], parents=record["parents"], record_ref=ref,
                   full_record=record, pending_broad_parents_remain_pending=True,
                   proof_replay_required=False,
                   replay_only_if="Changed dependency, explicit audit/failure, or necessary input to a new proof.")
        (producer_inputs if record["record_kind"] == "scoped-result" else pending_inputs).append(row)
assert len(producer_inputs) == 114 and len(pending_inputs) == 60
producer_ref = freeze("already-adjudicated-producer-inputs-v1.json",
                      dict(schema="Theory372AdvisoryPriorScopedInputsAndPendingReceivers-v1",
                           reviewed_manifest=pin(manifest_path), scoped_input_records=producer_inputs,
                           separately_pending_records=pending_inputs,
                           mathematical_authority_unchanged=True, automatic_promotions=0))

# Validate byte pins only. External mirror provenance is deliberately not opened
# before the fresh blind packet; neither local source text nor proofs are replayed.
refs = {}
for pointer, value in walk(opening):
    if isinstance(value, dict) and isinstance(value.get("path"), str) and isinstance(value.get("sha256"), str):
        key = (value["path"], value["sha256"], value.get("commit"))
        refs.setdefault(key, []).append(pointer)
audits = []
root = ROOT.resolve()
digest_cache = {}
for (path, expected, commit), pointers in sorted(refs.items(), key=lambda item: str(item[0])):
    target = (ROOT / path).resolve()
    row = dict(path=path, expected_sha256=expected, occurrences=len(pointers),
               representative_pointer=pointers[0])
    if not target.is_relative_to(root):
        row.update(status="EXTERNAL-PROVENANCE-NOT-READ", reason="Read-only corpus/mirror source provenance is not an opening construction input.")
    elif commit:
        row.update(status="HISTORICAL-COMMIT-PIN-NOT-REPLAYED", commit=commit)
    elif not target.is_file():
        row.update(status="MISSING")
    else:
        if str(target) not in digest_cache:
            raw = target.read_bytes()
            digest_cache[str(target)] = (len(raw), sha256(raw).hexdigest())
        size, digest = digest_cache[str(target)]
        row.update(actual_bytes=size, actual_sha256=digest,
                   status="PASS" if digest == expected else "HISTORICAL-PIN-QUALIFICATION-REQUIRED")
    audits.append(row)
pin_audit_ref = freeze("embedded-pin-address-audit-v1.json",
                       dict(schema="Theory372AdvisoryEmbeddedHistoricalPinAudit-v1", opening_scope=documents["opening_scope"],
                            counts=dict(Counter(r["status"] for r in audits)), rows=audits,
                            no_external_mirror_opened=True, source_text_read=False,
                            mutable_historical_pins_do_not_rewrite_frozen_evidence=True,
                            automatic_promotions=0))

for ref in documents.values():
    assert pin(ref["path"]) == ref
ledger_raw = (ROOT / "discovery-frontier/commitments-v1.jsonl").read_bytes()
assert opening["opening_prefix"] == dict(bytes=len(ledger_raw), sha256=sha256(ledger_raw).hexdigest())
assert len(ledger_raw.splitlines()) == opening["opening_event_count"] == 1155
summary = dict(schema="Theory372AdvisoryContinuityPrepSeal-v1", status="LOSSLESS-INVENTORY-AND-COMPLETE-CROSSWALK",
               opening_scope=documents["opening_scope"], predecessor_scope=documents["predecessor_scope"],
               counts=read(inventory_ref["path"])["counts"], inventory=inventory_ref,
               assignment_crosswalk=crosswalk_ref, producer_inputs=producer_ref, embedded_pin_audit=pin_audit_ref,
               exact_opening_question_records_equal_predecessor=True,
               all63_original_parents_pending=True, every_literal_source_action_accessible=True,
               all_historical_contexts_accessible=True, ledger_mutations=0, atlas_mutations=0,
               grammar_mutations=0, source_mutations=0, commits=0, automatic_promotions=0)
seal = freeze("seal-v1.json", summary)
print(json.dumps(dict(status=summary["status"], counts=summary["counts"], seal=seal,
                     embedded_pin_audit_counts=Counter(r["status"] for r in audits)), sort_keys=True))
