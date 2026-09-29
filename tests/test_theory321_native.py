"""Independent Theory321 receiver audit, not a geometric/analytic theorem oracle.

Direct guards can run before closure publication. Frozen positives use the real
verification path and skip explicitly while its authority marker is PENDING.
Negative closure tests mutate memory only, never pinned evidence on disk.
"""
from copy import deepcopy
from dataclasses import replace
import ast
import importlib
import inspect
import json
from pathlib import Path
import sys
import textwrap
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory321_services as services
import theory321_interfaces as native
import theory320_interfaces as previous
from theory258_constructors import GuardError
from theory261_search import digest
from theory269_live_search import catalogue


EXPECTED = (
    ("collision-flat-closure", "FlatCollisionInput", "NativeFlatCollisionClosure", "joint"),
    ("actual-trace-spectral-domain", "ActualTraceSpectralInput", "NativeActualTraceSpectral", "rdic"),
    ("filtered-period-realization", "FilteredPeriodInput", "NativeFilteredPeriod", "fold"),
    ("Gaussian-Chow-transport", "GaussianChowInput", "NativeGaussianChow", "hodge"),
    ("atomic-collision-spectrum", "AtomicCollisionInput", "NativeAtomicCollision", "atomic"),
    ("resolved-ruler-metric", "ResolvedRulerMetricInput", "NativeResolvedRulerMetric", "metric"),
)


def modules_and_packets():
    modules = {row[3]: importlib.import_module("theory321_" + row[3]) for row in EXPECTED}
    return modules, {key: mod.fixture() for key, mod in modules.items()}


def given(row, packet, object_id=None):
    return {"id": object_id or row[3], "type": row[1], "value": deepcopy(packet)}


def execute(runner, row, object_id=None, budget=1):
    translated = runner.translate({"interface": row[0], "inputs": [object_id or row[3]]})
    if translated["status"] != "bound":
        raise AssertionError("supplied interface did not bind: " + repr(translated))
    goal = translated["goal"]
    plan = runner.plan(goal)
    result = runner.execute(plan, goal=goal, reviewer="Theory321 independent runtime review",
                            evidence="literal analysis only; written proofs have separate authority",
                            checker_budget=budget)
    return result, goal, plan


def nested(value, field):
    for key in field.split("."):
        value = value[key]
    return value


DOMAIN_CHANGES = {
    "joint": {"saturate_parameter": False},
    "rdic": {"totalization_sign": "+1"},
    "fold": {"edge_weights": [["0", "2", "3", "4"] for _ in range(3)]},
    "hodge": {"origin": ["0", "-1"]},
    "atomic": {"atomic_trace": "normalized"},
    "metric": {"retain_branch": False},
}

# A constructed receiver envelope can legitimately carry these negative facts.
ANALYSIS_CASES = (
    ("joint", {}, ("naive_fibre_pure", "new_nondivisor_Hodge_class")),
    ("rdic", {}, ("spatial_Hilbert_dimension_is_coefficient_trace",
                   "harmonic_spectral_certificate.full_singular_total_spectrum_claimed",
                   "native_lattice_action_supplied", "solid_or_perfectoid_adapter_supplied",
                   "full_singular_total_cohomology_computed")),
    ("fold", {}, ("universal.real_parameter_homotopy_preserves_F3",
                   "comparison.all_simplex_K_checks_claimed",
                   "comparison.strict_multiplicative_integration",
                   "comparison.smooth_bump_integrals_numerically_evaluated",
                   "rational_mixed_Hodge_or_Deligne_comparison",
                   "rational_periods_imply_rational_form_model",
                   "smooth_form_equals_supported_divisor_current",
                   "geometric_chain_K_preserves_F_claimed",
                   "arbitrary_simplicial_metric_supplied", "continuous_form_harmonicity_claimed",
                   "carrier_K_preserves_nonproduct_support_claimed",
                   "all_gauged_corrections_costar_relative", "gauge_homotopies_costar_relative")),
    ("hodge", {"left_integers": [0, 0]},
     ("higher_singularity_nonzero", "DB_zero_cycle_detected",
      "fractional_map_coefficients_allowed", "ambient_integral_Chow_claim")),
    ("atomic", {}, ("dt_response_L2", "atom_inferred_from_diffuse_trace")),
    ("metric", {"s": "1"}, ("branch_speed_L2_in_delta", "uniform_inverse_at_collision")),
)


