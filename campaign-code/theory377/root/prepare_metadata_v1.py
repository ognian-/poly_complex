"""ADVISORY DRAFT: copy to root/prepare_metadata_v1.py only after root review.

Execution prepares candidate questions and lossless guard references; it executes
no search, corpus intake or mathematics. No outputs are produced by importing it.
"""
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
import json
import runpy
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
SCOPE = "campaign-code/theory377/execution-scope-v1.json"
REQUESTS = "campaign-code/theory377/root/prospective-requests-v1.json"
GUARDS = "campaign-code/theory377/root/prospective-guard-context-index-v1.json"
ADAPTER = "campaign-code/theory377/continuity-prep/read_inventory_v1.py"
EXPECTED = dict(parents=63, operative_facets=574, operative_bindings=2339,
                context_occurrences=5307, literal_source_actions=46,
                completed_local_input_bindings=45)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False).encode()


def pin(path):
    target = ROOT / path
    digest = sha256()
    with target.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return dict(path=path, bytes=target.stat().st_size, sha256=digest.hexdigest())


def freeze(path, value):
    payload = canonical(value) + b"\n"
    if len(payload) >= 100_000_000:
        raise ValueError("Individual request artifact exceeds repository limit")
    with (ROOT / path).open("xb") as stream:
        stream.write(payload)
    return dict(path=path, bytes=len(payload), sha256=sha256(payload).hexdigest())


def escape(value):
    return str(value).replace("~", "~0").replace("/", "~1")


def field_refs(value, document, pointer=""):
    """Index actual guard aliases recursively, retaining null as a literal value.

    Complete context references remain controlling, including receiver fields
    whose names do not contain guard. This convenience index never flattens or
    combines guards and never declares a null value guard-free.
    """
    if isinstance(value, dict):
        for key, child in value.items():
            child_pointer = pointer + "/" + escape(key)
            if "guard" in key.lower():
                raw = canonical(child)
                yield dict(key=key, document=document, json_pointer=child_pointer,
                           canonical_bytes=len(raw), canonical_sha256=sha256(raw).hexdigest(),
                           literal_null=child is None, full_record_preserved=True)
            yield from field_refs(child, document, child_pointer)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from field_refs(child, document, pointer + "/" + str(index))


def text(value):
    return value if isinstance(value, str) else canonical(value).decode()


