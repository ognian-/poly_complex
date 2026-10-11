"""Explicitly pinned, advisory Theory376 inventory access.

The compact APIs return literal original/current inputs and pinned references to
the complete history. Full parent scopes and all context payloads are opt-in.
No API executes research or changes authority.
"""
from pathlib import Path
import argparse
import json
import runpy

_READER = runpy.run_path(str(Path(__file__).resolve().parent / "read_successor_inventory_draft_v1.py"))
InventoryReader, LANES, ROOT = (_READER[k] for k in ("InventoryReader", "LANES", "ROOT"))

BUNDLE = {'path': 'campaign-code/theory376/continuity-prep/generated/bundle-v1.json', 'bytes': 4021, 'sha256': 'b040cd395fddf882ca252c6b3317c699ee0a37885c8c0d61d75aa3ca0ccbfcfd'}
EXPECTED_COUNTS = {'parents': 63, 'operative_facets': 554, 'operative_bindings': 2259, 'historical_facets': 563, 'historical_bindings': 2295, 'context_occurrences': 5218, 'literal_source_actions': 46, 'completed_local_input_bindings': 36}
SOURCE_ACTION_LANE_ORDINALS = {
    "analytic": [3, 4, 5, 6, 7, 14, 28, 29, 38, 39, 40, 45],
    "geometry": [0, 1, 2, 9, 10, 11, 31, 35, 36, 37, 41, 42],
    "integral-history": [8, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23,
                         24, 25, 26, 27, 30, 32, 33, 34, 43, 44],
}


class Adapter:
    def __init__(self, repo_root=ROOT):
        self.reader = InventoryReader(repo_root)
        self.bundle = self.reader.load(BUNDLE)
        self.inventory = self.reader.load(self.bundle["inventory"])
        self.documents = self.inventory["documents"]
        self.contexts = self.reader.load(self.inventory["context_occurrences"])["contexts"]
        self.actions = self.reader.load(self.inventory["literal_source_actions"])["source_actions"]
        self.parents = {r["commitment_id"]: r for r in self.inventory["parent_records"]}
        self.entries = {(r["commitment_id"], r["facet_id"]): r
                        for r in self.inventory["incidences"]}
        if any(self.inventory["counts"][k] != v for k, v in EXPECTED_COUNTS.items()):
            raise ValueError("Frozen Theory376 count mismatch")
        if self.bundle["execution_scope"] is not None:
            raise ValueError("This adapter addresses the pre-execution engineering draft")

    def assignment(self, lane):
        if lane not in LANES:
            raise ValueError("Unknown constructor lane")
        value = self.reader.load(self.bundle["assignments"][lane])
        if value["owned_source_action_indices"] != SOURCE_ACTION_LANE_ORDINALS[lane]:
            raise ValueError("Frozen source-action ownership mismatch")
        return value

    def counts(self, lane=None):
        if lane is None:
            result = dict(self.inventory["counts"])
        else:
            assignment = self.assignment(lane)
            entries = [self.inventory["incidences"][i]
                       for i in assignment["owned_incidence_indices"]]
            result = dict(lane=lane, parents=len(assignment["primary_parent_ids"]),
                          operative_bindings=len(entries),
                          operative_facets=len(assignment["owned_facet_ids"]),
                          operative_contexts=sum(len(r["context_indices"]) for r in entries),
                          completed_local_inputs=len(assignment["completed_local_input_indices"]),
                          literal_source_actions=len(assignment["owned_source_action_indices"]),
                          source_action_lane_ordinals=SOURCE_ACTION_LANE_ORDINALS[lane])
        return dict(result, successor_execution_claimed=False, mathematics_executed=False, root_adjudicated=False, automatic_promotions=0)

    def parent_payload(self, commitment_id, full_record=False):
        parent = self.parents[commitment_id]
        original = self.reader.resolve(parent["question_record"], self.documents)
        if full_record:
            return original
        return dict(commitment_id=commitment_id, lines=parent["lines"],
                    question=original["question"], completion_test=original["completion_test"],
                    next_action=original["next_action"],
                    full_question_ref=parent["question_record"],
                    all_literal_parent_fields_ref=self.inventory["literal_parent_fields"],
                    full_parent_closed=False)

    def binding_payload(self, commitment_id, facet_id, all_contexts=False):
        entry = self.entries[commitment_id, facet_id]
        refs = [self.contexts[i] for i in entry["context_indices"]]
        original, chain = self.reader.original_operative(entry, self.documents)
        result = dict(commitment_id=commitment_id, facet_id=facet_id,
                      original_operative_row=original,
                      original_registered_context=self.reader.resolve(refs[0], self.documents),
                      current_context=self.reader.resolve(refs[-1], self.documents),
                      all_context_refs=refs,
                      original_operative_reconstruction_chain=chain,
                      literal_parent_question_record_ref=self.parents[commitment_id]["question_record"],
                      operative_assignment_required=entry["operative_assignment_required"],
                      completed_local_input_only=entry["completed_local_input_only"],
                      historic_local_proofs_are_inputs_not_replay_tasks=True)
        if all_contexts:
            result["complete_context_occurrences"] = [self.reader.resolve(r, self.documents) for r in refs]
        return result

    def compact_lane_payload(self, lane, all_contexts=False):
        assignment = self.assignment(lane)
        entries = [self.inventory["incidences"][i] for i in assignment["owned_incidence_indices"]]
        if any(not r["operative_assignment_required"] for r in entries):
            raise ValueError("Completed binding was assigned as operative")
        return dict(lane=lane,
                    questions=[self.parent_payload(cid) for cid in assignment["primary_parent_ids"]],
                    incidences=[self.binding_payload(r["commitment_id"], r["facet_id"], all_contexts)
                                for r in entries],
                    source_actions=[self.actions[i] for i in SOURCE_ACTION_LANE_ORDINALS[lane]],
                    secondary_parent_ids=assignment["secondary_parent_ids"],
                    completed_local_input_indices=assignment["completed_local_input_indices"],
                    successor_execution_claimed=False, mathematics_executed=False, root_adjudicated=False, automatic_promotions=0)

    def source_action_payload(self, lane):
        assignment = self.assignment(lane)
        return dict(lane=lane, source_actions=[dict(inventory_ordinal=i, **self.actions[i])
                    for i in assignment["owned_source_action_indices"]],
                    successor_execution_claimed=False, mathematics_executed=False, root_adjudicated=False, automatic_promotions=0)

    def verify(self):
        return self.reader.verify_loaded_documents()


def _call(method, *args, **kwargs):
    adapter = Adapter()
    result = getattr(adapter, method)(*args, **kwargs)
    adapter.verify()
    return result


def counts(lane=None):
    return _call("counts", lane)


def compact_lane_payload(lane, all_contexts=False):
    return _call("compact_lane_payload", lane, all_contexts)


def binding_payload(commitment_id, facet_id, all_contexts=False):
    return _call("binding_payload", commitment_id, facet_id, all_contexts)


def parent_payload(commitment_id, full_record=False):
    return _call("parent_payload", commitment_id, full_record)


def source_action_payload(lane):
    return _call("source_action_payload", lane)


def lane_payload(lane):
    """Compatibility API: explicitly request the complete, larger lane payload."""
    adapter = Adapter()
    result = adapter.reader.lane_payload(lane, BUNDLE)
    adapter.verify()
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lane", nargs="?", choices=LANES)
    args = parser.parse_args()
    print(json.dumps(counts(args.lane), sort_keys=True))
