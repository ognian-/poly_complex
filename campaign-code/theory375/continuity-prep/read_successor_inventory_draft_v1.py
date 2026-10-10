"""Advisory successor inventory reader; no research authority or execution.

Compact inherited rows are followed using each referenced inventory's OWN
document namespace. Original operative rows and current interpretations remain
separate. Every hop is contained and byte- and canonical-content-pinned.
"""
from pathlib import Path, PurePosixPath
from hashlib import sha256
import argparse
import gzip
import json
import re

ROOT = next((p for p in [*Path(__file__).resolve().parents, Path.cwd()]
             if (p / "research-continuity-protocol.md").is_file()), Path.cwd())
LANES = ("analytic", "geometry", "integral-history")


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode()


class InventoryReader:
    def __init__(self, repo_root=ROOT):
        self.root = Path(repo_root).resolve()
        self.cache = {}

    def path(self, path):
        if not isinstance(path, str):
            raise ValueError("Document path must be a repository-relative string")
        parts = PurePosixPath(path)
        if parts.is_absolute() or ".." in parts.parts:
            raise ValueError("Uncontained inventory document")
        target = (self.root / path).resolve()
        if not target.is_relative_to(self.root) or not target.is_file():
            raise ValueError("Missing or uncontained inventory document")
        return target

    def load(self, pin):
        target = self.path(pin["path"])
        key = (pin["path"], pin["bytes"], pin["sha256"])
        stat = target.stat()
        signature = (stat.st_dev, stat.st_ino, stat.st_size,
                     stat.st_mtime_ns, stat.st_ctime_ns)
        if key in self.cache and self.cache[key][0] == signature:
            return self.cache[key][1]
        raw = target.read_bytes()
        if len(raw) != pin["bytes"] or sha256(raw).hexdigest() != pin["sha256"]:
            raise ValueError("Inventory document pin mismatch")
        if raw.startswith(b"\x1f\x8b"):
            raw = gzip.decompress(raw)
            if "uncompressed_bytes" in pin and len(raw) != pin["uncompressed_bytes"]:
                raise ValueError("Inventory uncompressed byte mismatch")
            if ("uncompressed_sha256" in pin and
                    sha256(raw).hexdigest() != pin["uncompressed_sha256"]):
                raise ValueError("Inventory uncompressed pin mismatch")
        value = json.loads(raw)
        self.cache[key] = (signature, value)
        return value

    def verify_loaded_documents(self):
        """End-of-operation byte verification; cached reads are not final seals."""
        for path, size, digest in tuple(self.cache):
            raw = self.path(path).read_bytes()
            if len(raw) != size or sha256(raw).hexdigest() != digest:
                raise ValueError("Inventory document changed during operation")
        return len(self.cache)

    def resolve(self, ref, documents):
        value = self.load(documents[ref["document"]])
        pointer = ref["json_pointer"]
        if pointer:
            if not isinstance(pointer, str) or not pointer.startswith("/"):
                raise ValueError("Malformed RFC6901 pointer")
            for segment in pointer[1:].split("/"):
                if re.search(r"~(?![01])", segment):
                    raise ValueError("Malformed RFC6901 escape")
                key = segment.replace("~1", "/").replace("~0", "~")
                if isinstance(value, list):
                    if not re.fullmatch(r"0|[1-9][0-9]*", key):
                        raise ValueError("Noncanonical array index")
                    value = value[int(key)]
                elif isinstance(value, dict):
                    value = value[key]
                else:
                    raise ValueError("Pointer descends through a scalar")
        raw = canonical(value)
        if (len(raw) != ref["canonical_bytes"] or
                sha256(raw).hexdigest() != ref["canonical_sha256"]):
            raise ValueError("Inventory pointer payload mismatch")
        return value

    def original_operative(self, entry, documents):
        """Iteratively follow any number of compact generations to the leaf."""
        expected = (entry["commitment_id"], entry["facet_id"])
        chain = []
        seen = set()
        while True:
            if (entry.get("commitment_id"), entry.get("facet_id")) != expected:
                raise ValueError("Inherited operative binding identity mismatch")
            if "guards" in entry and "remaining_operand" in entry:
                return entry, chain
            old_ref = entry.get("inherited_operative_record")
            if old_ref:
                document_pin = documents[old_ref["document"]]
                token = (document_pin["path"], document_pin["sha256"],
                         old_ref["json_pointer"], old_ref["canonical_sha256"])
                if token in seen:
                    raise ValueError("Cyclic inherited operative reference")
                seen.add(token)
                previous_inventory = self.load(document_pin)
                original = self.resolve(old_ref, documents)
                chain.append(dict(document_pin=document_pin, full_row_ref=old_ref))
                if "guards" in original and "remaining_operand" in original:
                    entry = original
                else:
                    if not isinstance(previous_inventory.get("documents"), dict):
                        raise ValueError("Inherited compact row lacks its document namespace")
                    entry, documents = original, previous_inventory["documents"]
                continue
            new_ref = entry.get("new_registered_context_ref")
            if new_ref is None:
                new_ref = entry.get("new_theory371_operative_record")
            if new_ref is None:
                raise ValueError("Compact row lacks pinned original operative input")
            context = self.resolve(new_ref, documents)
            if context["facet_id"] != expected[1]:
                raise ValueError("Registered context facet identity mismatch")
            leaf = dict(commitment_id=expected[0], facet_id=expected[1],
                        remaining_operand=context["current_remaining_operand"],
                        guards=context["literal_registered_guards"],
                        prior_receiver=dict(manifest=documents[new_ref["document"]],
                                            json_pointer=new_ref["json_pointer"],
                                            full_record_preserved=True))
            chain.append(dict(document_pin=documents[new_ref["document"]],
                              full_registered_context_ref=new_ref))
            return leaf, chain

    def lane_payload(self, lane, bundle_pin):
        if lane not in LANES:
            raise ValueError("Unknown constructor lane")
        bundle = self.load(bundle_pin)
        assignment = self.load(bundle["assignments"][lane])
        inventory = self.load(assignment["inventory"])
        context_inventory = self.load(assignment["context_inventory"])
        source_inventory = self.load(assignment["literal_source_action_inventory"])
        documents = inventory["documents"]
        questions = [self.resolve(r["question_record"], documents)
                     for r in assignment["full_primary_parent_records"]]
        incidences = []
        for index in assignment["owned_incidence_indices"]:
            entry = inventory["incidences"][index]
            if not entry["operative_assignment_required"]:
                raise ValueError("Completed binding was assigned as operative")
            refs = [context_inventory["contexts"][i] for i in entry["context_indices"]]
            contexts = [self.resolve(ref, documents) for ref in refs]
            original, chain = self.original_operative(entry, documents)
            incidences.append(dict(original_operative_row=original,
                                   complete_context_occurrences=contexts,
                                   all_context_refs=refs,
                                   original_registered_context=contexts[0],
                                   current_context=contexts[-1],
                                   original_operative_reconstruction_chain=chain,
                                   literal_parent_question_record_ref=next(
                                       r["question_record"] for r in inventory["parent_records"]
                                       if r["commitment_id"] == entry["commitment_id"]),
                                   historic_local_proofs_are_inputs_not_replay_tasks=True))
        actions = [source_inventory["source_actions"][i]
                   for i in assignment["owned_source_action_indices"]]
        return dict(lane=lane, questions=questions, incidences=incidences,
                    source_actions=actions,
                    secondary_parent_ids=assignment["secondary_parent_ids"],
                    completed_local_inputs=assignment["completed_local_input_indices"],
                    automatic_promotions=0, successor_execution_claimed=False)