def main():
    expected_location = ROOT / "campaign-code/theory377/root/prepare_metadata_v1.py"
    if Path(__file__).resolve() != expected_location:
        raise ValueError("Advisory draft must be reviewed and adopted at the root script path before execution")
    namespace = runpy.run_path(str(ROOT / ADAPTER))
    adapter = namespace["Adapter"]()  # One reader/cache for all637 requests.
    reader = adapter.reader
    inventory = adapter.inventory
    if any(inventory["counts"][key] != count for key, count in EXPECTED.items()):
        raise ValueError("Complete Theory377 inventory counts changed")
    scope_pin = pin(SCOPE)  # Once, not once per parent or per binding.
    scope = reader.load(scope_pin)
    predecessor = reader.load(inventory["documents"]["opening_scope"])
    if scope["questions"] != predecessor["questions"]:
        raise ValueError("Execution scope lost or changed full predecessor questions")
    documents = dict(inventory["documents"], execution_scope=scope_pin)
    parents = {q["commitment_id"]: (i, q) for i, q in enumerate(scope["questions"])}
    if len(parents) != 63:
        raise ValueError("Parent identity coverage changed")
    request_rows, guard_rows, completed_rows = [], [], []
    facets = defaultdict(list)
    owned_pairs = set()
    for entry_index, entry in enumerate(inventory["incidences"]):
        cid, fid = entry["commitment_id"], entry["facet_id"]
        if entry["operative_assignment_required"]:
            if (cid, fid) in owned_pairs:
                raise ValueError("Duplicate operative receiver binding")
            owned_pairs.add((cid, fid))
        original, reconstruction = reader.original_operative(entry, inventory["documents"])
        refs = [adapter.contexts[index] for index in entry["context_indices"]]
        contexts = [reader.resolve(ref, inventory["documents"]) for ref in refs]
        alias_refs = []
        for ref, context in zip(refs, contexts):
            alias_refs.extend(field_refs(context, ref["document"], ref["json_pointer"]))
        row = dict(commitment_id=cid, facet_id=fid,
            inventory_incidence_index=entry_index,
            original_operative_row=original,
            original_operative_reconstruction_chain=reconstruction,
            original_registered_context_ref=refs[0], current_context_ref=refs[-1],
            all_historical_context_refs=refs, all_observed_guard_alias_refs=alias_refs,
            original_parent_question_ref=adapter.parents[cid]["question_record"],
            complete_context_controls_receiver_and_guards=True,
            null_projection_does_not_erase_inherited_guards=True,
            effective_native_guard_inferred=False,
            operative_assignment_required=entry["operative_assignment_required"],
            completed_local_input_only=entry["completed_local_input_only"])
        if entry["operative_assignment_required"]:
            guard_index = len(guard_rows)
            guard_rows.append(row)
            facets[fid].append((cid, contexts, guard_index))
        else:
            completed_rows.append(row)  # Pinned inputs, not replay/search tasks.
    if len(owned_pairs) != 2339 or len(facets) != 574:
        raise ValueError("Complete operative receiver coverage changed")
    if len(completed_rows) != 45 or sum(len(row["all_historical_context_refs"])
        for row in guard_rows + completed_rows) != 5307:
        raise ValueError("Full historical context/completed input preservation changed")
    guard_pin = freeze(GUARDS, dict(schema="Theory377ProspectiveGuardContextIndex-v1",
        documents=documents, full_context_inventory=adapter.bundle["inventory"],
        bindings=guard_rows, binding_count=2339,
        completed_input_bindings=completed_rows, completed_input_binding_count=45,
        all_historical_context_occurrences=5307,
        original_guard_and_receiver_preserved=True,
        guard_alias_index_is_convenience_only=True,
        receiver_construction_executed=False, root_adjudicated=False,
        mathematics_executed=False, automatic_promotions=0))
    for cid, (index, question) in parents.items():
        parts = [question["question"], question.get("current_parent_remaining_operand", ""),
                 question["next_action"], question["root_theory376_next_action"],
                 question["root_theory376_result"]]
        query = "; ".join(dict.fromkeys(text(value) for value in parts if value))
        request_rows.append(dict(request_id="parent:" + cid, kind="parent", identity=cid,
            parent_ids=[cid], query=query, original_completion_test=question["completion_test"],
            original_next_action=question["next_action"],
            latest_theory376_next_action=question["root_theory376_next_action"],
            latest_theory376_result=question["root_theory376_result"],
            question_origin=dict(manifest=scope_pin, json_pointer="/questions/" + str(index)),
            guard_context_index=guard_pin,
            guard_context_binding_indices=[i for i, row in enumerate(guard_rows)
                                           if row["commitment_id"] == cid],
            completed_input_binding_indices=[i for i, row in enumerate(completed_rows)
                                             if row["commitment_id"] == cid],
            full_question_and_all_historical_contexts_preserved=True,
            authority="Lexical candidate only; full receiver guards remain mandatory"))
    for fid, items in sorted(facets.items()):
        parts = []
        for cid, contexts, guard_index in items:
            for context in contexts:
                # Search all recorded question/operand formulations. Guard
                # values are losslessly retained in the shared index; lexical
                # matching cannot validate or collapse those guard variants.
                values = [context[key] for key in ("explicit_prospective_request",
                          "current_remaining_operand") if context.get(key) is not None]
                if not values:
                    values = [context]
                parts.extend(text(value) for value in values)
        request_rows.append(dict(request_id="facet:" + fid, kind="facet", identity=fid,
            parent_ids=sorted({cid for cid, _, _ in items}),
            query="; ".join(dict.fromkeys(parts)),
            context_occurrences=sum(len(contexts) for _, contexts, _ in items),
            guard_context_index=guard_pin,
            guard_context_binding_indices=[index for _, _, index in items],
            full_contexts_in_pinned_inventory=True,
            authority="Lexical candidate only; complete historical/current guards retained"))
    if len(request_rows) != 637 or len({r["request_id"] for r in request_rows}) != 637:
        raise ValueError("Complete prospective request coverage changed")
    verified = reader.verify_loaded_documents()  # One final byte revalidation.
    result = freeze(REQUESTS, dict(schema="Theory377RootProspectiveRequestInventory-v1",
        requests=request_rows, parents=63, facets=574, receiver_bindings=2339,
        source_actions=46, complete_scope=scope_pin,
        full_context_inventory=adapter.bundle["inventory"], guard_context_index=guard_pin,
        operative_view=inventory["documents"]["operative_binding_view"],
        predecessor_scope=inventory["documents"]["opening_scope"],
        complete_question_equality_checked=True,
        verified_loaded_documents=verified,
        preparer=pin(str(Path(__file__).relative_to(ROOT))), adapter=pin(ADAPTER),
        mathematics_executed=False, root_adjudicated=False, automatic_promotions=0))
    print(json.dumps(dict(status="PREPARED-CANDIDATE-QUESTIONS-ONLY", requests=637,
                         result=result, guard_context_index=guard_pin), sort_keys=True))


if __name__ == "__main__":
    main()
