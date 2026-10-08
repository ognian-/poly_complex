"""Regression controls for disappearing or prematurely consumed commitments."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

PATH = Path(__file__).resolve().parents[1] / "apoly/research_commitments.py"
spec = importlib.util.spec_from_file_location("research_commitments", PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def registered(cid, question="Construct an independent class outside V"):
    return {"schema": "ResearchCommitmentEvent-v1", "sequence": 1,
            "event": "register", "commitment_id": cid, "status": "pending",
            "question": question, "next_action": "Construct an actual producer",
            "completion_test": "Prove independence on the exact receiver",
            "lines": ["hodge"], "watch_lines": ["compiler", "poly"],
            "watch_inputs": ["native cycle producer"], "origin": [{"path": "frozen"}],
            "dependencies": [], "automatic_promotions": 0}


def attempted(cid, sequence, outcome="partial"):
    return {"schema": "ResearchCommitmentEvent-v1", "sequence": sequence,
            "event": "attempt", "commitment_id": cid, "scope_id": "campaign",
            "question_addressed": "Construct an independent class outside V",
            "outcome": outcome, "result": "Dependent residual scroll constructed",
            "evidence": [{"path": "actual-work"}], "next_action": "Seek another producer",
            "revisit_triggers": ["new algebraic cycle"],
            "atlas_disposition": {"status": "published"},
            "changes": {"lines": [], "inputs": [], "commitment_ids": []},
            "automatic_promotions": 0}


def scoped(events):
    ids = [e["commitment_id"] for e in events]
    return {"schema": "ResearchCommitmentScope-v1", "scope_id": "campaign",
            "primary_deliverable": "searchable typed atlas", "opening_event_count": len(events),
            "carried_commitment_ids": ids, "must_attempt_commitment_ids": ids,
            "execution_batches": [{"name": "geometry", "commitment_ids": ids}],
            "automatic_promotions": 0,
            "closure_evidence": {k: [{"path": "actual-execution"}] for k in
                                 ("prospective_search", "source_mechanisms",
                                  "atlas_publication", "successor_scope")}}


class CommitmentRegressions(unittest.TestCase):
    def test_successor_cannot_drop_or_duplicate_inherited_question(self):
        events = [registered("parent")]
        for carried in ([], ["parent", "parent"], ["narrow-child"]):
            with self.subTest(carried=carried), self.assertRaises(ValueError):
                scope = scoped(events)
                scope["carried_commitment_ids"] = carried
                module.validate_scope(events, scope)

    def test_child_success_does_not_close_span_growth(self):
        events = [registered("parent"), attempted("parent", 2)]
        self.assertEqual(module.project(events)["parent"]["status"], "partial")
        bad = copy.deepcopy(events)
        bad[-1]["outcome"] = "closed"
        bad[-1]["question_addressed"] = "Construct one effective scroll in V"
        with self.assertRaisesRegex(ValueError, "smaller question"):
            module.project(bad)

    def test_closure_requires_original_acceptance_and_root(self):
        attempt = attempted("parent", 2, "closed")
        for extra in ({}, {"adjudicated_by": "root", "completion_test_addressed": "Check rank two"}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                module.project([registered("parent"), {**attempt, **extra}])

    def test_partial_result_survives_into_successor(self):
        events = [registered("parent"), attempted("parent", 2)]
        next_scope = scoped(events[:1])
        next_scope["opening_event_count"] = 2
        module.validate_scope(events, next_scope)
        next_scope["must_attempt_commitment_ids"] = []
        with self.assertRaisesRegex(ValueError, "substantive"):
            module.validate_scope(events, next_scope)

    def test_named_blocker_must_exist(self):
        attempt = attempted("parent", 2, "blocked")
        with self.assertRaisesRegex(ValueError, "without producer"):
            module.project([registered("parent"), attempt])
        attempt["blocking_commitment_ids"] = ["forgotten-producer"]
        with self.assertRaisesRegex(ValueError, "unregistered blocker"):
            module.project([registered("parent"), attempt])

    def test_new_discovery_cannot_disappear_at_closure(self):
        initial = [registered("parent")]
        new = registered("surprise")
        new["sequence"] = 3
        events = initial + [attempted("parent", 2), new]
        with self.assertRaisesRegex(ValueError, "unattempted commitments: surprise"):
            module.closure_check(events, scoped(initial))

    def test_preexisting_attempt_is_not_current_campaign_execution(self):
        events = [registered("parent"), attempted("parent", 2)]
        scope = scoped(events[:1])
        scope["opening_event_count"] = 2
        with self.assertRaisesRegex(ValueError, "unattempted commitments"):
            module.closure_check(events, scope)

    def test_planned_coverage_is_not_execution(self):
        events = [registered("parent")]
        module.validate_scope(events, scoped(events))
        with self.assertRaisesRegex(ValueError, "unattempted commitments"):
            module.closure_check(events, scoped(events))

    def test_residual_handoff_requires_registered_question(self):
        attempt = attempted("parent", 2, "closed")
        attempt.update(adjudicated_by="root",
                       completion_test_addressed="Prove independence on the exact receiver",
                       residual_commitment_ids=["lost-residual"])
        with self.assertRaisesRegex(ValueError, "unregistered residual"):
            module.project([registered("parent"), attempt])

    def test_execution_needs_discovery_and_source_evidence(self):
        initial = [registered("parent")]
        events = initial + [attempted("parent", 2)]
        scope = scoped(initial)
        scope["closure_evidence"]["prospective_search"] = []
        with self.assertRaisesRegex(ValueError, "prospective_search"):
            module.closure_check(events, scope)

    def test_reopened_question_requires_new_attempt(self):
        initial = [registered("parent")]
        attempt = attempted("parent", 2, "closed")
        attempt.update(adjudicated_by="root",
                       completion_test_addressed="Prove independence on the exact receiver",
                       residual_commitment_ids=[])
        reopen = {"schema": "ResearchCommitmentEvent-v1", "sequence": 3,
                  "event": "reopen", "commitment_id": "parent", "reason": "New receiver",
                  "next_action": "Test changed target", "automatic_promotions": 0}
        with self.assertRaisesRegex(ValueError, "unattempted commitments: parent"):
            module.closure_check(initial + [attempt, reopen], scoped(initial))

    def test_input_change_requires_post_change_attempt(self):
        initial = [registered("parent")]
        change = {"schema": "ResearchCommitmentEvent-v1", "sequence": 3,
                  "event": "change", "scope_id": "campaign", "reason": "New cycle producer",
                  "evidence": [{"path": "new-proof"}], "automatic_promotions": 0,
                  "changes": {"lines": [], "inputs": ["native cycle producer"],
                              "commitment_ids": []}}
        events = initial + [attempted("parent", 2), change]
        with self.assertRaisesRegex(ValueError, "unattempted commitments: parent"):
            module.closure_check(events, scoped(initial))
        module.closure_check(events + [attempted("parent", 4)], scoped(initial))

    def test_cross_lineage_watch_is_wildcard(self):
        initial = [registered("parent")]
        initial[0]["watch_lines"] = ["all-lines"]
        change = {"schema": "ResearchCommitmentEvent-v1", "sequence": 3,
                  "event": "change", "scope_id": "campaign", "reason": "New Gamma input",
                  "evidence": [{"path": "new-proof"}], "automatic_promotions": 0,
                  "changes": {"lines": ["gamma"], "inputs": [], "commitment_ids": []}}
        with self.assertRaisesRegex(ValueError, "unattempted commitments"):
            module.closure_check(initial + [attempted("parent", 2), change], scoped(initial))

    def test_producer_dependency_change_reactivates_receiver(self):
        parent, producer = registered("parent"), registered("producer")
        producer["sequence"] = 2
        parent["dependencies"] = ["producer"]
        events = [parent, producer, attempted("parent", 3), attempted("producer", 4)]
        events[-1]["changes"]["commitment_ids"] = ["producer"]
        with self.assertRaisesRegex(ValueError, "unattempted commitments: parent"):
            module.closure_check(events, scoped([parent, producer]))

    def test_scope_cannot_enable_promotions(self):
        initial = [registered("parent")]
        scope = scoped(initial)
        scope["automatic_promotions"] = 1
        with self.assertRaisesRegex(ValueError, "scope automatic"):
            module.validate_scope(initial, scope)

    def test_changed_live_policy_preserves_commit_pinned_origin(self):
        import hashlib
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            file = root / "policy.md"
            file.write_text("frozen policy\n")
            subprocess.run(["git", "add", "policy.md"], cwd=root, check=True)
            subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                            "commit", "-qm", "baseline"], cwd=root, check=True)
            ref = {"path": "policy.md", "sha256": hashlib.sha256(file.read_bytes()).hexdigest(),
                   "commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()}
            file.write_text("new authorized policy\n")
            module.check_ref(root, ref)
            del ref["commit"]
            with self.assertRaisesRegex(ValueError, "changed evidence"):
                module.check_ref(root, ref)

    def test_successor_must_pin_its_actual_prefix(self):
        import hashlib
        initial = [registered("parent")]
        attempt = attempted("parent", 2)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            frozen = root / "frozen"
            frozen.write_text("registered provenance\n")
            initial[0]["origin"][0]["sha256"] = hashlib.sha256(frozen.read_bytes()).hexdigest()
            proof = root / "actual-work"
            proof.write_text("new construction\n")
            attempt["evidence"][0]["sha256"] = hashlib.sha256(proof.read_bytes()).hexdigest()
            events = initial + [attempt]
            events_path = root / module.EVENTS
            events_path.parent.mkdir()
            events_path.write_text("".join(json.dumps(e) + "\n" for e in events))
            successor = scoped(initial)
            successor["opening_event_count"] = 2
            successor["opening_prefix"] = {"bytes": events_path.stat().st_size, "sha256": "wrong"}
            successor_path = root / "successor.json"
            successor_path.write_text(json.dumps(successor))
            ref = {"path": successor_path.name, "sha256": hashlib.sha256(successor_path.read_bytes()).hexdigest()}
            scope = scoped(initial)
            scope["closure_evidence"] = {key: attempt["evidence"] for key in
                                          ("prospective_search", "source_mechanisms", "atlas_publication")}
            scope["closure_evidence"]["successor_scope"] = [ref]
            with self.assertRaisesRegex(ValueError, "opening evidence rewritten"):
                module.closure_check(events, scope, root)


if __name__ == "__main__":
    unittest.main()