def lane_payload(lane, bundle_pin, repo_root=ROOT):
    """Importable adapter; callers supply the frozen bundle pin explicitly."""
    reader = InventoryReader(repo_root)
    payload = reader.lane_payload(lane, bundle_pin)
    reader.verify_loaded_documents()
    return payload


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lane", choices=LANES)
    parser.add_argument("--bundle-pin", required=True,
                        help="JSON file containing the externally pinned bundle reference")
    parser.add_argument("--repo-root", default=str(ROOT))
    parser.add_argument("--counts-only", action="store_true")
    args = parser.parse_args()
    reader = InventoryReader(args.repo_root)
    payload = reader.lane_payload(args.lane, json.loads(Path(args.bundle_pin).read_bytes()))
    loaded = reader.verify_loaded_documents()
    if args.counts_only:
        payload = dict(lane=args.lane, parents=len(payload["questions"]),
                       bindings=len(payload["incidences"]),
                       facets=len({r["original_operative_row"]["facet_id"] for r in payload["incidences"]}),
                       contexts=sum(len(r["complete_context_occurrences"]) for r in payload["incidences"]),
                       source_actions=len(payload["source_actions"]),
                       verified_loaded_documents=loaded,
                       successor_execution_claimed=False, automatic_promotions=0)
    print(json.dumps(payload, ensure_ascii=False, sort_keys=True))
