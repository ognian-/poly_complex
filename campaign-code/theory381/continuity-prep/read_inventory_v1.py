"""Explicitly pinned, advisory Theory381 inventory access.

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

BUNDLE = json.loads((Path(__file__).resolve().parent / "bundle-pin-v1.json").read_bytes())
HISTORICAL_INPUTS = json.loads((Path(__file__).resolve().parent / "historical-input-pin-v1.json").read_bytes())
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
        self.literal_parents = {r["commitment_id"]: r for r in
            self.reader.load(self.documents["opening_scope"])["questions"]}
        self.historical_inputs = self.reader.load(HISTORICAL_INPUTS)
        self.entries = {(r["commitment_id"], r["facet_id"]): r
                        for r in self.inventory["incidences"]}
        self.coverage = self.reader.load(self.documents["latest_complete_coverage"])
        self.coverage_indices = {(r["commitment_id"], r["facet_id"]): i
                                 for i, r in enumerate(self.coverage["rows"])}
        self.residuals = self.reader.load(self.documents["latest_residual_decisions"])
        self.lifecycle = self.reader.load(self.documents["local_debt_lifecycle"])
        self.clauses = self.lifecycle["partial_completed_clauses"]
        self.portfolio = self.reader.load(self.documents["latest_successor_test_portfolio"])
        prior_bundle = self.reader.load(self.portfolio["complete_assignment_bundle"])
        self.portfolio_documents = self.reader.load(prior_bundle["inventory"])["documents"]
        self.test_binding_indices, self.test_parent_indices = {}, {}
        for i, test in enumerate(self.portfolio["tests"]):
            for binding in test["existing_bindings"]:
                pair = (binding["commitment_id"], binding["facet_id"])
                self.test_binding_indices.setdefault(pair, []).append(i)
            for ref in test["declared_parent_question_refs"]:
                parent = self.reader.resolve(ref, self.portfolio_documents)
                self.test_parent_indices.setdefault(parent["commitment_id"], []).append(i)
        self.residual_binding_ids = {}
        for record_id, residual in self.residuals["residual_targets"].items():
            for binding in residual.get("existing_bindings", []) + residual.get("cross_line_guard_bindings", []):
                pair = (binding["commitment_id"], binding["facet_id"])
                self.residual_binding_ids.setdefault(pair, []).append(record_id)
        self.clause_binding_indices = {}
        for i, clause in enumerate(self.clauses):
            for binding in clause.get("existing_bindings", []):
                pair = (binding["commitment_id"], binding["facet_id"])
                self.clause_binding_indices.setdefault(pair, []).append(i)
        if any(self.inventory["counts"][k] != v for k, v in EXPECTED_COUNTS.items()):
            raise ValueError("Frozen Theory381 count mismatch")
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
        result["new_completed_scoped_clauses"] = len(self.completed_scoped_clause_payload(lane))
        result["newest_root_successor_tests"] = len(self.successor_test_payload(lane))
        return dict(result, successor_execution_claimed=False, mathematics_executed=False, root_adjudicated=False, automatic_promotions=0)

    def latest_ref(self, document, pointer, value):
        """An exact literal current-adjudication reference, not a new claim."""
        from hashlib import sha256
        raw = _READER["canonical"](value)
        return dict(document=document, json_pointer=pointer,
                    canonical_bytes=len(raw), canonical_sha256=sha256(raw).hexdigest(),
                    full_record_preserved=True)

    def evidence_payload(self, evidence_ref):
        """Resolve a root-pinned manifest/pointer without editing old evidence."""
        value = self.reader.load(evidence_ref["manifest"])
        pointer = evidence_ref["json_pointer"]
        if pointer:
            if not pointer.startswith("/"):
                raise ValueError("Malformed evidence pointer")
            for segment in pointer[1:].split("/"):
                key = segment.replace("~1", "/").replace("~0", "~")
                value = value[int(key)] if isinstance(value, list) else value[key]
        return value

    def current_receiver_payload(self, commitment_id, facet_id):
        pair = (commitment_id, facet_id)
        i = self.coverage_indices.get(pair)
        coverage = None if i is None else self.coverage["rows"][i]
        residuals = []
        for record_id in self.residual_binding_ids.get(pair, []):
            value = self.residuals["residual_targets"][record_id]
            pointer = "/residual_targets/" + record_id.replace("~", "~0").replace("/", "~1")
            residuals.append(dict(record_id=record_id, literal_decision=value,
                full_decision_ref=self.latest_ref("latest_residual_decisions", pointer, value)))
        clauses = [dict(lifecycle_index=j, literal_completed_clause=self.clauses[j],
            full_clause_ref=self.latest_ref("local_debt_lifecycle", f"/partial_completed_clauses/{j}", self.clauses[j]),
            replay_required=False) for j in self.clause_binding_indices.get(pair, [])]
        return dict(latest_coverage_row=coverage,
            latest_root_current_residual=None if coverage is None else coverage["current_residual"],
            latest_coverage_ref=None if i is None else self.latest_ref(
                "latest_complete_coverage", f"/rows/{i}", coverage),
            latest_primary_binding_pass=None if coverage is None else self.evidence_payload(
                coverage["primary_binding_pass"]),
            latest_primary_facet_pass=None if coverage is None else self.evidence_payload(
                coverage["primary_facet_pass"]),
            latest_root_review_qualifications=[] if coverage is None else coverage.get("review_qualifications", []),
            latest_root_supplemental_receiver_evidence=[] if coverage is None else coverage.get("supplemental_receiver_evidence", []),
            latest_precise_residual_decisions=residuals,
            completed_partial_clauses_as_inputs=clauses,
            newest_direct_successor_tests=[self.test_payload(j)
                for j in self.test_binding_indices.get(pair, [])],
            newest_parent_successor_tests=[self.test_payload(j)
                for j in self.test_parent_indices.get(commitment_id, [])
                if j not in self.test_binding_indices.get(pair, [])],
            parent_tests_are_context_not_automatic_binding_applications=True,
            every_historical_guard_remains_in_force=True,
            completed_clause_does_not_close_binding=True)

    def parent_payload(self, commitment_id, full_record=False):
        parent = self.parents[commitment_id]
        original = self.reader.resolve(parent["question_record"], self.documents)
        if full_record:
            return original
        return dict(commitment_id=commitment_id, lines=parent["lines"],
                    question=original["question"], completion_test=original["completion_test"],
                    next_action=original["next_action"],
                    latest_successor_fields={k: v for k, v in original.items()
                        if "theory380" in k or k in (
                            "current_parent_remaining_operand", "retained_guards",
                            "current_local_debt_separate_from_historical_advice")},
                    latest_parent_guard_residuals=[dict(record_id=rid, literal_decision=row)
                        for rid, row in self.residuals["residual_targets"].items()
                        if any(g["commitment_id"] == commitment_id for g in row.get("parent_question_guards", []))],
                    newest_root_successor_tests=[self.test_payload(j)
                        for j in self.test_parent_indices.get(commitment_id, [])],
                    consumed_historical_input_advisories=self.historical_input_payload(commitment_id),
                    full_question_ref=parent["question_record"],
                    all_literal_parent_fields_ref=self.inventory["literal_parent_fields"],
                    full_parent_closed=False)

    def binding_payload(self, commitment_id, facet_id, all_contexts=False):
        entry = self.entries[commitment_id, facet_id]
        refs = [self.contexts[i] for i in entry["context_indices"]]
        original, chain = self.reader.original_operative(entry, self.documents)
        parent = self.literal_parents[commitment_id]
        result = dict(commitment_id=commitment_id, facet_id=facet_id,
                      literal_historical_question=parent["question"],
                      literal_historical_completion_test=parent["completion_test"],
                      literal_historical_next_action=parent["next_action"],
                      consumed_historical_input_advisories=self.historical_input_payload(commitment_id),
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
        result["latest_theory380_receiver"] = self.current_receiver_payload(commitment_id, facet_id)
        result["next_substantive_pass_required"] = entry["operative_assignment_required"]
        result["newest_test_selection_rule"] = (
            "Use directly bound Theory380 successor tests where present; parent-level tests are contextual. "
            "Where no direct portfolio test exists, retain the literal historical completion test and "
            "investigate the latest root current residual under every historical guard. "
            "The 22-test portfolio sequences work and does not replace the 2,298 binding passes.")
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
                    new_completed_scoped_clause_inputs=self.completed_scoped_clause_payload(lane),
                    newest_root_successor_tests=self.successor_test_payload(lane),
                    latest_successor_fronts=self.successor_front_payload(),
                    successor_execution_claimed=False, mathematics_executed=False, root_adjudicated=False, automatic_promotions=0)

    def completed_scoped_clause_payload(self, lane=None):
        """All 25 newly completed scoped clauses, assigned once by record family.

        Binding payloads additionally expose every applicable clause, including
        cross-lane reuse. This primary ownership is only bookkeeping.
        """
        def owner(record_id):
            if record_id.startswith("t380-analytic-"):
                return "analytic"
            if record_id in {
                "t380-CM11-all-power-Tate-pair-generation",
                "t380-CM11-integral-Frobenius-fixed-vector-nonlifting",
                "t380-toric-reduction-response-retained-brane-Floer",
                "t380-cubic329-inverse-Fano-cylinder-and-scroll-divisor",
                "t380-CM19-four-new-rotation-family-type-exclusions",
                "t380-CM15-cyclic-ample-cover-four-cup-obstruction",
                "t380-original-ruled-supported-vertical-first-jets",
                "t380-relative-separating-Poincare-gluing-family"}:
                return "geometry"
            return "integral-history"
        rows = []
        for i, clause in enumerate(self.clauses):
            rid = clause.get("record_id", "")
            if not rid.startswith("t380-"):
                continue
            primary_lane = owner(rid)
            if lane is None or lane == primary_lane:
                rows.append(dict(record_id=rid, primary_lane=primary_lane,
                    lifecycle_index=i, literal_completed_clause=clause,
                    full_clause_ref=self.latest_ref("local_debt_lifecycle", f"/partial_completed_clauses/{i}", clause),
                    replay_required=False, whole_binding_closed=False))
        return rows

    def historical_input_payload(self, commitment_id):
        return [dict(literal_input=row, input_overlay=HISTORICAL_INPUTS,
                     root_adoption_required=True)
                for row in self.historical_inputs["records"]
                if commitment_id in row["commitment_ids"]]

    def test_payload(self, index):
        """Preserve the portfolio's historical reference namespace explicitly."""
        test = self.portfolio["tests"][index]
        return dict(test_id=test["id"], literal_test=test,
            full_test_ref=self.latest_ref("latest_successor_test_portfolio", f"/tests/{index}", test),
            historical_inner_reference_documents=self.portfolio_documents,
            current_receiver_documents=self.documents,
            reference_namespaces_must_not_be_interchanged=True,
            executed=False, automatic_promotions=0)

    def successor_test_payload(self, lane=None):
        if lane is None:
            selected = range(len(self.portfolio["tests"]))
        else:
            parents = set(self.assignment(lane)["primary_parent_ids"])
            selected = sorted({i for cid in parents
                for i in self.test_parent_indices.get(cid, [])})
        return [self.test_payload(i) for i in selected]

    def full_lane_payload(self, lane):
        """Literal full questions/contexts plus current root overlays."""
        value = self.compact_lane_payload(lane, all_contexts=True)
        value["questions"] = [self.parent_payload(cid, full_record=True)
                              for cid in self.assignment(lane)["primary_parent_ids"]]
        return value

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
        keys = [k for k in scope if "theory380" in k or k in (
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
    result = adapter.full_lane_payload(lane)
    adapter.verify()
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lane", nargs="?", choices=LANES)
    args = parser.parse_args()
    print(json.dumps(counts(args.lane), sort_keys=True))
