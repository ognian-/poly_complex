"""Provenance/path tests only: no held-out evaluation or full atlas rebuild."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

import theory260_live_search as live
from theory260_search import AtlasConstructiveSearch


class LiveBoundaryTests(unittest.TestCase):
    def engine(self):
        def fake_init(engine, *, current=True):
            engine.pins = {"apoly/theory260_planner.py": live.file_sha(live.ROOT / "apoly/theory260_planner.py")}
            engine.query = lambda question: {"question": question, "source_versions": deepcopy(engine.pins)}
        with patch.object(AtlasConstructiveSearch, "__init__", fake_init):
            return live.AtlasConstructiveLiveSearch()

    def packet(self, engine):
        given = [{"id": "raw", "type": "RationalChain",
                  "value": {"ranks": [1], "boundaries": [], "coefficient": "Q"}}]
        packet = engine.propose("rational homology", given=given, goal="RationalHomology")
        return packet, packet["construction_plans"]["portfolio"][0]["id"]

    def test_returned_pins_are_detached_and_mutation_rejects(self):
        engine = self.engine()
        packet, candidate = self.packet(engine)
        original = dict(engine._original_pins)
        self.assertIsNot(packet["source_pins"], engine.pins)
        packet["source_pins"].clear()
        self.assertEqual(engine.pins, original)
        self.assertEqual(dict(engine._original_pins), original)
        with self.assertRaisesRegex(ValueError, "envelope source pins"):
            engine.run(packet, candidate, reviewer="test-review", evidence="explicit local fixture")

    def test_engine_pin_mutation_cannot_redefine_original_snapshot(self):
        engine = self.engine()
        packet, candidate = self.packet(engine)
        engine.pins.clear()
        with self.assertRaisesRegex(ValueError, "engine pin state changed"):
            engine.run(packet, candidate, reviewer="test-review", evidence="explicit local fixture")
        with self.assertRaisesRegex(ValueError, "engine pin state changed"):
            engine.propose("rational homology")
        with self.assertRaises(TypeError):
            engine._original_pins["new"] = "forged"

    def test_changed_original_file_digest_rejects(self):
        engine = self.engine()
        packet, candidate = self.packet(engine)
        with patch.object(live, "file_sha", return_value="changed"):
            with self.assertRaisesRegex(ValueError, "original pinned source changed"):
                engine.run(packet, candidate, reviewer="test-review", evidence="explicit local fixture")

    def test_same_planner_packet_and_actual_execution(self):
        engine = self.engine()
        packet, candidate = self.packet(engine)
        core_packet = AtlasConstructiveSearch.propose(engine, "rational homology",
            given=packet["construction_plans"]["given"], goal="RationalHomology")
        self.assertEqual(packet["construction_plans"], core_packet["construction_plans"])
        result = engine.run(packet, candidate, reviewer="test-review", evidence="explicit local fixture")
        self.assertEqual(result["status"], "constructed")
        self.assertEqual(result["checker_calls"], 1)
        self.assertTrue(packet["live_boundary"]["post_heldout_provenance_only_hardening"])
        self.assertFalse(packet["live_boundary"]["new_performance_evaluation"])

    def test_bad_envelope_and_question_binding_reject(self):
        engine = self.engine()
        packet, candidate = self.packet(engine)
        for bad in (None, [], "envelope"):
            with self.assertRaisesRegex(ValueError, "dictionary envelope"):
                engine.run(bad, candidate, reviewer="test-review", evidence="fixture")
        with self.assertRaisesRegex(ValueError, "question mismatch"):
            engine.run({**packet, "question": "another question"}, candidate,
                       reviewer="test-review", evidence="fixture")

    def test_relative_and_inside_absolute_outputs(self):
        with tempfile.TemporaryDirectory(dir=live.ROOT, prefix="t260-live-test-") as directory:
            base = Path(directory)
            rel = str(base.relative_to(live.ROOT) / "nested" / "result.json")
            self.assertEqual(live.contained_output_path(rel), rel)
            self.assertEqual(live.contained_output_path(str(base / "nested" / "result.json")), rel)
            with self.assertRaisesRegex(ValueError, "not a directory"):
                live.contained_output_path(directory)

    def test_traversal_outside_and_symlink_escape_reject(self):
        for raw in ("../outside.json", "part/../inside.json", "/tmp/t260-escaped-output.json"):
            with self.assertRaises(ValueError):
                live.contained_output_path(raw)
        with tempfile.TemporaryDirectory(dir=live.ROOT, prefix="t260-live-test-") as directory:
            with tempfile.TemporaryDirectory(prefix="t260-live-outside-") as outside:
                link = Path(directory) / "escape"
                link.symlink_to(outside, target_is_directory=True)
                with self.assertRaisesRegex(ValueError, "inside the repository"):
                    live.contained_output_path(str(link / "result.json"))

    def test_unsafe_cli_output_rejected_before_engine_construction(self):
        with patch.object(live, "AtlasConstructiveLiveSearch") as engine:
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                live.main(["--question", "anything", "--out", "../outside.json"])
            self.assertEqual(error.exception.code, 2)
            engine.assert_not_called()

    def test_safe_cli_output_uses_append_only_installer_and_closes(self):
        fake = Mock()
        fake.propose.return_value = {"schema": "local-test", "automatic_promotions": 0}
        with tempfile.TemporaryDirectory(dir=live.ROOT, prefix="t260-live-test-") as directory:
            output = Path(directory) / "result.json"
            with patch.object(live, "AtlasConstructiveLiveSearch", return_value=fake):
                with redirect_stdout(io.StringIO()):
                    live.main(["--question", "anything", "--out", str(output)])
            self.assertEqual(json.loads(output.read_text()), fake.propose.return_value)
            fake.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
