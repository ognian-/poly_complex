"""Independent native boundary audit against the real frozen source closure.

No successful verification is mocked. Negative dependency checks intercept
hash results/read bytes in memory; no mathematical evidence is modified.
Run with the repository's Sage-enabled audited Python environment.
"""
from copy import deepcopy
import importlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory318_services as services
import theory318_interfaces as native
import theory317_interfaces as previous
from theory258_constructors import GuardError
from theory261_search import digest


EXPECTED = (
    ("native-von-Neumann-cohomology", "ModuleCohomologyInput", "NativeModuleCohomology", "rdic", "example_packet"),
    ("sharp-ruler-quartic", "RulerQuarticInput", "NativeRulerQuarticCertificate", "ruler", "example_packet"),
    ("branch-permutation-cycle-descent", "NativeBranchPermutationInput", "NativeBranchPermutationDescent", "hodge", "fixture"),
    ("supported-nonproduct-Thom-comparison", "SupportedGraphInput", "NativeSupportedGraphComparison", "geometry", "fixture"),
    ("terminating-higher-projection", "TerminatingProjectionInput", "NativeTerminatingHigherProjection", "transfer", "fixture"),
    ("two-boundary-integral-response", "TwoBoundaryIntegralInput", "NativeTwoBoundaryIntegralResponse", "metric", "fixture"),
    ("logarithm-Cech-projection", "CechProjectionInput", "NativeCechProjectionObstruction", "overlap", "fixture"),
    ("four-corner-graded-coherence", "FourCornerInput", "NativeFourCornerCoherence", "corner", "fixture"),
)


def given_record(row, value, object_id="input"):
    return {"id": object_id, "type": row[1], "value": deepcopy(value)}


def request(row, object_id="input"):
    return {"interface": row[0], "inputs": [object_id]}


def execute(runner, row, object_id="input", budget=1):
    translated = runner.translate(request(row, object_id))
    if translated["status"] != "bound":
        raise AssertionError("declared native request did not bind: " + repr(translated))
    goal = translated["goal"]
    plan = runner.plan(goal)
    result = runner.execute(plan, goal=goal, reviewer="Theory318 independent native audit",
                            evidence="explicit literal receiver input", checker_budget=budget)
    return result, goal, plan


