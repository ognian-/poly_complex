"""Parameterized, math-free successor inventory DRAFT.

This builder addresses frozen evidence and assigns root-declared operative
bindings. It does not open a campaign, set a baseline, audit sources, execute
mathematics, change a commitment, or confer authority.
"""
from pathlib import Path
from collections import Counter, defaultdict
from hashlib import sha256
import argparse
import gzip
import json

from read_successor_inventory_draft_v1 import InventoryReader, canonical, LANES

ANALYTIC_LINES = {"gamma", "rdic", "ricci", "spectral", "fox-h"}
GEOMETRY_LINES = {"hodge", "categorical-kahler", "normalization"}
INTEGRAL_LINES = {"poly", "object", "object-per-dimension", "eml", "fold", "work2",
                  "discrete-lie", "condensed-perfectoid", "higher-relations", "factorization"}


def escape(key):
    return str(key).replace("~", "~0").replace("/", "~1")


def content_ref(document, pointer, value):
    raw = canonical(value)
    return dict(document=document, json_pointer=pointer,
                canonical_bytes=len(raw), canonical_sha256=sha256(raw).hexdigest(),
                full_record_preserved=True)


def walk(value, pointer=""):
    yield pointer, value
    if isinstance(value, dict):
        for key, child in value.items():
            yield from walk(child, pointer + "/" + escape(key))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk(child, pointer + "/" + str(index))


