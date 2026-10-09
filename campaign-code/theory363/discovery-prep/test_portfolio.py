"""Synthetic integrity checks. No corpus/backend imports or campaign queries."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from common import SCHEMA, digest, inventory, lexical_bounds, pin, read, short_query, write
from prepare_portfolio import (CANDIDATE_RESIDUALS, CP_RESIDUALS, P_RESIDUALS,
                               build)
from run_portfolio import read_prior


class IntegrityTests(unittest.TestCase):
    def test_lossless_variants_and_latest_current_operand(self):
        old = dict(facet_id="f", current_remaining_operand="old completed test", guards=["g"])
        new = dict(facet_id="f", current_remaining_operand="missing marked affine map", guards=["g", "h"])
        packet = dict(facet_id="candidate", parents=["a"], guards=["coefficient"], literal_tests=["whole text"])
        scope = dict(questions=[dict(commitment_id="a", current_facet_receiver_interpretations=[old, new], accepted_cross_facets=[packet], pending_candidate_extensions=[packet]),
                               dict(commitment_id="b", current_facet_receiver_interpretations=[new], pending_candidate_extensions=[{**packet, "receiver_role": "guard only"}])])
        questions, facets, current, candidates = inventory(scope)
        self.assertEqual(current["f"]["current_remaining_operand"], ["missing marked affine map"])
        self.assertEqual(len(facets["f"]["record_variants"]), 2)
        self.assertEqual(len(candidates["candidate"]["full_packet_variants"]), 2)
        self.assertEqual(questions, {q["commitment_id"]: q for q in scope["questions"]})

    def test_lexical_limit_and_no_implicit_intent(self):
        used = set()
        query, _ = short_query("output tracks input sort interface receiver recorder transition checkpoint history " + " ".join("term" + str(n) for n in range(80)), "test", used)
        self.assertLessEqual(lexical_bounds(query)["unique_casefolded_shlex_terms"], 32)
        self.assertNotIn("output", query)
        self.assertNotIn("interface", query)
        with self.assertRaises(ValueError):
            lexical_bounds("recorder output tracks")

    def test_append_only_gzip_and_pin(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ref = write(root, root, "record.json.gz", dict(entire=["literal", "guards"]), compressed=True)
            self.assertEqual(read(root, ref["path"]), dict(entire=["literal", "guards"]))
            self.assertIn("uncompressed_sha256", ref)
            with self.assertRaises(FileExistsError):
                write(root, root, "record.json.gz", {})

    def test_continuation_verifies_actual_pass_and_skips_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            portfolio = write(root, root, "portfolio.json", dict(fake_fixture=True))
            row = dict(request_id="parent.a", query="missing marked affine map", automatic_promotions=0)
            raw = write(root, root, "raw.json.gz", dict(status="PASS", frozen_proposal=row, actual_query=dict(question=row["query"], automatic_promotions=0, literature_candidates=dict(native_checker_calls=0), current_manual_receiver_bindings=dict(native_checker_calls=0)), automatic_promotions=0), compressed=True)
            qr = write(root, root, "query-receipt.json", dict(status="PASS", request_id=row["request_id"], raw=raw, frozen_proposal_sha256=digest(row)))
            item = dict(request_id=row["request_id"], frozen_proposal_sha256=digest(row), raw=raw, query_receipt=qr)
            first = write(root, root, "failure.json", dict(schema=SCHEMA + ":ExecutionFailure", portfolio=portfolio, requests=[item], query_failures=[], continued_from=[]))
            second = write(root, root, "receipt.json", dict(schema=SCHEMA + ":ExecutionReceipt", portfolio=portfolio, requests=[item], query_failures=[], continued_from=[first]))
            complete, failures, _ = read_prior(root, [second["path"]], portfolio, {row["request_id"]: row})
            self.assertEqual(list(complete), [row["request_id"]])
            self.assertEqual(failures, [])
            altered = deepcopy(row)
            altered["query"] = "changed query"
            with self.assertRaises(ValueError):
                read_prior(root, [second["path"]], portfolio, {row["request_id"]: altered})
            (root / raw["path"]).write_bytes(b"altered raw")
            with self.assertRaises(ValueError):
                read_prior(root, [second["path"]], portfolio, {row["request_id"]: row})

    def test_synthetic_builder_preserves_guards_and_integrated_feedback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            candidates = []
            pblock = "\n".join("* P" + str(n) + ". Full literal original test " + str(n) for n in range(1, 10)) + "\n\nRelevant parent questions fixture"
            for fid in CANDIDATE_RESIDUALS:
                packet = dict(facet_id=fid, parents=["a"], guard_only_parents=["b"] if fid == "t361-cm-rational-projector-successor" else [], guards=["full coefficient domain orientation"], source_ids=["fixture-source"])
                if fid == "t361-cm-rational-projector-successor":
                    packet.update(advisory_literal_tests=[dict(id="CP" + str(n) + "-fixture", literal="Complete test " + str(n)) for n in range(1, 10)], next_actions=["Entire literal action " + str(n) for n in range(1, 6)])
                else:
                    packet["all_literal_tests_full_text"] = pblock
                candidates.append(packet)
            scope = dict(questions=[dict(commitment_id="a", question="complete original question", next_action="missing marked affine native chain map", original_registered_next_action="complete original action", retained_guards=["domain", "coefficient"], source_ids=["fixture-source"], current_facet_receiver_interpretations=[dict(facet_id="facet", current_remaining_operand="missing metric state domain comparison")], pending_candidate_extensions=candidates),
                                     dict(commitment_id="b", question="complete guarded parent", next_action="standing Hodge algebraic correspondence", retained_guards=["orientation", "grading"], source_ids=["fixture-other"], pending_candidate_extensions=[{**candidates[0], "receiver_role": "guard only"}])],
                         must_attempt_commitment_ids=["a", "b"], automatic_promotions=0, new_discoveries=dict(additional_candidate_extensions=candidates),
                         local_tests_integrated_from_theory362={key: "fixture local input checked; map pending" for key in [*CP_RESIDUALS, *P_RESIDUALS]})
            scope_ref = write(root, root, "scope.json", scope)
            config = dict(automatic_promotions=0, backend="FIXTURE_NEVER_IMPORTED", entrypoint="fixture", data={})
            write(root, root, "search-current.json", config)
            (root / "search-manual.md").write_text("Fixture manual; no source access")
            blind = write(root, root, "blind.json", dict(fake_fixture=True))
            baseline = write(root, root, "baseline.json", dict(fake_fixture=True))
            gate = dict(schema="LosslessProspectiveOpeningGate-v1", campaign="theory999", root_ready=True, blind_ready=True, clean_committed_opening=True, fresh_bounded_blind_completed=True, baseline_commit="1" * 40, automatic_promotions=0, scope=scope_ref["path"], blind_packet=blind["path"], baseline_record=baseline["path"], pins=[scope_ref, blind, baseline])
            write(root, root, "gate.json", gate)
            _, _, _, contexts, rows, counts = build(root, "scope.json", "search-current.json", "search-manual.md", "gate.json", "theory999", {}, [])
            self.assertEqual(contexts["full_authoritative_scope"], scope)
            self.assertEqual(counts["requests"], 2 + 1 + 6 + 9 + 9 + 5)
            self.assertEqual(len({row["query"] for row in rows}), len(rows))
            self.assertEqual([row for row in rows if row["kind"] == "facet"][0]["current_remaining_operand"], ["missing metric state domain comparison"])
            for row in rows:
                self.assertEqual(row["native_checker_budget"], 0)
                self.assertEqual(row["limit_per_arm"], 4)
                if row["kind"] in ("cp-test", "prym-test"):
                    self.assertIn("integrated_local_test_status", row)


if __name__ == "__main__":
    unittest.main()
