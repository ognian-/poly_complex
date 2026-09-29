"""Independent six-receiver guard audit; proofs are not theorem oracles.

Direct module tests can run before the runtime closure is frozen. The frozen
engine class explicitly skips while DEPENDENCY_SHA is PENDING; its eventual
positive runs never mock verification. Negative pin tests modify memory only.
"""
from copy import deepcopy
import importlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory320_services as services
import theory320_interfaces as native
import theory319_interfaces as previous
from theory258_constructors import GuardError
from theory261_search import digest
from theory269_live_search import catalogue


EXPECTED = (
    ("elliptic-cycle-response", "EllipticCycleResponseInput", "NativeEllipticCycleResponse", "joint"),
    ("closed-interface-transmission", "ClosedTransmissionInput", "NativeClosedTransmission", "rdic"),
    ("weighted-triple-link-fold", "WeightedTripleLinkInput", "NativeWeightedTripleLink", "fold"),
    ("native-Chow-deck-reduction", "NativeChowDeckInput", "NativeChowDeckReduction", "hodge"),
    ("relative-filtered-homotopy", "RelativeFilteredHomotopyInput", "NativeRelativeFilteredHomotopy", "transfer"),
    ("reconstructed-constraint-unfolding", "PerturbedRulerInput", "NativePerturbedRuler", "metric"),
)


def modules_and_packets():
    modules = {row[3]: importlib.import_module("theory320_" + row[3]) for row in EXPECTED}
    return modules, {key: mod.fixture() for key, mod in modules.items()}


def given(row, packet, object_id=None):
    return {"id": object_id or row[3], "type": row[1], "value": deepcopy(packet)}


def execute(runner, row, object_id=None, budget=1):
    request = {"interface": row[0], "inputs": [object_id or row[3]]}
    translated = runner.translate(request)
    if translated["status"] != "bound":
        raise AssertionError("named supplied interface failed to bind: " + repr(translated))
    goal = translated["goal"]
    plan = runner.plan(goal)
    result = runner.execute(plan, goal=goal, reviewer="Theory320 independent runtime review",
                            evidence="literal supplied receiver; written proofs retain their own authority",
                            checker_budget=budget)
    return result, goal, plan


def nested(value, field):
    for key in field.split("."):
        value = value[key]
    return value


MALFORMED = {
    "joint": {"retain_multiplicity": False},
    "rdic": {"totalization_sign": "+1"},
    "fold": {"edge_weights": [["0", "2", "3", "4"]]*3},
    "hodge": {"origin": ["0", "-1"]},
    "transfer": {"metrics_trivial_near_D": False},
    "metric": {"radius": "1/2"},
}

# These are legitimate analysis outputs, not asserted positive fillers.
ANALYSIS_CASES = (
    ("joint", {"parameter": "4"},
     ("cycle_constructed", "family_parameter_allowed", "section_pair_regular",
      "response_L2_primitive", "arbitrary_Hodge_producer")),
    ("rdic", {},
     ("total_cohomology_computed", "selfadjoint_total_laplacian_claimed",
      "global_smooth_parallel_transport_claimed", "spatial_operator_right_Linfinity_linear")),
    ("fold", {},
     ("ordinary_associativity_claimed", "full_supported_filtered_or_DB_comparison",
      "metric_weights_are_trace_multiplicities", "geometry.shuffle_after_AW_is_identity_claimed",
      "correction_cube.primitive_edge_support_unchanged_claimed",
      "tensor.canonical_tensor_Green_homotopy_claimed")),
    ("hodge", {},
     ("Betti_faithfulness_required", "native_Chow_pullback_inverse_required",
      "ambient_integral_saturation_asserted", "integral_Chow_equality_asserted")),
    ("transfer", {}, ("actual_geometric_primitives_computed", "rational_W_F_DB_inverse")),
    ("metric", {"epsilon": "0", "delta": "0", "point": ["1", "0", "9/8"]},
     ("regular_geometric_solution", "uniform_inverse_at_delta_zero")),
)


