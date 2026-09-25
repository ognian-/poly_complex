"""Independent adversarial review of parent-owned native wrappers (read-only)."""
import copy
from dataclasses import asdict
import json
import itertools
from pathlib import Path
import unittest
from unittest.mock import patch

import theory265_search as native
import theory265_ac_geometry as geometry
from theory258_constructors import GuardError
from theory265_hodge import produce_detector, detector


def fixture():
    measure = {"carrier_id": "X", "support_ids": ["a", "b"],
               "masses": [1, 1], "features": [[0, 1], [1, 0]]}
    tangent = {"carrier_id": "X", "support_ids": ["a", "b"], "columns": [[1, 1]]}
    return [{"id": "m", "type": "PositiveFeatureMeasure", "value": measure},
            {"id": "t", "type": "ParameterTangent", "value": tangent}]


class NativeReview(unittest.TestCase):
    def test_implementation_closure_and_mocked_source_change(self):
        engine = native.engine(fixture())
        goal = engine.bind("construct-lossless-coinput", ["m", "t"])
        packet = engine.plan(goal)
        required = {"apoly/" + name for name in (
            "theory265_inputs.py", "theory265_hodge.py", "theory265_solid.py",
            "theory265_ac_substitution.py", "theory265_ac_geometry.py",
            "theory264_ac_receiver.py", "presentation_residual_core.py", "theory264_fisher.py")}
        self.assertTrue(required <= packet["source_pins"].keys())
        target = Path(native.__file__).resolve().parent / "theory265_inputs.py"
        original = Path.read_bytes
        def changed(path):
            data = original(path)
            return data + b"\n# mocked changed dependency\n" if path.resolve() == target else data
        with patch.object(Path, "read_bytes", changed):
            with self.assertRaisesRegex(GuardError, "pinned receiver source changed"):
                engine.execute(packet, goal=goal, reviewer="r", evidence="e")

    def test_parent_budget_counts_primitives(self):
        engine = native.engine(fixture())
        goal = engine.bind("construct-lossless-coinput", ["m", "t"])
        for budget in (0, 1, 2):
            result = engine.search(goal, reviewer="independent-native-review", evidence="literal-fixture", checker_budget=budget)
            self.assertEqual(result["checker_calls"], budget)
            if budget < 2:
                self.assertEqual(result["status"], "budget-stop")
                self.assertIsNone(result["certificate"])
            else:
                self.assertEqual(result["status"], "constructed")
                self.assertTrue(result["result"]["lossless"])
                self.assertEqual(result["result"]["ambient_loss_rank"], 1)
        with self.assertRaises(GuardError):
            engine.search(goal, reviewer="r", evidence="e", checker_budget=True)

    def test_coinput_ambiguity_and_mismatch(self):
        given = fixture()
        given[1]["names"] = ["shared"]
        given.append({**copy.deepcopy(given[1]), "id": "t2"})
        engine = native.engine(given)
        result = engine.translate("Construct a lossless statistic for m along shared")
        self.assertEqual(result["status"], "ambiguous-input")
        self.assertEqual(result["checker_calls"], 0)
        self.assertEqual(engine.translate("Construct a lossless statistic for m along missing")["status"], "unresolved-input")
        for change in ({"carrier_id": "Y"}, {"support_ids": ["b", "a"]}):
            given = fixture()
            given[1]["value"].update(change)
            engine = native.engine(given)
            result = engine.search(engine.bind("construct-lossless-coinput", ["m", "t"]), reviewer="r", evidence="e")
            self.assertIsNone(result["certificate"])
            self.assertEqual(result["events"][0]["result"]["status"], "rejected")

    def test_polygon_malformed_json_rejects_not_crashes(self):
        valid = json.loads(json.dumps(asdict(geometry.prospective_polygon(4, 0, 0))))
        for bad_face in ([0, 1, []], [0, {}, 2], [0, True, 2], [0, 1.0, 2], [0, 1, None]):
            packet = copy.deepcopy(valid)
            packet["triangles"][0] = bad_face
            with self.assertRaises(GuardError):
                native.polygon([packet])
            engine = native.engine([{"id": "p", "type": "EmbeddedPolygon", "value": packet}])
            result = engine.search(engine.bind("ac-polygon-realization", ["p"]), reviewer="r", evidence="e")
            self.assertIsNone(result["certificate"])
            self.assertEqual(result["events"][0]["result"]["status"], "rejected")

    def test_native_ac_output_keeps_full_atomic_certificate(self):
        valid = json.loads(json.dumps(asdict(geometry.prospective_polygon(4, 0, 0))))
        engine = native.engine([{"id": "p", "type": "EmbeddedPolygon", "value": valid}])
        result = engine.search(engine.bind("ac-polygon-realization", ["p"]), reviewer="r", evidence="e", checker_budget=1)
        self.assertEqual(result["checker_calls"], 1)
        cert = result["result"]["certificate"]
        self.assertEqual(cert["spec"], "sac-r8-v1")
        self.assertEqual(cert["target"], [])
        self.assertEqual(len(cert["moves"]), cert["atomic_length"])
        self.assertGreater(cert["atomic_length"], 1)
        self.assertEqual(result["result"]["rotation"]["orientable_capped_genus"], 0)

    def test_no_raw_certificate_or_realization_field(self):
        with self.assertRaises(GuardError):
            native.engine([{"id": "fake", "type": "ACMoveCertificate", "value": {"moves": []}}])
        with self.assertRaises(GuardError):
            native.annihilator([{"matrix": [[0]], "vector": [1], "realized": True}])
        with self.assertRaises(GuardError):
            native.monodromy([{"matrix": [[0]], "vector": [1], "projection": [[1]], "geometric": True}])
        with self.assertRaises(GuardError):
            native.introduction([{"source": [[1], [2]], "word": [2], "factors": [{"row": 0, "sign": 1, "conjugator": []}]}])

    def test_generic_cokernel_is_not_monodromy_realization(self):
        cases = [([[1]], [1], False), ([[0]], [1], True),
                 ([[1, 0], [0, 0]], [0, 1], True), ([[1, 0], [0, 0]], [1, 0], False),
                 ([[0, 1], [0, 0]], [1, 0], False)]
        for matrix, vector, expected in cases:
            supplied = produce_detector(matrix, vector)
            result = detector(**supplied)
            self.assertEqual(result["nonzero_coinvariant"], expected)
            self.assertIn("geometric monodromy and regulator origin not inferred", result["authority"])
            self.assertNotIn("realized", result)
        for packet in ({"matrix": [[[]]], "vector": [1]}, {"matrix": [[0]], "vector": [True]},
                       {"matrix": [[0]], "vector": [1.0]}, {"matrix": [[0]], "vector": ["1/0"]}):
            with self.assertRaises(GuardError):
                native.annihilator([packet])

    def test_cokernel_independent_two_by_two_minor_oracle(self):
        def two_row_rank(matrix):
            columns = list(zip(*matrix))
            if any(a * d - b * c for (a, b), (c, d) in itertools.combinations(columns, 2)):
                return 2
            return int(any(x for row in matrix for x in row))
        for entries in itertools.product((-1, 0, 1), repeat=4):
            matrix = [list(entries[:2]), list(entries[2:])]
            for vector in itertools.product((-1, 0, 1), repeat=2):
                expected = two_row_rank([row + [v] for row, v in zip(matrix, vector)]) > two_row_rank(matrix)
                result = detector(**produce_detector(matrix, list(vector)))
                self.assertEqual(result["nonzero_coinvariant"], expected)


if __name__ == "__main__":
    unittest.main()
