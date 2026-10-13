"""Synthetic final-gate controls. No actual campaign completion is asserted."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("final_gate", HERE / "finish_four_campaign_goal_v2.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def fixture():
    rows, previous = [], gate.BASELINE
    for c in gate.CAMPAIGNS:
        head = f"{c:040x}"
        rows.append(dict(campaign=c, baseline_commit=previous, documentary_commit=head,
                         executed=True, closed=True, pins_verified=True,
                         baseline_is_ancestor=True, synthesis_is_ancestor=True,
                         documentary_receipt_committed=True, complete_successor_verified=True,
                         paper_execution_fraction="1/4", automatic_promotions=0))
        previous = head
    return dict(authorized_campaigns=gate.CAMPAIGNS, requested_campaign_count=4,
                goal_status="active", goal_complete=False, active_campaign=398,
                active_campaign_status="actual-clean-closed", successor_campaign=399,
                successor_opened=False, successor_complete=True, pending_discussion_supplements=[],
                next_scope_refresh_required=False, campaigns=rows, clean_tree=True,
                all_artifacts_committed=True, current_398_verifier_passed=True,
                alias_bytes_match=True, no_399_execution_artifacts=True,
                head=previous, upstream_head=previous, remote_head=previous,
                remote="origin", remote_branch="refs/heads/audit-4-continuation",
                goal_ready_receipt_committed=True, goal_ready_pointer_verified=True,
                documentary_changes_only=True, preparation_head_is_ancestor=True,
                automatic_promotions=0)


class GateControls(unittest.TestCase):
    def test_exact_current_closure_path(self):
        expected = "campaign-code/theory398/publication-engineering/finish_campaign_v7.py"
        self.assertEqual(gate.current_verifier_path(expected), expected)

    def test_reject_other_or_escaped_current_closure_paths(self):
        for path in ("campaign-code/theory397/publication-engineering/finish_campaign_v7.py",
                     "campaign-code/theory398/closure-prep/finish_campaign_v7.py",
                     "campaign-code/theory398/publication-engineering/finish_campaign_v8.py",
                     "campaign-code/theory398/publication-engineering/../publication-engineering/finish_campaign_v7.py",
                     "/tmp/finish_campaign_v7.py", True, None):
            with self.subTest(path=path), self.assertRaises(ValueError):
                gate.current_verifier_path(path)

    def test_current_goal_outputs_do_not_overwrite_old_gate(self):
        self.assertEqual(gate.READY, "campaign-code/theory398/publication-engineering/goal-ready-v2.json")
        self.assertEqual(gate.POINTER_BEFORE, "campaign-code/theory398/publication-engineering/pre-goal-ready-pointer-v2.json")


    def reject(self, mutation, *, final=False):
        state = fixture()
        mutation(state)
        with self.assertRaises(ValueError):
            gate.assert_state(state, final=final)

    def test_positive_preparation_keeps_goal_active(self):
        result = gate.assert_state(fixture())
        self.assertFalse(result["eligible_for_tool_goal_completion"])
        self.assertFalse(result["goal_complete"])
        self.assertTrue(result["enclosing_goal_still_active"])

    def test_positive_final_only_allows_external_call(self):
        result = gate.assert_state(fixture(), final=True)
        self.assertTrue(result["eligible_for_tool_goal_completion"])
        self.assertFalse(result["goal_complete"])
        self.assertEqual(result["tool_goal_mutations"], 0)

    def test_missing_campaign(self):
        self.reject(lambda s: s["campaigns"].pop(2))

    def test_repeated_campaign(self):
        self.reject(lambda s: s["campaigns"].__setitem__(2, copy.deepcopy(s["campaigns"][1])))

    def test_reordered_campaigns(self):
        self.reject(lambda s: s["campaigns"].reverse())

    def test_wrong_remote(self):
        self.reject(lambda s: s.update(remote_head="f" * 40))

    def test_wrong_upstream(self):
        self.reject(lambda s: s.update(upstream_head="e" * 40))

    def test_local_pseudo_remote(self):
        self.reject(lambda s: s.update(remote="."))

    def test_non_branch_remote(self):
        self.reject(lambda s: s.update(remote_branch="refs/tags/finish"))

    def test_theory399_opened(self):
        self.reject(lambda s: s.update(successor_opened=True))

    def test_physical_theory399_opening(self):
        self.reject(lambda s: s.update(no_399_execution_artifacts=False))

    def test_successor_incomplete(self):
        self.reject(lambda s: s.update(successor_complete=False))

    def test_premature_goal(self):
        self.reject(lambda s: s.update(goal_complete=True))

    def test_non_active_goal(self):
        for status in ("complete", "paused", "blocked"):
            with self.subTest(status=status):
                self.reject(lambda s: s.update(goal_status=status))

    def test_only_three_campaigns_done(self):
        self.reject(lambda s: s.update(active_campaign=397))

    def test_unclosed_current(self):
        self.reject(lambda s: s.update(active_campaign_status="validated-awaiting-clean-closure"))

    def test_wrong_campaign_authorization(self):
        self.reject(lambda s: s.update(authorized_campaigns=[395, 395, 396, 397, 399]))

    def test_wrong_count(self):
        self.reject(lambda s: s.update(requested_campaign_count=5))

    def test_wrong_successor(self):
        self.reject(lambda s: s.update(successor_campaign=396))

    def test_missing_discussion_lead(self):
        self.reject(lambda s: s.update(pending_discussion_supplements=["accepted-lead"]))

    def test_requested_refresh(self):
        self.reject(lambda s: s.update(next_scope_refresh_required=True))

    def test_bad_ancestry_link(self):
        self.reject(lambda s: s["campaigns"][2].update(baseline_commit="0" * 40))

    def test_wrong_original_baseline(self):
        self.reject(lambda s: s["campaigns"][0].update(baseline_commit="1" * 40))

    def test_campaign_required_predicates(self):
        for key in ("executed", "closed", "pins_verified", "baseline_is_ancestor",
                    "synthesis_is_ancestor", "documentary_receipt_committed", "complete_successor_verified"):
            with self.subTest(key=key):
                self.reject(lambda s: s["campaigns"][3].update({key: False}))

    def test_insufficient_paper_execution(self):
        self.reject(lambda s: s["campaigns"][1].update(paper_execution_fraction="24/100"))

    def test_final_actual_predicates(self):
        for key in ("clean_tree", "all_artifacts_committed", "current_398_verifier_passed",
                    "alias_bytes_match"):
            with self.subTest(key=key):
                self.reject(lambda s: s.update({key: False}))

    def test_post_documentary_requirements(self):
        for key in ("goal_ready_receipt_committed", "goal_ready_pointer_verified",
                    "documentary_changes_only", "preparation_head_is_ancestor"):
            with self.subTest(key=key):
                self.reject(lambda s: s.update({key: False}), final=True)

    def test_promotion(self):
        self.reject(lambda s: s.update(automatic_promotions=1))
        self.reject(lambda s: s["campaigns"][0].update(automatic_promotions=True))

    def test_malformed_hash(self):
        self.reject(lambda s: s.update(head="not-a-commit"))

    def test_malformed_historical_commit(self):
        self.reject(lambda s: s["campaigns"][0].update(documentary_commit="not-a-commit"))

    def test_paper_boolean_is_not_fraction_evidence(self):
        self.reject(lambda s: s["campaigns"][0].update(paper_execution_fraction=True))

    def test_wrong_goal_thread(self):
        value = {"goal": {"threadId": "other", "objective": "o", "status": "active"}}
        with self.assertRaises(ValueError):
            gate.active_goal(value, "o")

    def test_completed_goal_receipt(self):
        value = {"goal": {"threadId": gate.THREAD, "objective": "o", "status": "complete"}}
        with self.assertRaises(ValueError):
            gate.active_goal(value, "o")

    def test_prepare_apply_needs_root_adjudication(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                gate.prepare(gate.Repository(tmp), apply=True)
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_prepare_preview_never_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = gate.Repository(tmp)
            before = {"active_campaign": 398, "goal_complete": False, "historic": {"untouched": True}}
            pointer = Path(tmp) / gate.POINTER
            pointer.write_bytes(gate.encode(before))
            with patch.object(gate, "collect", return_value=(fixture(), {"synthetic": True})):
                out = gate.prepare(repo)
            self.assertEqual(out["repository_writes"], 0)
            self.assertEqual(pointer.read_bytes(), gate.encode(before))
            self.assertFalse((Path(tmp) / gate.READY).exists())
            self.assertFalse((Path(tmp) / gate.POINTER_BEFORE).exists())

    def test_apply_only_three_documentary_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = gate.Repository(tmp)
            before = {"active_campaign": 398, "goal_complete": False, "historical": ["unaltered"]}
            pointer = Path(tmp) / gate.POINTER
            pointer.write_bytes(gate.encode(before))
            with patch.object(gate, "collect", return_value=(fixture(), {"synthetic": True})), \
                 patch.object(repo, "clean", return_value=True), \
                 patch.object(repo, "git", return_value=fixture()["head"]):
                out = gate.prepare(repo, apply=True, root_adjudicated=True)
            self.assertEqual(out["repository_writes"], 3)
            self.assertEqual(repo.read(gate.POINTER_BEFORE), before)
            receipt = repo.read(gate.READY)
            self.assertFalse(receipt["goal_complete"])
            self.assertFalse(receipt["eligible_for_tool_goal_completion"])
            after = repo.read(gate.POINTER)
            self.assertEqual(after["historical"], before["historical"])
            self.assertEqual(after["active_campaign"], 398)
            self.assertFalse(after["goal_complete"])
            self.assertTrue(after["enclosing_goal_still_active"])
            self.assertEqual({str(p.relative_to(tmp)) for p in Path(tmp).rglob("*") if p.is_file()},
                             {gate.POINTER, gate.READY, gate.POINTER_BEFORE})

    def test_immutable_output_cannot_be_replaced(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = gate.Repository(tmp)
            gate.atomic_write(repo, "receipt.json", b"first")
            with self.assertRaises(ValueError):
                gate.atomic_write(repo, "receipt.json", b"second")
            self.assertEqual((Path(tmp) / "receipt.json").read_bytes(), b"first")

    def test_path_escape_and_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = gate.Repository(tmp)
            for path in ("../outside", "/tmp/outside"):
                with self.assertRaises(ValueError):
                    repo.path(path)
            (Path(tmp) / "link").symlink_to("/tmp")
            with self.assertRaises(ValueError):
                repo.path("link/file")


if __name__ == "__main__":
    unittest.main(verbosity=2)