def build_inventory(campaign, predecessor_scope, previous_inventory,
                    ownership_crosswalk, output_dir, repo_root,
                    execution_scope=None, current_adjudication_documents=None):
    reader = InventoryReader(repo_root)
    root = reader.root
    out = Path(output_dir).resolve()
    if not out.is_relative_to(root):
        raise ValueError("Output directory must remain in the selected repository root")
    previous = reader.load(predecessor_scope)
    scope_pin = execution_scope or predecessor_scope
    scope = reader.load(scope_pin)
    if scope["questions"] != previous["questions"]:
        raise ValueError("Execution opening does not preserve full predecessor questions")
    old_inventory = reader.load(previous_inventory)
    old_scope = reader.load(old_inventory["documents"]["opening_scope"])
    old_questions = {q["commitment_id"]: q for q in old_scope["questions"]}
    questions = scope["questions"]
    parent_ids = {q["commitment_id"] for q in questions}
    if len(parent_ids) != len(questions) or parent_ids != set(old_questions):
        raise ValueError("Successor parent coverage differs from the inherited complete view")
    if (set(scope["carried_commitment_ids"]) != parent_ids or
            set(scope["must_attempt_commitment_ids"]) != parent_ids):
        raise ValueError("Incomplete carried or must-attempt parent coverage")
    if any(q["status"] == "closed" for q in questions):
        raise ValueError("This pending-parent builder cannot infer a parent closure")
    view_pin = scope["operative_binding_view"]
    lifecycle_pin = scope["local_debt_lifecycle"]
    view = reader.load(view_pin)
    lifecycle = reader.load(lifecycle_pin)
    if view["local_lifecycle"] != lifecycle_pin:
        raise ValueError("Operative view and lifecycle use different evidence pins")
    historical = {tuple(p) for p in view["all_historical_pairs"]}
    operative = {tuple(p) for p in view["operative_pairs"]}
    completed = {tuple(p) for p in view["completed_local_pairs"]}
    declared_completed = {(r["commitment_id"], r["facet_id"])
                          for r in lifecycle["completed_bindings"]}
    if (completed != declared_completed or historical != operative | completed or
            operative & completed or len(operative) != len(view["operative_pairs"])):
        raise ValueError("Root lifecycle does not exactly partition historical bindings")
    documents = dict(opening_scope=scope_pin, predecessor_scope=predecessor_scope,
                     previous_operative_inventory=previous_inventory,
                     operative_binding_view=view_pin, local_debt_lifecycle=lifecycle_pin,
                     previous_ownership_crosswalk=ownership_crosswalk)
    documents.update(current_adjudication_documents or {})
    for document_pin in (current_adjudication_documents or {}).values():
        reader.load(document_pin)
    parents, parent_fields, semantic_fields, contexts, actions = [], [], [], [], []
    context_groups = defaultdict(list)
    for i, question in enumerate(questions):
        cid = question["commitment_id"]
        old = old_questions[cid]
        for key in ("question", "completion_test", "next_action"):
            if question[key] != old[key]:
                raise ValueError("Original literal parent field changed: " + key)
        source_key = "accepted_pending_source_actions_from_theory368"
        if question.get(source_key, []) != old.get(source_key, []):
            raise ValueError("Original literal source actions changed")
        current = question["current_facet_receiver_interpretations"]
        inherited = old["current_facet_receiver_interpretations"]
        if current[:len(inherited)] != inherited:
            raise ValueError("Historical context occurrences are not a literal prefix")
        pointer = f"/questions/{i}"
        parents.append(dict(commitment_id=cid, lines=question["lines"],
                            original_question=question["question"],
                            original_completion_test=question["completion_test"],
                            question_record=content_ref("opening_scope", pointer, question),
                            predecessor_record=content_ref("predecessor_scope", pointer,
                                                           previous["questions"][i]),
                            full_parent_closed=False))
        for key, value in question.items():
            parent_fields.append(dict(commitment_id=cid, key=key,
                                      **content_ref("opening_scope", pointer + "/" + escape(key), value)))
        for j, context in enumerate(current):
            row = dict(commitment_id=cid, facet_id=context["facet_id"], occurrence_index=j,
                       **content_ref("opening_scope", pointer + f"/current_facet_receiver_interpretations/{j}", context))
            context_groups[cid, context["facet_id"]].append(len(contexts))
            contexts.append(row)
        for j, action in enumerate(question.get(source_key, [])):
            actions.append(dict(commitment_id=cid, action_index=j, literal_action=action,
                                full_action_ref=content_ref("opening_scope", pointer + f"/{source_key}/{j}", action)))
    if set(context_groups) != historical:
        raise ValueError("Historical scope bindings differ from the operative root view")
    for pointer, value in walk(scope):
        if isinstance(value, dict):
            for key, child in value.items():
                if any(term in key.lower() for term in ("question", "test", "action")):
                    semantic_fields.append(dict(key=key, **content_ref("opening_scope", pointer + "/" + escape(key), child)))
    old_rows = {(r["commitment_id"], r["facet_id"]): (i, r)
                for i, r in enumerate(old_inventory["incidences"])}
    if len(old_rows) != len(old_inventory["incidences"]) or not set(old_rows) <= historical:
        raise ValueError("Previous compact inventory lost or duplicated a binding")
    incidences = []
    for pair in sorted(historical):
        cid, fid = pair
        indices = context_groups[pair]
        entry = dict(commitment_id=cid, facet_id=fid, context_indices=indices,
                     latest_context_ref=contexts[indices[-1]],
                     operative_assignment_required=pair in operative,
                     completed_local_input_only=pair in completed,
                     original_registered_guard_and_receiver_must_be_retained=True,
                     original_target_execution_inferred=False)
        if pair in old_rows:
            index, original = old_rows[pair]
            entry["inherited_operative_record"] = content_ref(
                "previous_operative_inventory", f"/incidences/{index}", original)
        else:
            entry["new_registered_context_ref"] = contexts[indices[0]]
        # Resolve now, not after assignment: this catches every compact hop.
        original, _ = reader.original_operative(entry, documents)
        if (original["commitment_id"], original["facet_id"]) != pair:
            raise ValueError("Original guard/receiver reconstruction changed binding identity")
        incidences.append(entry)
    crosswalk = reader.load(ownership_crosswalk)["crosswalk"]
    primary = {row["commitment_id"]: row["primary_lane"] for row in crosswalk}
    if len(primary) != len(crosswalk) or set(primary) != parent_ids or not set(primary.values()) <= set(LANES):
        raise ValueError("Inherited ownership does not partition every parent")
    new_crosswalk = []
    for parent in parents:
        cid, lines = parent["commitment_id"], set(parent["lines"])
        lanes = {primary[cid]}
        for lane, line_set in (("analytic", ANALYTIC_LINES), ("geometry", GEOMETRY_LINES),
                               ("integral-history", INTEGRAL_LINES)):
            if lines & line_set:
                lanes.add(lane)
        if lines & {"all-lines", "search"}:
            lanes.update(LANES)
        new_crosswalk.append(dict(commitment_id=cid, primary_lane=primary[cid],
                                  secondary_lanes=sorted(lanes - {primary[cid]}),
                                  full_question_ref=parent["question_record"], lines=parent["lines"],
                                  substantive_primary_pass_required=True,
                                  shared_family_is_not_independent_evidence=True))
    out.mkdir(parents=True, exist_ok=True)
    written = []

    def freeze(name, value, compressed=False):
        raw = canonical(value) + b"\n"
        payload = gzip.compress(raw, compresslevel=9, mtime=0) if compressed else raw
        if len(payload) >= 100_000_000:
            raise ValueError("Individual draft artifact exceeds the repository file limit")
        path = out / name
        if path.exists() and path.read_bytes() != payload:
            raise ValueError("Refusing to rewrite an existing frozen draft artifact")
        path.write_bytes(payload)
        ref = dict(path=str(path.relative_to(root)), bytes=len(payload), sha256=sha256(payload).hexdigest())
        if compressed:
            ref.update(encoding="gzip", uncompressed_bytes=len(raw), uncompressed_sha256=sha256(raw).hexdigest())
        written.append(ref)
        return ref

    context_ref = freeze("all-context-occurrences-v1.json", dict(documents=documents, contexts=contexts,
                         occurrences=len(contexts), independent_examples_inferred=0, automatic_promotions=0))
    parent_ref = freeze("literal-parent-field-index-v1.json.gz", dict(documents=documents,
                        fields=parent_fields, automatic_promotions=0), True)
    semantic_ref = freeze("historical-question-test-action-index-v1.json.gz", dict(documents=documents,
                          fields=semantic_fields, automatic_promotions=0), True)
    source_ref = freeze("all-literal-source-actions-v1.json", dict(documents=documents,
                        source_actions=actions, source_actions_count=len(actions), mirror_content_consumed=False,
                        automatic_promotions=0))
    counts = dict(parents=len(parents), historical_facets=len({p[1] for p in historical}),
                  historical_bindings=len(historical), operative_facets=len({p[1] for p in operative}),
                  operative_bindings=len(operative), completed_local_input_bindings=len(completed),
                  context_occurrences=len(contexts), literal_source_actions=len(actions),
                  inherited_bindings=len(old_rows), new_bindings=len(historical - set(old_rows)),
                  direct_parent_fields=len(parent_fields), recursive_question_test_action_fields=len(semantic_fields),
                  prospective_parent_requests=len(parents), prospective_facet_requests=len({p[1] for p in operative}),
                  prospective_total_requests=len(parents) + len({p[1] for p in operative}))
    inventory_ref = freeze("operative-inventory-v1.json", dict(schema="PortableAdvisorySuccessorContinuityInventory-v1",
                           proposed_campaign=campaign, documents=documents, parent_records=parents,
                           top_fields=[dict(key=k, **content_ref("opening_scope", "/" + escape(k), v))
                                       for k, v in scope.items()], incidences=incidences,
                           context_occurrences=context_ref, literal_parent_fields=parent_ref,
                           historical_question_test_action_fields=semantic_ref, literal_source_actions=source_ref,
                           counts=counts, authority="Advisory addressing and assignment only.",
                           successor_execution_claimed=False, automatic_promotions=0))
    crosswalk_ref = freeze("assignment-crosswalk-v1.json", dict(inventory=inventory_ref, documents=documents,
                           crosswalk=new_crosswalk, primary_ownership_counts=dict(Counter(primary.values())),
                           automatic_promotions=0))
    assignment_refs = {}
    for lane in LANES:
        owned = {cid for cid, owner in primary.items() if owner == lane}
        selected = [i for i, r in enumerate(incidences)
                    if r["commitment_id"] in owned and r["operative_assignment_required"]]
        assignment_refs[lane] = freeze(f"assignment-{lane}-v1.json", dict(lane=lane,
            inventory=inventory_ref, documents=documents, context_inventory=context_ref,
            literal_source_action_inventory=source_ref, assignment_crosswalk=crosswalk_ref,
            primary_parent_ids=sorted(owned),
            secondary_parent_ids=sorted(r["commitment_id"] for r in new_crosswalk if lane in r["secondary_lanes"]),
            full_primary_parent_records=[r for r in parents if r["commitment_id"] in owned],
            owned_incidence_indices=selected,
            completed_local_input_indices=[i for i, r in enumerate(incidences)
                                          if r["commitment_id"] in owned and r["completed_local_input_only"]],
            owned_source_action_indices=[i for i, r in enumerate(actions) if r["commitment_id"] in owned],
            owned_facet_ids=sorted({incidences[i]["facet_id"] for i in selected}),
            historical_proofs_are_inputs_not_replay_tasks=True, automatic_promotions=0))
    requests = freeze("prospective-request-inventory-v1.json", dict(inventory=inventory_ref,
        parent_requests=[dict(commitment_id=r["commitment_id"], full_question_ref=r["question_record"]) for r in parents],
        facet_requests=[dict(facet_id=fid, operative_incidence_indices=[i for i, r in enumerate(incidences)
                       if r["facet_id"] == fid and r["operative_assignment_required"]]) for fid in sorted({p[1] for p in operative})],
        request_count=counts["prospective_total_requests"], queries_executed=0,
        automatic_promotions=0))
    verified = reader.verify_loaded_documents()
    bundle_ref = freeze("bundle-v1.json", dict(schema="PortableAdvisorySuccessorBundle-v1", proposed_campaign=campaign,
        predecessor_scope=predecessor_scope, execution_scope=execution_scope,
        inventory=inventory_ref, assignments=assignment_refs, request_inventory=requests,
        artifacts=list(written), counts=counts, verified_input_documents=verified,
        successor_opened=False, baseline_set=False, ledger_mutations=0, source_reads=0,
        atlas_mutations=0, grammar_mutations=0, automatic_promotions=0))
    return bundle_ref


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-spec", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()
    spec = json.loads(Path(args.input_spec).read_bytes())
    result = build_inventory(output_dir=args.output_dir, repo_root=args.repo_root, **spec)
    print(json.dumps(result, sort_keys=True))