class Theory320DirectReceiverTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.modules, cls.packets = modules_and_packets()

    def test_six_literal_fixtures_return_scoped_receipts(self):
        for row in EXPECTED:
            key = row[3]
            with self.subTest(receiver=key):
                result = self.modules[key].receive_packet(deepcopy(self.packets[key]))
                self.assertEqual(result["automatic_promotions"], 0)
                self.assertEqual(result["input"], self.packets[key])

    def test_unknown_claim_and_source_fields_reject(self):
        for key, mod in self.modules.items():
            for field in ("asserted_certificate", "source_record", "full_benchmark_discharged"):
                p = deepcopy(self.packets[key]); p[field] = {"claimed": True}
                with self.subTest(receiver=key, field=field), self.assertRaises(ValueError):
                    mod.receive_packet(p)

    def test_every_missing_field_rejects(self):
        for key, mod in self.modules.items():
            for field in self.packets[key]:
                p = deepcopy(self.packets[key]); del p[field]
                with self.subTest(receiver=key, field=field), self.assertRaises(ValueError):
                    mod.receive_packet(p)

    def test_wrong_coefficients_and_receivers_reject(self):
        for key, mod in self.modules.items():
            for field, value in (("coefficient", "Z"), ("receiver", "unbound-receiver")):
                p = deepcopy(self.packets[key]); p[field] = value
                with self.subTest(receiver=key, field=field), self.assertRaises(ValueError):
                    mod.receive_packet(p)

    def test_changed_domain_and_scope_guards(self):
        for key, mod in self.modules.items():
            p = {**deepcopy(self.packets[key]), **MALFORMED[key]}
            with self.subTest(receiver=key), self.assertRaises(ValueError):
                mod.receive_packet(p)

    def test_canonical_numbers_booleans_and_parameter_bounds(self):
        changes = {
            "joint": [("parameter", True), ("parameter", "2/2"), ("parameter", "101")],
            "rdic": [("weight_exponent", True), ("weight_exponent", "2/2"), ("weight_exponent", "0")],
            "fold": [("harmonic_coordinates", [True]+["0"]*7),
                     ("harmonic_coordinates", ["2/2"]+["0"]*7)],
            "hodge": [("channel_coefficients", [True]+["0"]*3),
                      ("channel_coefficients", ["2/2"]+["0"]*3)],
            "transfer": [("dt_filtration", True), ("primitive_authority", "runtime-solver")],
            "metric": [("epsilon", True), ("epsilon", "2/2"), ("epsilon", "9"),
                       ("delta", "1"), ("point", ["2", "0", "1"])],
        }
        for key, fields in changes.items():
            for field, value in fields:
                p = deepcopy(self.packets[key]); p[field] = value
                with self.subTest(receiver=key, field=field, value=value), self.assertRaises(ValueError):
                    self.modules[key].receive_packet(p)

    def test_input_fixture_and_cached_output_copy_isolation(self):
        for key, mod in self.modules.items():
            p = deepcopy(self.packets[key]); before = deepcopy(p)
            result = mod.receive_packet(p); expected = deepcopy(result)
            self.assertEqual(p, before)
            result["input"].clear()
            for value in result.values():
                if isinstance(value, list):
                    value.clear()
                elif isinstance(value, dict):
                    value.clear()
            p.clear()
            with self.subTest(receiver=key):
                self.assertEqual(mod.receive_packet(deepcopy(before)), expected)
                self.assertEqual(mod.fixture(), self.packets[key])

    def test_negative_analyses_do_not_become_positive_fillers(self):
        for key, changes, fields in ANALYSIS_CASES:
            result = self.modules[key].receive_packet({**deepcopy(self.packets[key]), **changes})
            for field in fields:
                with self.subTest(receiver=key, field=field):
                    self.assertIs(nested(result, field), False)
            if key == "joint":
                self.assertIsNone(result["Chow_Z_coefficients"])
                self.assertIsNone(result["codimension"])
                self.assertIn("fixed reference t=0", result["collision_and_response_scope"])
            if key == "metric":
                self.assertTrue(result["zero_energy"])
                self.assertIsNone(result["positive_s_zero_count"])
            if key == "transfer":
                self.assertIn("not this free-algebra checker", result["base_cubic_relation_authority"])
            if key == "hodge":
                self.assertEqual(result["new_independent_Hodge_classes"], 0)


