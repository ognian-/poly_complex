"""Contained, content-pinned advisory reader for the compact opening inventory.

Import resolve()/lane_payload() to consume complete records. This reader neither
changes the authoritative scope representation nor confers mathematical authority.
"""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import argparse
import gzip
import json

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode()


@lru_cache(maxsize=16)
def _pinned_json(path, digest, size):
    target = (ROOT / path).resolve()
    if not target.is_relative_to(ROOT.resolve()) or not target.is_file():
        raise ValueError("Missing or uncontained inventory document")
    raw = target.read_bytes()
    if len(raw) != size or sha256(raw).hexdigest() != digest:
        raise ValueError("Inventory document pin mismatch")
    if raw.startswith(b"\x1f\x8b"):
        raw = gzip.decompress(raw)
    return json.loads(raw)


def load(ref):
    return _pinned_json(ref["path"], ref["sha256"], ref["bytes"])


def resolve(ref, documents):
    value = load(documents[ref["document"]])
    pointer = ref["json_pointer"]
    if pointer:
        if not pointer.startswith("/"):
            raise ValueError("Malformed RFC6901 pointer")
        for segment in pointer[1:].split("/"):
            key = segment.replace("~1", "/").replace("~0", "~")
            value = value[int(key)] if isinstance(value, list) else value[key]
    raw = canonical(value)
    if (len(raw) != ref["canonical_bytes"] or
            sha256(raw).hexdigest() != ref["canonical_sha256"]):
        raise ValueError("Inventory pointer payload mismatch")
    return value


def lane_payload(lane):
    assignment = json.loads((HERE / f"assignment-{lane}-v1.json").read_bytes())
    inventory = load(assignment["inventory"])
    context_inventory = load(assignment["context_inventory"])
    source_inventory = load(assignment["literal_source_action_inventory"])
    documents = inventory["documents"]
    questions = [resolve(r["question_record"], documents)
                 for r in assignment["full_primary_parent_records"]]
    incidences = []
    for index in assignment["owned_incidence_indices"]:
        entry = inventory["incidences"][index]
        context_rows = [context_inventory["contexts"][i] for i in entry["context_indices"]]
        contexts = [resolve(r, documents) for r in context_rows]
        old_ref = entry.get("inherited_operative_record")
        if old_ref:
            original = resolve(old_ref, documents)
        else:
            f = contexts[-1]
            original = dict(commitment_id=entry["commitment_id"], facet_id=entry["facet_id"],
                            remaining_operand=f["current_remaining_operand"],
                            guards=f["literal_registered_guards"],
                            prior_receiver=dict(manifest=documents["opening_scope"],
                                                json_pointer=context_rows[-1]["json_pointer"],
                                                full_record_preserved=True))
        incidences.append(dict(original_operative_row=original,
                               complete_context_occurrences=contexts,
                               all_context_refs=context_rows,
                               current_context=contexts[-1],
                               historic_local_proofs_are_inputs_not_replay_tasks=True))
    source_actions = [source_inventory["source_actions"][i]
                      for i in assignment["owned_source_action_indices"]]
    return dict(lane=lane, questions=questions, incidences=incidences,
                source_actions=source_actions, secondary_parent_ids=assignment["secondary_parent_ids"],
                automatic_promotions=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lane", choices=("analytic", "geometry", "integral-history"))
    parser.add_argument("--counts-only", action="store_true")
    args = parser.parse_args()
    payload = lane_payload(args.lane)
    if args.counts_only:
        print(json.dumps(dict(lane=args.lane, parents=len(payload["questions"]),
                              bindings=len(payload["incidences"]),
                              facets=len({r["original_operative_row"]["facet_id"] for r in payload["incidences"]}),
                              contexts=sum(len(r["complete_context_occurrences"]) for r in payload["incidences"]),
                              source_actions=len(payload["source_actions"]),
                              full_payload_pin_checked=True, automatic_promotions=0), sort_keys=True))
    else:
        print(json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