class Theory318NativeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Pending/missing manifests must fail; a skipped or synthetic pass is
        # not evidence that the production receiver is operational.
        services.verify()
        cls.manifest = json.loads((services.ROOT / services.DEPENDENCY_PATH).read_text())
        cls.rows = EXPECTED
        cls.packets = {}
        for row in cls.rows:
            module = importlib.import_module("theory318_" + row[3])
            cls.packets[row[3]] = getattr(module, row[4])()
        cls.old = previous.engine([])
        cls.current = native.engine([])

    def test_exact_eight_declarations_and_complete_inheritance(self):
        self.assertEqual(tuple((name, ins, out) for name, ins, out, _ in native.SPECS),
                         tuple(row[:3] for row in self.rows))
        self.assertEqual(len(native.RULES), 8)
        self.assertEqual(len(native.INTERFACES), 8)
        self.assertEqual((len(self.old._rules), len(self.old._interfaces)), (221, 233))
        self.assertEqual((len(self.current._rules), len(self.current._interfaces)), (229, 241))
        self.assertEqual(list(self.current._rules)[:221], list(self.old._rules))
        self.assertEqual(list(self.current._interfaces)[:233], list(self.old._interfaces))
        for name, rule in self.old._rules.items():
            self.assertEqual(self.current._rules[name], rule)
        for name, spec in self.old._interfaces.items():
            self.assertEqual(self.current._interfaces[name], spec)
        self.assertEqual(set(self.current._rules) - set(self.old._rules), {row[0] for row in self.rows})
        self.assertEqual(set(self.current._interfaces) - set(self.old._interfaces), {row[0] for row in self.rows})
        self.assertEqual(self.current.registry.raw_types,
                         self.old.registry.raw_types | frozenset(row[1] for row in self.rows))
        for row in self.rows:
            self.assertIn(row[1], self.current.registry.raw_types)
            self.assertNotIn(row[2], self.current.registry.raw_types)

    def test_disabled_delta_is_exactly_theory317(self):
        disabled = native.engine([], include_new=False)
        self.assertEqual(list(disabled._rules.items()), list(self.old._rules.items()))
        self.assertEqual(list(disabled._interfaces.items()), list(self.old._interfaces.items()))
        self.assertEqual(disabled.registry.raw_types, self.old.registry.raw_types)
        for path, expected in self.old._pins.items():
            self.assertEqual(disabled._pins[path], expected)
            self.assertEqual(self.current._pins[path], expected)

    def test_production_closure_pins_every_new_receiver_and_inherited_tensor(self):
        pinned = {row["path"]: row["sha256"] for row in self.manifest["pins"]}
        self.assertEqual(len(pinned), len(self.manifest["pins"]))
        for suffix in ("rdic", "ruler", "hodge", "geometry", "transfer", "metric", "overlap", "corner"):
            path = "apoly/theory318_" + suffix + ".py"
            self.assertIn(path, pinned)
            self.assertEqual(self.current._pins[path], pinned[path])
        self.assertIn("theory315-rdic-v5.json", pinned)
        for path in (services.DEPENDENCY_PATH, "apoly/theory318_services.py", "apoly/theory318_interfaces.py"):
            self.assertIn(path, self.current._pins)
        services.verify()

    def test_all_eight_actual_services_and_mutable_isolation(self):
        for row in self.rows:
            with self.subTest(service=row[0]):
                packet = deepcopy(self.packets[row[3]])
                before = deepcopy(packet)
                fn = getattr(services, row[3])
                result = fn(packet)
                expected = deepcopy(result)
                self.assertEqual(packet, before)
                self.assertEqual(result["automatic_promotions"], 0)
                self.assertIn("input", result)
                result["input"].clear()
                packet.clear()
                self.assertEqual(fn(deepcopy(before)), expected)
                self.assertEqual(self.packets[row[3]], before)

    def test_all_eight_typed_interfaces_execute(self):
        records = [given_record(row, self.packets[row[3]], row[3]) for row in self.rows]
        runner = native.engine(records)
        for row in self.rows:
            with self.subTest(interface=row[0]):
                result, goal, _ = execute(runner, row, row[3])
                self.assertEqual(goal["output_type"], row[2])
                self.assertEqual(result["status"], "constructed")
                self.assertEqual(result["checker_calls"], 1)
                self.assertEqual(result["result"]["automatic_promotions"], 0)
                self.assertEqual(result["result"], getattr(services, row[3])(deepcopy(self.packets[row[3]])))

    def test_unknown_claim_fields_and_source_casts_reject_everywhere(self):
        for row in self.rows:
            for field in ("asserted_certificate", "source_record"):
                with self.subTest(service=row[0], field=field):
                    packet = deepcopy(self.packets[row[3]])
                    packet[field] = {"claimed": True, "theorem": "unbound source label"}
                    with self.assertRaises(ValueError):
                        getattr(services, row[3])(packet)

    def test_new_outputs_cannot_be_uploaded_as_raw_certificates(self):
        for row in self.rows:
            with self.subTest(output=row[2]):
                with self.assertRaisesRegex(GuardError, "raw input sort not registered"):
                    native.engine([{"id": "forged", "type": row[2], "value": {"certificate": True}}])
        record = given_record(self.rows[5], self.packets["metric"])
        record["digest"] = "0" * 64
        with self.assertRaisesRegex(GuardError, "stale supplied payload digest"):
            native.engine([record])

    def test_literal_envelope_precedes_native_parser(self):
        hostile_values = [1.0, (1, 2), {"x": object()}, {1: "non-string-key"},
                          {"x": "a" * 4097}, {"x": 2 ** 513}, {"x": [0] * 5001}]
        deeply_nested = 0
        for _ in range(26):
            deeply_nested = [deeply_nested]
        hostile_values.append(deeply_nested)
        with patch("theory318_metric.receive_packet", side_effect=AssertionError("native parser reached")) as parser:
            for value in hostile_values:
                with self.subTest(value_type=type(value).__name__):
                    with self.assertRaises(ValueError):
                        services.metric(value)
            parser.assert_not_called()

    def test_negative_analysis_flags_survive_the_constructed_envelope(self):
        cases = [
            ("rdic", {}, ("test_cycle_L2_primitive_exists", "image_closed", "uniform_minimal_filling_bound")),
            ("ruler", {}, ("global_positive_quartic_bound_claimed", "actual_nonconstant_zero_energy_motion_claimed")),
            ("hodge", {}, ("requested_class_representable_over_B", "original_Chow_generator_descent_asserted")),
            ("geometry", {}, ("all_unrestricted_caps_commute", "arbitrary_PL_to_Chow", "nested_exact_decoration_identification")),
            ("transfer", {"p2_scale": "0"}, ("all_arity_equations", "strict_unary_inverse_exists", "actual_geometric_DB_comparison")),
            ("overlap", {}, ("global_primitive_correction_exists", "arbitrary_sheaf_cohomology_claimed")),
            ("corner", {}, ("ordinary_composites_equal_at_input", "ordinary_associativity_claimed")),
        ]
        records = []
        for suffix, changed, _ in cases:
            row = next(row for row in self.rows if row[3] == suffix)
            records.append(given_record(row, {**deepcopy(self.packets[suffix]), **changed}, suffix))
        runner = native.engine(records)
        for suffix, _, fields in cases:
            row = next(row for row in self.rows if row[3] == suffix)
            result, _, _ = execute(runner, row, suffix)
            self.assertEqual(result["status"], "constructed")
            for field in fields:
                with self.subTest(service=suffix, field=field):
                    self.assertIs(result["result"][field], False)
        geometry = next(row for row in self.rows if row[3] == "geometry")
        result, _, _ = execute(runner, geometry, "geometry")
        for receipt in result["result"]["supported_Cech_receipts"]:
            self.assertIs(receipt["closed_sphere_global_primitive_exists"], False)
            self.assertIs(receipt["punctured_disk_comparison"]["primitive_vanishing_on_boundary_exists"], False)

    def test_every_dependency_is_rehashed_after_warm_success(self):
        packet = deepcopy(self.packets["metric"])
        services.metric(packet)
        expected = [services.ROOT / row["path"] for row in self.manifest["pins"]]
        actual_hash = services.file_sha
        for _ in range(2):
            with patch.object(services, "file_sha", wraps=actual_hash) as traced:
                services.metric(packet)
            self.assertEqual([call.args[0] for call in traced.call_args_list], expected)

    def test_warm_inherited_octonion_cache_cannot_hide_changed_tensor(self):
        import theory318_corner as corner
        packet = deepcopy(self.packets["corner"])
        services.corner(packet)
        self.assertEqual(corner.tensor_table.cache_info().currsize, 1)
        actual_hash = services.file_sha
        target = services.ROOT / "theory315-rdic-v5.json"
        def changed(path):
            return "0" * 64 if path == target else actual_hash(path)
        with patch.object(services, "file_sha", side_effect=changed):
            with patch.object(corner, "receive_packet", side_effect=AssertionError("native parser reached")) as parser:
                with self.assertRaisesRegex(ValueError, "changed runtime dependency: theory315-rdic-v5.json"):
                    services.corner(packet)
                parser.assert_not_called()
        services.corner(packet)

    def test_changed_last_dependency_rejects_before_native_parser(self):
        packet = deepcopy(self.packets["metric"])
        services.metric(packet)
        last = self.manifest["pins"][-1]["path"]
        target, actual_hash = services.ROOT / last, services.file_sha
        def changed(path):
            return "0" * 64 if path == target else actual_hash(path)
        with patch.object(services, "file_sha", side_effect=changed):
            with patch("theory318_metric.receive_packet", side_effect=AssertionError("native parser reached")) as parser:
                with self.assertRaisesRegex(ValueError, "changed runtime dependency"):
                    services.metric(packet)
                parser.assert_not_called()
        services.verify()

    def test_changed_manifest_bytes_and_pending_authority_reject(self):
        packet = deepcopy(self.packets["metric"])
        services.metric(packet)
        path = services.ROOT / services.DEPENDENCY_PATH
        real_read = Path.read_bytes
        def changed_read(value):
            raw = real_read(value)
            return raw + b" " if value == path else raw
        with patch.object(Path, "read_bytes", autospec=True, side_effect=changed_read):
            with self.assertRaisesRegex(ValueError, "unreviewed Theory318 runtime closure"):
                services.metric(packet)
        with patch.object(services, "DEPENDENCY_SHA", "PENDING"):
            with self.assertRaisesRegex(ValueError, "unreviewed Theory318 runtime closure"):
                services.metric(packet)
        services.verify()

    def test_typed_rejection_is_not_a_positive_certificate(self):
        row = self.rows[5]
        invalid = {**deepcopy(self.packets["metric"]), "asserted_certificate": True}
        runner = native.engine([given_record(row, invalid)])
        result, _, _ = execute(runner, row)
        self.assertEqual(result["status"], "no-certificate")
        self.assertIsNone(result["result"])
        self.assertEqual(result["events"][0]["result"]["status"], "rejected")

    def test_zero_checker_budget_and_separately_bound_goal(self):
        row = self.rows[5]
        runner = native.engine([given_record(row, self.packets["metric"])])
        stopped, goal, plan = execute(runner, row, budget=0)
        self.assertEqual(stopped["status"], "budget-stop")
        self.assertEqual(stopped["checker_calls"], 0)
        altered = deepcopy(goal)
        altered["output_type"] = self.rows[0][2]
        with self.assertRaisesRegex(GuardError, "separately requested goal"):
            runner.execute(plan, goal=altered, reviewer="independent test", evidence="hostile", checker_budget=1)
        forged = deepcopy(plan)
        forged["candidates"][0]["steps"][0]["rule"] = self.rows[0][0]
        forged["digest"] = digest({key: value for key, value in forged.items() if key != "digest"})
        with self.assertRaisesRegex(GuardError, "current object-bound derivation"):
            runner.execute(forged, goal=goal, reviewer="independent test", evidence="hostile", checker_budget=1)

    def test_typed_payload_and_result_isolation(self):
        row = self.rows[0]
        original = deepcopy(self.packets["rdic"])
        records = [given_record(row, original)]
        runner = native.engine(records)
        result, goal, plan = execute(runner, row)
        expected = deepcopy(result)
        records[0]["value"]["projection"][0][0] = "0"
        detached = runner.registry.get("input")
        detached["value"]["projection"][0][0] = "0"
        result["result"]["input"]["projection"][0][0] = "0"
        repeated = runner.execute(plan, goal=goal, reviewer="Theory318 independent native audit",
                                  evidence="explicit literal receiver input", checker_budget=1)
        self.assertEqual(repeated, expected)
        self.assertEqual(runner.registry.get("input")["value"], original)

    def test_native_templates_are_detached_between_engines(self):
        first = native.engine([])
        target = self.rows[0][0]
        first._interfaces[target].templates[0]["rule"] = "caller-forged-template"
        with self.assertRaisesRegex(GuardError, "contract changed"):
            first._verify()
        second = native.engine([])
        self.assertEqual(second._interfaces[target].templates[0]["rule"], target)
        self.assertEqual(native.INTERFACES[0].templates[0]["rule"], target)
        second._verify()


if __name__ == "__main__":
    unittest.main(verbosity=2)