class Theory320FrozenRuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if services.DEPENDENCY_SHA == "PENDING":
            raise unittest.SkipTest("Theory320 runtime closure pending: direct module tests only")
        services.verify()
        cls.manifest = json.loads((services.ROOT/services.DEPENDENCY_PATH).read_text())
        cls.modules, cls.packets = modules_and_packets()
        cls.old, cls.current = previous.engine([]), native.engine([])

    def test_exact_six_declarations_and_unchanged_inheritance(self):
        self.assertEqual(tuple((n, i, o) for n, i, o, _ in native.SPECS), tuple(r[:3] for r in EXPECTED))
        self.assertEqual((len(native.RULES), len(native.INTERFACES)), (6, 6))
        self.assertEqual((len(self.old._rules), len(self.old._interfaces)), (237, 249))
        self.assertEqual((len(self.current._rules), len(self.current._interfaces)), (243, 255))
        for name, rule in self.old._rules.items():
            self.assertEqual(self.current._rules[name], rule)
        for name, spec in self.old._interfaces.items():
            self.assertEqual(self.current._interfaces[name], spec)
        self.assertEqual(set(self.current._rules)-set(self.old._rules), {r[0] for r in EXPECTED})
        self.assertEqual(set(self.current._interfaces)-set(self.old._interfaces), {r[0] for r in EXPECTED})
        self.assertEqual(self.current.registry.raw_types, self.old.registry.raw_types | {r[1] for r in EXPECTED})

    def test_disabled_delta_retains_all_previous_receivers(self):
        disabled = native.engine([], include_new=False)
        self.assertEqual(list(disabled._rules.items()), list(self.old._rules.items()))
        self.assertEqual(list(disabled._interfaces.items()), list(self.old._interfaces.items()))
        self.assertEqual(disabled.registry.raw_types, self.old.registry.raw_types)
        for path, expected in self.old._pins.items():
            self.assertEqual(disabled._pins[path], expected)
            self.assertEqual(self.current._pins[path], expected)

    def test_closure_pins_six_modules_and_no_duplicate_paths(self):
        pins = {row["path"]: row["sha256"] for row in self.manifest["pins"]}
        self.assertEqual(len(pins), len(self.manifest["pins"]))
        for row in EXPECTED:
            path = "apoly/theory320_"+row[3]+".py"
            self.assertIn(path, pins)
            self.assertEqual(self.current._pins[path], pins[path])
        for path in (services.DEPENDENCY_PATH, "apoly/theory320_services.py", "apoly/theory320_interfaces.py"):
            self.assertIn(path, self.current._pins)

    def test_catalogue_unchanged_and_no_source_cast(self):
        packets = catalogue(); before = deepcopy(packets)
        old, new = previous.engine(packets), native.engine(packets)
        self.assertEqual(len(packets), 54)
        self.assertEqual(old.registry.snapshot()["objects"], new.registry.snapshot()["objects"])
        self.assertFalse({r[1] for r in EXPECTED} & {p["type"] for p in packets})
        packets[0]["value"] = {"caller_mutated": True}
        self.assertEqual(catalogue(), before)

    def test_services_and_typed_interfaces_execute_all_six(self):
        runner = native.engine([given(r, self.packets[r[3]]) for r in EXPECTED])
        for row in EXPECTED:
            with self.subTest(interface=row[0]):
                result, goal, _ = execute(runner, row)
                self.assertEqual(goal["output_type"], row[2])
                self.assertEqual(result["status"], "constructed")
                self.assertEqual(result["checker_calls"], 1)
                actual = getattr(services, row[3])(deepcopy(self.packets[row[3]]))
                self.assertEqual(result["result"], actual)
                self.assertEqual(actual, self.modules[row[3]].receive_packet(deepcopy(self.packets[row[3]])))
                self.assertEqual(actual["automatic_promotions"], 0)

    def test_unknown_missing_wrong_coefficient_and_domain_reject_through_engine(self):
        for row in EXPECTED:
            for change in ({"forged_result": True}, {"coefficient": "Z"}, MALFORMED[row[3]]):
                p = {**deepcopy(self.packets[row[3]]), **change}
                with self.subTest(interface=row[0], change=change):
                    with self.assertRaises(ValueError): getattr(services, row[3])(p)
                    runner = native.engine([given(row, p)])
                    result, _, _ = execute(runner, row)
                    self.assertEqual(result["status"], "no-certificate")
                    self.assertIsNone(result["result"])
                    self.assertEqual(result["events"][0]["result"]["status"], "rejected")
            p = deepcopy(self.packets[row[3]]); del p["coefficient"]
            with self.assertRaises(ValueError): getattr(services, row[3])(p)

    def test_constructed_envelopes_preserve_negative_analysis(self):
        rows = {r[3]: r for r in EXPECTED}
        runner = native.engine([given(rows[key], {**deepcopy(self.packets[key]), **change})
                                for key, change, _ in ANALYSIS_CASES])
        for key, _, fields in ANALYSIS_CASES:
            result, _, _ = execute(runner, rows[key])
            self.assertEqual(result["status"], "constructed")
            for field in fields:
                with self.subTest(receiver=key, field=field):
                    self.assertIs(nested(result["result"], field), False)

    def test_missing_inputs_types_and_output_certificate_uploads(self):
        runner = native.engine([])
        for row in EXPECTED:
            result = runner.translate({"interface": row[0], "inputs": ["not-supplied"]})
            self.assertEqual(result["status"], "unresolved-input")
            self.assertEqual(result["checker_calls"], 0)
            with self.assertRaisesRegex(GuardError, "raw input sort not registered"):
                native.engine([{"id": "forged", "type": row[2], "value": {"certificate": True}}])
        runner = native.engine([given(EXPECTED[0], self.packets["joint"])])
        result = runner.translate({"interface": EXPECTED[1][0], "inputs": ["joint"]})
        self.assertEqual(result["status"], "type-mismatch")
        self.assertEqual(result["checker_calls"], 0)
        p = given(EXPECTED[0], self.packets["joint"]); p["digest"] = "0"*64
        with self.assertRaisesRegex(GuardError, "stale supplied payload digest"): native.engine([p])

    def test_zero_budget_every_receiver_and_bad_budget_types(self):
        runner = native.engine([given(r, self.packets[r[3]]) for r in EXPECTED])
        for row in EXPECTED:
            result, goal, plan = execute(runner, row, budget=0)
            self.assertEqual(result["status"], "budget-stop")
            self.assertEqual(result["checker_calls"], 0)
            self.assertIsNone(result["result"])
            for budget in (True, -1, 129):
                with self.assertRaisesRegex(GuardError, "primitive checker budget"):
                    runner.execute(plan, goal=goal, reviewer="audit", evidence="literal", checker_budget=budget)

    def test_separately_bound_goal_and_forged_plan(self):
        row = EXPECTED[0]; runner = native.engine([given(row, self.packets[row[3]])])
        _, goal, plan = execute(runner, row, budget=0)
        altered = deepcopy(goal); altered["output_type"] = EXPECTED[1][2]
        with self.assertRaisesRegex(GuardError, "separately requested goal"):
            runner.execute(plan, goal=altered, reviewer="audit", evidence="hostile", checker_budget=1)
        forged = deepcopy(plan); forged["candidates"][0]["steps"][0]["rule"] = EXPECTED[1][0]
        forged["digest"] = digest({k: v for k, v in forged.items() if k != "digest"})
        with self.assertRaisesRegex(GuardError, "current object-bound derivation"):
            runner.execute(forged, goal=goal, reviewer="audit", evidence="hostile", checker_budget=1)

    def test_literal_envelope_rejects_before_native_parser(self):
        hostiles = [1.0, (1, 2), {"x": object()}, {1: "bad-key"}, {"x": "a"*4097},
                    {"x": 2**513}, {"x": [0]*5001}]
        deep = 0
        for _ in range(26): deep = [deep]
        hostiles.append(deep)
        with patch("theory320_transfer.receive_packet", side_effect=AssertionError("native parser reached")) as parser:
            for value in hostiles:
                with self.assertRaises(ValueError): services.transfer(value)
            parser.assert_not_called()

    def test_service_and_typed_result_copy_isolation(self):
        for row in EXPECTED:
            p = deepcopy(self.packets[row[3]]); before = deepcopy(p)
            result = getattr(services, row[3])(p); expected = deepcopy(result)
            result["input"].clear(); p.clear()
            self.assertEqual(getattr(services, row[3])(deepcopy(before)), expected)
        row = EXPECTED[0]; data = [given(row, self.packets["joint"])]
        runner = native.engine(data); result, goal, plan = execute(runner, row)
        expected = deepcopy(result)
        data[0]["value"].clear(); runner.registry.get("joint")["value"].clear()
        result["result"]["input"].clear()
        repeated = runner.execute(plan, goal=goal, reviewer="Theory320 independent runtime review",
                                  evidence="literal supplied receiver; written proofs retain their own authority",
                                  checker_budget=1)
        self.assertEqual(repeated, expected)

    def test_warm_success_rehashes_every_dependency_and_rejects_changed_leaf(self):
        services.transfer(deepcopy(self.packets["transfer"]))
        paths = [services.ROOT/row["path"] for row in self.manifest["pins"]]
        actual_hash = services.file_sha
        with patch.object(services, "file_sha", wraps=actual_hash) as traced:
            services.transfer(deepcopy(self.packets["transfer"]))
        self.assertEqual([c.args[0] for c in traced.call_args_list], paths)
        target = paths[-1]
        def changed(path): return "0"*64 if path == target else actual_hash(path)
        with patch.object(services, "file_sha", side_effect=changed):
            with patch("theory320_transfer.receive_packet", side_effect=AssertionError("parser reached")) as parser:
                with self.assertRaisesRegex(ValueError, "changed runtime dependency"):
                    services.transfer(deepcopy(self.packets["transfer"]))
                parser.assert_not_called()

    def test_manifest_bytes_pending_authority_and_cached_fold_do_not_bypass_pins(self):
        packet = deepcopy(self.packets["fold"]); services.fold(packet)
        path, real_read = services.ROOT/services.DEPENDENCY_PATH, Path.read_bytes
        def changed_read(value):
            raw = real_read(value)
            return raw+b" " if value == path else raw
        with patch.object(Path, "read_bytes", autospec=True, side_effect=changed_read):
            with self.assertRaisesRegex(ValueError, "unreviewed Theory320 runtime closure"): services.fold(packet)
        with patch.object(services, "DEPENDENCY_SHA", "PENDING"):
            with self.assertRaisesRegex(ValueError, "unreviewed Theory320 runtime closure"): services.fold(packet)
        services.verify()

    def test_interface_templates_are_detached(self):
        first = native.engine([]); name = EXPECTED[0][0]
        first._interfaces[name].templates[0]["rule"] = "forged-rule"
        with self.assertRaisesRegex(GuardError, "contract changed"): first._verify()
        second = native.engine([])
        self.assertEqual(second._interfaces[name].templates[0]["rule"], name)
        self.assertEqual(native.INTERFACES[0].templates[0]["rule"], name)
        second._verify()


if __name__ == "__main__":
    unittest.main(verbosity=2)
