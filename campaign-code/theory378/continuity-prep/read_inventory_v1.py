"""Explicitly pinned, advisory Theory378 inventory access.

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

BUNDLE = {'path': 'campaign-code/theory378/continuity-prep/generated/bundle-v1.json', 'bytes': 4186, 'sha256': '70559d21447f4b91cd662e83a180c4a9ec7438c5d7f5edb0ca0457f0e90cc438'}
EXPECTED_COUNTS = {'parents': 63, 'operative_facets': 557, 'operative_bindings': 2298, 'historical_facets': 587, 'historical_bindings': 2384, 'context_occurrences': 5307, 'literal_source_actions': 46, 'completed_local_input_bindings': 86}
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
            raise ValueError("Frozen Theory378 count mismatch")
        if self.bundle["execution_scope"] is None:
            raise ValueError("This adapter requires the complete draft opening scope")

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
                    latest_successor_fields={k: v for k, v in original.items()
                        if "theory377" in k or k in (
                            "current_parent_remaining_operand", "retained_guards",
                            "current_local_debt_separate_from_historical_advice")},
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
                      guard_rule="Every full historical context controls; null or absent projected guards erase no inherited alias.",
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
                    source_actions=[dict(inventory_ordinal=i, **self.actions[i])
                                    for i in SOURCE_ACTION_LANE_ORDINALS[lane]],
                    secondary_parent_ids=assignment["secondary_parent_ids"],
                    completed_local_input_indices=assignment["completed_local_input_indices"],
                    completed_local_inputs=self.completed_local_input_payload(lane, all_contexts),
                    latest_successor_fronts=self.successor_front_payload(),
                    successor_execution_claimed=False, mathematics_executed=False, root_adjudicated=False, automatic_promotions=0)

    def completed_local_input_payload(self, lane=None, all_contexts=False):
        """Return all completed bindings and exact lifecycle records as inputs."""
        lifecycle = self.reader.load(self.documents["local_debt_lifecycle"])
        records = {(r["commitment_id"], r["facet_id"]): r
                   for r in lifecycle["completed_bindings"]}
        indices = (self.assignment(lane)["completed_local_input_indices"] if lane else
                   [i for i, r in enumerate(self.inventory["incidences"])
                    if r["completed_local_input_only"]])
        return [dict(inventory_incidence_index=i,
                     binding=self.binding_payload(r["commitment_id"], r["facet_id"], all_contexts),
                     completed_lifecycle_record=records[r["commitment_id"], r["facet_id"]],
                     replay_required=False)
                for i in indices for r in [self.inventory["incidences"][i]]]

    def successor_front_payload(self):
        """Literal latest handoff fields; no historical priority rewrite."""
        scope = self.reader.load(self.documents["opening_scope"])
        keys = [k for k in scope if "theory377" in k or k in (
            "primary_frontier", "priority_order", "current_accepted_discovery_backlog",
            "operative_binding_view", "local_debt_lifecycle",
            "accepted_discussion_supplements_for_theory378",
            "discussion_supplement_integration", "paper_to_execution_allocation")]
        return dict(source_scope=self.documents["opening_scope"],
                    literal_fields={k: scope[k] for k in keys},
                    priority_order_is_literal_historical_field=True,
                    latest_campaign_fields_take_no_inferred_authority=True)

    def parent_field_payload(self, commitment_id, key):
        """Read any unchanged full parent field, including nested history."""
        return self.parent_payload(commitment_id, full_record=True)[key]

    def context_payload(self, index):
        return self.reader.resolve(self.contexts[index], self.documents)

    def guard_alias_payload(self, commitment_id, facet_id):
        """All literal recursive aliases. Hash text and null stay literal."""
        from hashlib import sha256
        canonical = _READER["canonical"]

        def visit(value, ref, pointer):
            if isinstance(value, dict):
                for key, child in value.items():
                    path = pointer + "/" + key.replace("~", "~0").replace("/", "~1")
                    if "guard" in key.lower():
                        raw = canonical(child)
                        yield dict(key=key, literal_value=child, literal_null=child is None,
                            full_field_ref=dict(document=ref["document"], json_pointer=path,
                                canonical_bytes=len(raw), canonical_sha256=sha256(raw).hexdigest(),
                                full_record_preserved=True))
                    yield from visit(child, ref, path)
            elif isinstance(value, list):
                for i, child in enumerate(value):
                    yield from visit(child, ref, pointer + "/" + str(i))
        entry = self.entries[commitment_id, facet_id]
        return [alias for i in entry["context_indices"] for ref in [self.contexts[i]]
                for alias in visit(self.reader.resolve(ref, self.documents), ref, ref["json_pointer"])]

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
