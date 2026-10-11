"""Parameterized current receiver access; no automatic mathematical decisions."""
from pathlib import Path
from hashlib import sha256
import argparse
import json
from continuation_v1 import ROOT, dependency_modules, require

_READER = dependency_modules()["read_successor_inventory_draft_v1"]
InventoryReader, canonical, LANES = (_READER.InventoryReader, _READER.canonical, _READER.LANES)


def pointer(value, path):
    if path:
        require(path.startswith("/"), "Invalid evidence pointer")
        for segment in path[1:].split("/"):
            key = segment.replace("~1", "/").replace("~0", "~")
            value = value[int(key)] if isinstance(value, list) else value[key]
    return value


class Adapter:
    def __init__(self, descriptor, repo_root=ROOT):
        self.reader = InventoryReader(repo_root)
        if isinstance(descriptor, (str, Path)):
            descriptor = json.loads(Path(descriptor).read_bytes())
        self.campaign = descriptor["campaign"]
        self.previous = descriptor["previous_campaign"]
        require(382 <= self.campaign <= 385 and self.previous == self.campaign-1,
                "Wrong consecutive campaign")
        self.bundle = self.reader.load(descriptor["bundle"])
        require(self.bundle["proposed_campaign"] == self.campaign, "Wrong inventory campaign")
        self.inventory = self.reader.load(self.bundle["inventory"])
        self.documents = self.inventory["documents"]
        self.scope = self.reader.load(self.documents["opening_scope"])
        self.parents = {r["commitment_id"]: r for r in self.inventory["parent_records"]}
        self.literal_parents = {r["commitment_id"]: r for r in self.scope["questions"]}
        self.contexts = self.reader.load(self.inventory["context_occurrences"])["contexts"]
        self.actions = self.reader.load(self.inventory["literal_source_actions"])["source_actions"]
        self.entries = {(r["commitment_id"], r["facet_id"]): r for r in self.inventory["incidences"]}
        self.coverage = self.reader.load(self.documents["latest_complete_coverage"])
        self.coverage_indices = {(r["commitment_id"], r["facet_id"]): i
                                 for i, r in enumerate(self.coverage["rows"])}
        self.residuals = self.reader.load(self.documents["latest_residual_decisions"])
        self.lifecycle = self.reader.load(self.documents["local_debt_lifecycle"])
        self.clauses = self.lifecycle["partial_completed_clauses"]
        self.portfolio = self.reader.load(self.documents["latest_successor_test_portfolio"])
        prior_bundle = self.reader.load(self.portfolio["complete_assignment_bundle"])
        self.portfolio_documents = self.reader.load(prior_bundle["inventory"])["documents"]
        selected = self.reader.load(self.documents["latest_scoped_records"])
        self.latest_record_ids = {r["id"] for r in (selected["records"] if isinstance(selected, dict) else selected)}
        self.test_binding_indices, self.test_parent_indices = {}, {}
        for i, test in enumerate(self.portfolio["tests"]):
            for binding in test["existing_bindings"]:
                self.test_binding_indices.setdefault(self.pair(binding), []).append(i)
            for ref in test["declared_parent_question_refs"]:
                cid = self.reader.resolve(ref, self.portfolio_documents)["commitment_id"]
                self.test_parent_indices.setdefault(cid, []).append(i)
        self.residual_binding_ids, self.clause_binding_indices = {}, {}
        for rid, residual in self.residuals["residual_targets"].items():
            for binding in residual.get("existing_bindings", []) + residual.get("cross_line_guard_bindings", []):
                self.residual_binding_ids.setdefault(self.pair(binding), []).append(rid)
        for i, clause in enumerate(self.clauses):
            for binding in clause.get("existing_bindings", []):
                self.clause_binding_indices.setdefault(self.pair(binding), []).append(i)
        operative = {pair for pair, row in self.entries.items() if row["operative_assignment_required"]}
        require(len(self.coverage_indices) == len(self.coverage["rows"]) and
                operative <= self.coverage_indices.keys(), "Missing current coverage")
        require(self.coverage.get("root_adjudicated") is True, "Coverage is still advisory")
        for pair in operative:
            row = self.coverage["rows"][self.coverage_indices[pair]]
            require(row.get("primary_binding_pass") and row.get("primary_facet_pass") and
                    row.get("review_qualifications") and row.get("current_residual") is not None,
                    "Current pass/review/residual absent: " + str(pair))
        require(len(self.completed_scoped_clause_payload()) == self.lifecycle["new_completed_scoped_clauses"],
                "Published records and newly completed clauses differ")
        owned_bindings, owned_actions = [], []
        for lane in LANES:
            a = self.assignment(lane)
            owned_bindings += a["owned_incidence_indices"]
            owned_actions += a["owned_source_action_indices"]
        require(len(owned_bindings) == len(set(owned_bindings)) == len(operative),
                "Lane ownership does not partition operative bindings")
        require(sorted(owned_actions) == list(range(len(self.actions))),
                "Lane ownership does not partition all literal source actions")

    @staticmethod
    def pair(row):
        return row["commitment_id"], row["facet_id"]

    def latest_ref(self, document, path, value):
        raw = canonical(value)
        return dict(document=document, json_pointer=path, canonical_bytes=len(raw),
                    canonical_sha256=sha256(raw).hexdigest(), full_record_preserved=True)

    def evidence_payload(self, reference):
        return pointer(self.reader.load(reference["manifest"]), reference["json_pointer"])

    def assignment(self, lane):
        require(lane in LANES, "Unknown lane")
        return self.reader.load(self.bundle["assignments"][lane])

    def current_receiver_payload(self, commitment_id, facet_id):
        pair = commitment_id, facet_id
        index = self.coverage_indices.get(pair)
        row = None if index is None else self.coverage["rows"][index]
        residuals = []
        for rid in self.residual_binding_ids.get(pair, []):
            value = self.residuals["residual_targets"][rid]
            residuals.append(dict(record_id=rid, literal_decision=value,
                full_decision_ref=self.latest_ref("latest_residual_decisions",
                    "/residual_targets/" + rid.replace("~", "~0").replace("/", "~1"), value)))
        return dict(previous_campaign=self.previous, latest_coverage_row=row,
            latest_root_current_residual=None if row is None else row["current_residual"],
            latest_coverage_ref=None if row is None else self.latest_ref("latest_complete_coverage", f"/rows/{index}", row),
            latest_primary_binding_pass=None if row is None else self.evidence_payload(row["primary_binding_pass"]),
            latest_primary_facet_pass=None if row is None else self.evidence_payload(row["primary_facet_pass"]),
            latest_root_review_qualifications=[] if row is None else row["review_qualifications"],
            latest_authoritative_application_qualification=[] if row is None else row.get("authoritative_application_qualification", []),
            latest_root_supplemental_receiver_evidence=[] if row is None else row.get("supplemental_receiver_evidence", []),
            latest_precise_residual_decisions=residuals,
            completed_partial_clauses_as_inputs=[self.clause_payload(i) for i in self.clause_binding_indices.get(pair, [])],
            newest_direct_successor_tests=[self.test_payload(i) for i in self.test_binding_indices.get(pair, [])],
            newest_parent_successor_tests=[self.test_payload(i) for i in self.test_parent_indices.get(commitment_id, [])
                if i not in self.test_binding_indices.get(pair, [])],
            parent_tests_are_context_not_automatic_binding_applications=True,
            every_historical_guard_remains_in_force=True, completed_clause_does_not_close_binding=True)

    def parent_payload(self, commitment_id, full_record=False):
        parent = self.parents[commitment_id]
        original = self.reader.resolve(parent["question_record"], self.documents)
        if full_record:
            return original
        return dict(commitment_id=commitment_id, lines=parent["lines"],
            **{key:original[key] for key in ("question", "completion_test", "next_action")},
            latest_successor_fields={k:v for k,v in original.items() if f"theory{self.previous}" in k
                or k in ("current_parent_remaining_operand", "retained_guards", "current_local_debt_separate_from_historical_advice")},
            latest_parent_guard_residuals=[dict(record_id=rid,literal_decision=row)
                for rid,row in self.residuals["residual_targets"].items()
                if any(g["commitment_id"] == commitment_id for g in row.get("parent_question_guards", []))],
            newest_root_successor_tests=[self.test_payload(i) for i in self.test_parent_indices.get(commitment_id, [])],
            full_question_ref=parent["question_record"],
            all_literal_parent_fields_ref=self.inventory["literal_parent_fields"], full_parent_closed=False)

    def binding_payload(self, commitment_id, facet_id, all_contexts=False):
        entry = self.entries[commitment_id, facet_id]
        refs = [self.contexts[i] for i in entry["context_indices"]]
        original, chain = self.reader.original_operative(entry, self.documents)
        parent = self.literal_parents[commitment_id]
        result = dict(commitment_id=commitment_id, facet_id=facet_id,
            literal_historical_question=parent["question"],
            literal_historical_completion_test=parent["completion_test"],
            literal_historical_next_action=parent["next_action"],
            original_operative_row=original,
            original_registered_context=self.reader.resolve(refs[0], self.documents),
            current_context=self.reader.resolve(refs[-1], self.documents), all_context_refs=refs,
            original_operative_reconstruction_chain=chain,
            literal_parent_question_record_ref=self.parents[commitment_id]["question_record"],
            operative_assignment_required=entry["operative_assignment_required"],
            completed_local_input_only=entry["completed_local_input_only"],
            next_substantive_pass_required=entry["operative_assignment_required"],
            historic_local_proofs_are_inputs_not_replay_tasks=True,
            guard_rule="Every historical context controls; current clauses refine residuals without deleting history.",
            latest_receiver=self.current_receiver_payload(commitment_id, facet_id),
            newest_test_selection_rule="Direct tests sequence current residuals; parent-level tests remain context. Every operative binding still needs a substantive pass.")
        if all_contexts:
            result["complete_context_occurrences"] = [self.reader.resolve(ref, self.documents) for ref in refs]
        return result

    def clause_payload(self, i):
        row = self.clauses[i]
        return dict(record_id=row.get("record_id"), lifecycle_index=i, literal_completed_clause=row,
            full_clause_ref=self.latest_ref("local_debt_lifecycle", f"/partial_completed_clauses/{i}", row),
            replay_required=False, whole_binding_closed=False)

    def completed_scoped_clause_payload(self, lane=None):
        owned = None if lane is None else set(self.assignment(lane)["primary_parent_ids"])
        return [self.clause_payload(i) for i,row in enumerate(self.clauses)
            if row.get("record_id") in self.latest_record_ids and (owned is None or
                any(b["commitment_id"] in owned for b in row.get("existing_bindings", [])))]

    def completed_local_input_payload(self, lane=None, all_contexts=False):
        done = {self.pair(row):row for row in self.lifecycle["completed_bindings"]}
        indices = self.assignment(lane)["completed_local_input_indices"] if lane else [
            i for i,row in enumerate(self.inventory["incidences"]) if row["completed_local_input_only"]]
        return [dict(inventory_incidence_index=i, completed_lifecycle_record=done[self.pair(row)],
            binding=self.binding_payload(*self.pair(row), all_contexts=all_contexts), replay_required=False)
            for i in indices for row in [self.inventory["incidences"][i]]]

    def test_payload(self, i):
        test = self.portfolio["tests"][i]
        return dict(test_id=test["id"],literal_test=test,
            full_test_ref=self.latest_ref("latest_successor_test_portfolio",f"/tests/{i}",test),
            historical_inner_reference_documents=self.portfolio_documents,
            current_receiver_documents=self.documents,reference_namespaces_must_not_be_interchanged=True,
            executed=False,automatic_promotions=0)

    def successor_test_payload(self,lane=None):
        indices = range(len(self.portfolio["tests"])) if lane is None else sorted({i
            for cid in self.assignment(lane)["primary_parent_ids"] for i in self.test_parent_indices.get(cid,[])})
        return [self.test_payload(i) for i in indices]

    def successor_front_payload(self):
        return dict(source_scope=self.documents["opening_scope"], literal_fields={k:v for k,v in self.scope.items()
            if f"theory{self.previous}" in k or k in ("primary_frontier", "priority_order",
            "current_accepted_discovery_backlog","operative_binding_view","local_debt_lifecycle",
            "discussion_supplement_integration","paper_to_execution_allocation")},
            latest_fields_do_not_erase_historical_guards=True, root_adjudicated=False)

    def compact_lane_payload(self,lane,all_contexts=False):
        a=self.assignment(lane)
        return dict(lane=lane,questions=[self.parent_payload(cid) for cid in a["primary_parent_ids"]],
            incidences=[self.binding_payload(*self.pair(self.inventory["incidences"][i]),all_contexts)
                        for i in a["owned_incidence_indices"]],
            source_actions=[dict(inventory_ordinal=i,**self.actions[i]) for i in a["owned_source_action_indices"]],
            latest_source_action_review_refs=self.coverage["source_action_reviews"],
            secondary_parent_ids=a["secondary_parent_ids"],
            completed_local_inputs=self.completed_local_input_payload(lane,all_contexts),
            new_completed_scoped_clause_inputs=self.completed_scoped_clause_payload(lane),
            shared_clauses_may_appear_in_multiple_lanes=True,
            newest_root_successor_tests=self.successor_test_payload(lane),
            latest_successor_fronts=self.successor_front_payload(),
            mathematics_executed=False,root_adjudicated=False,automatic_promotions=0)

    def counts(self,lane=None):
        result=dict(self.inventory["counts"])
        if lane:
            a=self.assignment(lane)
            result=dict(lane=lane,parents=len(a["primary_parent_ids"]),
                operative_bindings=len(a["owned_incidence_indices"]),operative_facets=len(a["owned_facet_ids"]),
                literal_source_actions=len(a["owned_source_action_indices"]),
                completed_local_inputs=len(a["completed_local_input_indices"]))
        return dict(result,new_completed_scoped_clauses=len(self.completed_scoped_clause_payload(lane)),
                    new_root_successor_tests=len(self.successor_test_payload(lane)),automatic_promotions=0)

    def verify(self):
        return self.reader.verify_loaded_documents()


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--descriptor",required=True)
    parser.add_argument("--repo-root",type=Path,default=ROOT)
    parser.add_argument("--lane",choices=LANES)
    parser.add_argument("--counts-only",action="store_true")
    parser.add_argument("--binding",nargs=2,metavar=("COMMITMENT","FACET"))
    args=parser.parse_args()
    adapter=Adapter(args.descriptor,args.repo_root)
    result=(adapter.counts(args.lane) if args.counts_only else
            adapter.binding_payload(*args.binding) if args.binding else
            adapter.compact_lane_payload(args.lane) if args.lane else adapter.counts())
    adapter.verify()
    print(json.dumps(result,sort_keys=True,ensure_ascii=False))