class Theory321DirectReceiverTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.modules, cls.packets = modules_and_packets()

    def test_six_literal_fixtures_return_scoped_receipts(self):
        for key, mod in self.modules.items():
            with self.subTest(receiver=key):
                result = mod.receive_packet(deepcopy(self.packets[key]))
                self.assertEqual(result["automatic_promotions"], 0)
                self.assertEqual(result["input"], self.packets[key])

    def test_top_level_literals_unknown_claims_and_sources_reject(self):
        for key, mod in self.modules.items():
            for value in (None, [], True, "fixture", 1, 1.0):
                with self.subTest(receiver=key, value=value), self.assertRaises(ValueError):
                    mod.receive_packet(value)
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
            # Atomic has no coefficient field: insertion must be unknown-field rejection.
            for field, value in (("coefficient", "F2"), ("receiver", "unbound-receiver")):
                p = deepcopy(self.packets[key]); p[field] = value
                with self.subTest(receiver=key, field=field), self.assertRaises(ValueError):
                    mod.receive_packet(p)
        self.assertNotIn("coefficient", self.packets["atomic"])

    def test_domain_and_scope_guards(self):
        for key, mod in self.modules.items():
            p = {**deepcopy(self.packets[key]), **DOMAIN_CHANGES[key]}
            with self.subTest(receiver=key), self.assertRaises(ValueError):
                mod.receive_packet(p)

    def test_booleans_canonical_parameters_and_bounds(self):
        changes = {
            "joint": [("parameter", True), ("parameter", "8/2"), ("parameter", 4),
                      ("saturate_parameter", 1), ("retain_all_components", 1)],
            "rdic": [("weight_exponent", True), ("weight_exponent", "2/2"),
                     ("weight_exponent", "0"), ("weight_amplitude", "0"),
                     ("spectral_request", {"kind": "reducing-P0-P1-harmonic-dirac",
                                           "scales": ["2", "3"], "mode_index": True}),
                     ("spectral_request", {"kind": "reducing-P0-P1-harmonic-dirac",
                                           "scales": ["2", "3"], "mode_index": "1000001"})],
            "fold": [("vertex_weights", [[True, "1", "1", "1"]]*3),
                     ("second_edge_weights", [["2/2", "1", "1", "1"]]*3),
                     ("second_vertex_weights", [["-1", "1", "1", "1"]]*3)],
            "hodge": [("left_integers", [True, 1]), ("right_integers", ["1", "0"]),
                      ("right_integers", [2**129, 0]), ("winding", True), ("winding", "1")],
            "atomic": [("rank", True), ("power", True), ("rank", 13), ("power", 0),
                       ("power", 5), ("atom_weight", True), ("atom_weight", "2/2"),
                       ("atom_weight", "0"), ("atom_weight", "101"), ("retain_operator", 1)],
            "metric": [("s", True), ("s", "2/2"), ("s", "2"), ("epsilon", True),
                       ("epsilon", "0"), ("epsilon", "9"), ("retain_branch", 1),
                       ("metric", [[True, "0", "0"], ["0", "1", "0"], ["0", "0", "1"]])],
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
                if isinstance(value, (list, dict)):
                    value.clear()
            p.clear()
            with self.subTest(receiver=key):
                self.assertEqual(mod.receive_packet(deepcopy(before)), expected)
                self.assertEqual(mod.fixture(), self.packets[key])

    def test_negative_analysis_flags_remain_separate(self):
        for key, changes, fields in ANALYSIS_CASES:
            result = self.modules[key].receive_packet({**deepcopy(self.packets[key]), **changes})
            for field in fields:
                with self.subTest(receiver=key, field=field):
                    self.assertIs(nested(result, field), False)
            if key == "hodge":
                self.assertIsNone(result["marked_lattice_index"])
                self.assertEqual(result["new_independent_native_Hodge_classes"], 0)
            if key == "metric":
                self.assertIsNone(result["metric_delta"])
                self.assertIsNone(result["delta_times_metric_delta"])
                self.assertEqual(result["signed_branch"], 0)
            if key == "rdic":
                self.assertIn("written", result["harmonic_spectral_certificate"]["all_mode_authority"])

    def test_atomic_base_generator_profile_does_not_relabel_selected_operator(self):
        p = {**self.packets["atomic"], "rank": 4, "power": 3, "operation": "jacobian"}
        result = self.modules["atomic"].receive_packet(p)
        self.assertEqual(result["cohomology_dimensions"], ["1", "1"])
        self.assertEqual(result["spectral_measure"], [[0, "1"], [16, "1/3"]])
        self.assertEqual(result["nilpotent_kernel_profile"], ["1/3", "2/3", "1", "4/3"])
        self.assertEqual(result["nilpotent_kernel_profile_operator"],
                         "powers of base generator J_r, not powers of the selected differential")


class Theory321CapacityAdapterTests(unittest.TestCase):
    def test_only_constructor_caps_and_own_source_pin_change(self):
        from theory261_search import SearchEngine as Old
        from theory321_search_capacity import SearchEngine as New
        old = textwrap.dedent(inspect.getsource(Old.__init__)).replace("<= 256", "<= 512")
        new = textwrap.dedent(inspect.getsource(New.__init__))
        new = new.replace("    paths.add(Path(__file__).resolve())\n", "")
        self.assertEqual(ast.dump(ast.parse(old)), ast.dump(ast.parse(new)))
        for name in ("_contract_digest", "_verify", "bind", "translate", "plan", "execute", "search"):
            self.assertIs(getattr(New, name), getattr(Old, name))

    def test_exact_512_capacity_and_513_rejection(self):
        from theory261_search import ObjectRegistry, PARENT_RULES, _interfaces
        from theory321_search_capacity import SearchEngine
        rules = [replace(native.RULES[0], name="capacity-rule-"+str(i))
                 for i in range(512-len(PARENT_RULES))]
        interfaces = [replace(native.INTERFACES[0], name="capacity-interface-"+str(i))
                      for i in range(512-len(_interfaces()))]
        engine = SearchEngine(ObjectRegistry([]), extra_rules=rules, extra_interfaces=interfaces)
        self.assertEqual((len(engine._rules), len(engine._interfaces)), (512, 512))
        self.assertIn("apoly/theory321_search_capacity.py", engine._pins)
        with self.assertRaisesRegex(GuardError, "bounded Rule extensions"):
            SearchEngine(ObjectRegistry([]), extra_rules=rules+[replace(rules[0], name="overflow-rule")])
        with self.assertRaisesRegex(GuardError, "bounded InterfaceSpec extensions"):
            SearchEngine(ObjectRegistry([]), extra_interfaces=interfaces+[replace(interfaces[0], name="overflow-interface")])

    def test_capacity_extension_does_not_allow_duplicate_or_invalid_declarations(self):
        from theory261_search import ObjectRegistry
        from theory321_search_capacity import SearchEngine
        for field, values, reason in (
                ("extra_rules", [native.RULES[0], native.RULES[0]], "shadow receiver rules"),
                ("extra_interfaces", [native.INTERFACES[0], native.INTERFACES[0]], "shadow interfaces"),
                ("extra_rules", [replace(native.RULES[0], inputs=(True,))], "typed receiver signature"),
                ("extra_interfaces", [replace(native.INTERFACES[0], input_types=(True,))], "interface input signature"),
                ("extra_interfaces", [replace(native.INTERFACES[0], templates=())], "template alternatives")):
            with self.subTest(field=field, reason=reason), self.assertRaisesRegex(GuardError, reason):
                SearchEngine(ObjectRegistry([]), **{field: values})
        with self.assertRaisesRegex(GuardError, "conflicting source pin"):
            SearchEngine(ObjectRegistry([]), pins={"apoly/theory321_search_capacity.py": "0"*64})


class Theory321FrozenRuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if services.DEPENDENCY_SHA == "PENDING":
            raise unittest.SkipTest("Theory321 runtime closure pending: direct module tests only")
        services.verify()
        cls.manifest = json.loads((services.ROOT/services.DEPENDENCY_PATH).read_text())
        cls.modules, cls.packets = modules_and_packets()
        cls.old, cls.current = previous.engine([]), native.engine([])

    def test_exact_six_declarations_and_unchanged_inheritance(self):
        self.assertEqual(tuple((n, i, o) for n, i, o, _ in native.SPECS), tuple(r[:3] for r in EXPECTED))
        self.assertEqual((len(native.RULES), len(native.INTERFACES)), (6, 6))
        self.assertEqual((len(self.old._rules), len(self.old._interfaces)), (243, 255))
        self.assertEqual((len(self.current._rules), len(self.current._interfaces)), (249, 261))
        for name, rule in self.old._rules.items():
            self.assertEqual(self.current._rules[name], rule)
        for name, spec in self.old._interfaces.items():
            self.assertEqual(self.current._interfaces[name], spec)
        self.assertEqual(set(self.current._rules)-set(self.old._rules), {r[0] for r in EXPECTED})
        self.assertEqual(set(self.current._interfaces)-set(self.old._interfaces), {r[0] for r in EXPECTED})
        self.assertEqual(self.current.registry.raw_types, self.old.registry.raw_types | {r[1] for r in EXPECTED})

    def test_disabled_delta_retains_all_previous_receivers_and_pins(self):
        disabled = native.engine([], include_new=False)
        self.assertEqual(list(disabled._rules.items()), list(self.old._rules.items()))
        self.assertEqual(list(disabled._interfaces.items()), list(self.old._interfaces.items()))
        self.assertEqual(disabled.registry.raw_types, self.old.registry.raw_types)
        for path, expected in self.old._pins.items():
            self.assertEqual(disabled._pins[path], expected)
            self.assertEqual(self.current._pins[path], expected)

    def test_closure_pins_receivers_proofs_atomic_v2_and_no_duplicate_paths(self):
        pins = {row["path"]: row["sha256"] for row in self.manifest["pins"]}
        self.assertEqual(len(pins), len(self.manifest["pins"]))
        for row in EXPECTED:
            for path in ("apoly/theory321_"+row[3]+".py", "theory321-"+row[3]+".md",
                         "theory321-"+row[3]+".json"):
                self.assertIn(path, pins)
                self.assertEqual(self.current._pins[path], pins[path])
        self.assertIn("theory321-atomic-v2.json", pins)
        for path in ("apoly/theory321_runtime.py", "apoly/theory321_search_capacity.py"):
            self.assertIn(path, pins)
        for path in (services.DEPENDENCY_PATH, "apoly/theory321_services.py", "apoly/theory321_interfaces.py"):
            self.assertIn(path, self.current._pins)
        inherited = json.loads((services.ROOT/"theory320-runtime-dependencies.json").read_text())
        for row in inherited["pins"]:
            self.assertEqual(pins[row["path"]], row["sha256"])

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
            for change in ({"forged_result": True}, {"coefficient": "F2"}, DOMAIN_CHANGES[row[3]]):
                p = {**deepcopy(self.packets[row[3]]), **change}
                with self.subTest(interface=row[0], change=change):
                    with self.assertRaises(ValueError): getattr(services, row[3])(p)
                    result, _, _ = execute(native.engine([given(row, p)]), row)
                    self.assertEqual(result["status"], "no-certificate")
                    self.assertIsNone(result["result"])
                    self.assertEqual(result["events"][0]["result"]["status"], "rejected")
            p = deepcopy(self.packets[row[3]]); del p["receiver"]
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
        for row in EXPECTED:
            with patch("theory321_"+row[3]+".receive_packet", side_effect=AssertionError("native parser reached")) as parser:
                for value in hostiles:
                    with self.subTest(receiver=row[3]), self.assertRaises(ValueError):
                        getattr(services, row[3])(value)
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
        repeated = runner.execute(plan, goal=goal, reviewer="Theory321 independent runtime review",
                                  evidence="literal analysis only; written proofs have separate authority",
                                  checker_budget=1)
        self.assertEqual(repeated, expected)

    def test_warm_success_does_not_bypass_changed_receiver_or_inherited_leaf(self):
        services.fold(deepcopy(self.packets["fold"]))
        actual_hash = services.file_sha
        targets = ["apoly/theory321_"+r[3]+".py" for r in EXPECTED]
        targets += ["theory321-atomic-v2.json", "theory320-runtime-dependencies.json",
                    "apoly/theory321_runtime.py", "apoly/theory321_search_capacity.py",
                    self.manifest["pins"][0]["path"]]
        for relative in targets:
            target = services.ROOT/relative
            def changed(path): return "0"*64 if path == target else actual_hash(path)
            with self.subTest(path=relative), patch.object(services, "file_sha", side_effect=changed):
                with patch("theory321_fold.receive_packet", side_effect=AssertionError("parser reached")) as parser:
                    with self.assertRaisesRegex(ValueError, "changed runtime dependency"):
                        services.fold(deepcopy(self.packets["fold"]))
                    parser.assert_not_called()
        services.verify()

    def test_manifest_bytes_and_pending_authority_fail_before_cached_fold(self):
        packet = deepcopy(self.packets["fold"]); services.fold(packet)
        path, real_read = services.ROOT/services.DEPENDENCY_PATH, Path.read_bytes
        def changed_read(value):
            raw = real_read(value)
            return raw+b" " if value == path else raw
        with patch.object(Path, "read_bytes", autospec=True, side_effect=changed_read):
            with self.assertRaisesRegex(ValueError, "unreviewed Theory321 runtime closure"): services.fold(packet)
        with patch.object(services, "DEPENDENCY_SHA", "PENDING"):
            with self.assertRaisesRegex(ValueError, "unreviewed Theory321 runtime closure"): services.fold(packet)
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
