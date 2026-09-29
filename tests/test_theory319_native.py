"""Independent audit of the real Theory319 native runtime boundary.

No positive closure verification is mocked. Negative dependency tests alter
hash/read results in memory only; mathematical evidence is never changed.
Run in the repository's audited Sage-enabled Python environment after the
production dependency closure is frozen. Pending authority must fail.
"""
from copy import deepcopy
import importlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory319_services as services
import theory319_interfaces as native
import theory318_interfaces as previous
from theory258_constructors import GuardError
from theory261_search import digest
from theory269_live_search import catalogue


EXPECTED = (
    ("weighted-stratified-totalization", "StratifiedModuleInput", "NativeStratifiedModuleAnalysis", "rdic"),
    ("period-retaining-cochain-fold", "ParallelPeriodFoldInput", "NativePeriodRetainingFold", "fold"),
    ("supported-triple-Thom-comparison", "SupportedTripleInput", "NativeSupportedTripleComparison", "geometry"),
    ("changed-isogeny-cycle-transport", "ChangedIsogenyInput", "NativeChangedIsogenyTransport", "hodge"),
    ("commutative-higher-projection", "CommutativeProjectionInput", "NativeCommutativeHigherProjection", "transfer"),
    ("rank-changing-metric-repair", "RankChangingMetricInput", "NativeRankChangingMetric", "metric"),
    ("hyperkahler-Dolbeault-obstruction", "HyperkahlerDolbeaultInput", "NativeHyperkahlerDolbeault", "hyperkahler"),
    ("Chern-support-normalization", "ChernSupportInput", "NativeChernSupportCheck", "producer"),
)


def given_record(row, value, object_id="input"):
    return {"id": object_id, "type": row[1], "value": deepcopy(value)}


def execute(runner, row, object_id="input", budget=1):
    translated = runner.translate({"interface": row[0], "inputs": [object_id]})
    if translated["status"] != "bound":
        raise AssertionError("declared native request did not bind: " + repr(translated))
    goal = translated["goal"]
    plan = runner.plan(goal)
    result = runner.execute(plan, goal=goal, reviewer="Theory319 independent native audit",
                            evidence="explicit literal receiver input", checker_budget=budget)
    return result, goal, plan


def nested(result, field):
    for key in field.split("."):
        result = result[key]
    return result


class Theory319NativeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        services.verify()
        cls.manifest = json.loads((services.ROOT / services.DEPENDENCY_PATH).read_text())
        cls.rows = EXPECTED
        cls.packets = {row[3]: importlib.import_module("theory319_" + row[3]).fixture()
                       for row in cls.rows}
        cls.old, cls.current = previous.engine([]), native.engine([])

    def test_exact_eight_declarations_and_complete_inheritance(self):
        self.assertEqual(tuple((n, i, o) for n, i, o, _ in native.SPECS),
                         tuple(row[:3] for row in self.rows))
        self.assertEqual((len(native.RULES), len(native.INTERFACES)), (8, 8))
        self.assertEqual((len(self.old._rules), len(self.old._interfaces)), (229, 241))
        self.assertEqual((len(self.current._rules), len(self.current._interfaces)), (237, 249))
        self.assertEqual(list(self.current._rules)[:229], list(self.old._rules))
        self.assertEqual(list(self.current._interfaces)[:241], list(self.old._interfaces))
        for name, rule in self.old._rules.items():
            self.assertEqual(self.current._rules[name], rule)
        for name, spec in self.old._interfaces.items():
            self.assertEqual(self.current._interfaces[name], spec)
        self.assertEqual(set(self.current._rules)-set(self.old._rules), {r[0] for r in self.rows})
        self.assertEqual(set(self.current._interfaces)-set(self.old._interfaces), {r[0] for r in self.rows})
        self.assertEqual(self.current.registry.raw_types,
                         self.old.registry.raw_types | frozenset(r[1] for r in self.rows))
        for row in self.rows:
            self.assertIn(row[1], self.current.registry.raw_types)
            self.assertNotIn(row[2], self.current.registry.raw_types)

    def test_disabled_delta_is_exactly_theory318(self):
        disabled = native.engine([], include_new=False)
        self.assertEqual(list(disabled._rules.items()), list(self.old._rules.items()))
        self.assertEqual(list(disabled._interfaces.items()), list(self.old._interfaces.items()))
        self.assertEqual(disabled.registry.raw_types, self.old.registry.raw_types)
        for path, expected in self.old._pins.items():
            self.assertEqual(disabled._pins[path], expected)
            self.assertEqual(self.current._pins[path], expected)

    def test_catalogue54_is_inherited_without_fabricated_native_examples(self):
        supplied = catalogue()
        self.assertEqual(len(supplied), 54)
        before = deepcopy(supplied)
        old = previous.engine(supplied)
        current = native.engine(supplied)
        self.assertEqual(current.registry.snapshot()["objects"], old.registry.snapshot()["objects"])
        self.assertEqual(len(current.registry.snapshot()["objects"]), 54)
        self.assertFalse(set(row[1] for row in self.rows) & {item["type"] for item in supplied})
        supplied[0]["value"] = {"caller_mutated": True}
        self.assertEqual(catalogue(), before)
        self.assertEqual(current.registry.get(before[0]["id"])["value"], before[0]["value"])

    def test_production_closure_pins_all_eight_and_inherited_tensor(self):
        pinned = {row["path"]: row["sha256"] for row in self.manifest["pins"]}
        self.assertEqual(len(pinned), len(self.manifest["pins"]))
        for row in self.rows:
            path = "apoly/theory319_" + row[3] + ".py"
            self.assertIn(path, pinned)
            self.assertEqual(self.current._pins[path], pinned[path])
        self.assertIn("theory315-rdic-v5.json", pinned)
        for path in (services.DEPENDENCY_PATH, "apoly/theory319_services.py", "apoly/theory319_interfaces.py"):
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
                self.assertEqual(result["input"], before)
                result["input"].clear()
                packet.clear()
                self.assertEqual(fn(deepcopy(before)), expected)
                self.assertEqual(self.packets[row[3]], before)

    def test_all_eight_typed_interfaces_execute(self):
        runner = native.engine([given_record(row, self.packets[row[3]], row[3]) for row in self.rows])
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

    def test_malformed_fixtures_reject_as_services_and_typed_outputs(self):
        changes = {"rdic": {"weight_exponent": True},
                   "fold": {"edge_weights": ["0", "2"]},
                   "geometry": {"multiplicity": True},
                   "hodge": {"changed_sides": "neither"},
                   "transfer": {"p2_scale": True}, "metric": {"epsilon": True},
                   "hyperkahler": {"U": [[True, "1"], ["0", "0"]]},
                   "producer": {"dimension": True}}
        records = []
        for row in self.rows:
            packet = {**deepcopy(self.packets[row[3]]), **changes[row[3]]}
            with self.subTest(service=row[0]), self.assertRaises(ValueError):
                getattr(services, row[3])(packet)
            records.append(given_record(row, packet, row[3]))
        runner = native.engine(records)
        for row in self.rows:
            with self.subTest(interface=row[0]):
                result, _, _ = execute(runner, row, row[3])
                self.assertEqual(result["status"], "no-certificate")
                self.assertIsNone(result["result"])
                self.assertEqual(result["events"][0]["result"]["status"], "rejected")

    def test_new_outputs_cannot_be_uploaded_as_raw_certificates(self):
        for row in self.rows:
            with self.subTest(output=row[2]), self.assertRaisesRegex(GuardError, "raw input sort not registered"):
                native.engine([{"id": "forged", "type": row[2], "value": {"certificate": True}}])
        record = given_record(self.rows[-1], self.packets["producer"])
        record["digest"] = "0"*64
        with self.assertRaisesRegex(GuardError, "stale supplied payload digest"):
            native.engine([record])

    def test_literal_envelope_precedes_native_parser(self):
        hostiles = [1.0, (1, 2), {"x": object()}, {1: "non-string-key"},
                    {"x": "a"*4097}, {"x": 2**513}, {"x": [0]*5001}]
        deeply_nested = 0
        for _ in range(26):
            deeply_nested = [deeply_nested]
        hostiles.append(deeply_nested)
        with patch("theory319_producer.receive_packet", side_effect=AssertionError("native parser reached")) as parser:
            for value in hostiles:
                with self.subTest(value_type=type(value).__name__), self.assertRaises(ValueError):
                    services.producer(value)
            parser.assert_not_called()

    def test_negative_analysis_flags_survive_constructed_envelopes(self):
        cases = [
            ("rdic", {}, ("image_closed", "support_test_cycle_L2_primitive_exists", "degree1_determinant_class",
                           "parallelism.total_operator_right_A_linear", "parallelism.total_cohomology_or_spectral_gap_computed")),
            ("fold", {}, ("ordinary_associativity_claimed",)),
            ("geometry", {}, ("all_unrestricted_caps_commute", "arbitrary_PL_to_Chow", "full_geometric_higher_comparison",
                               "nonproduct_algebraic_threefold_claimed")),
            ("hodge", {}, ("c_to_ic_is_B_field_automorphism", "Chow_two_channel_reduction_asserted",
                            "requested_class_representable_over_B", "integral_saturation_asserted")),
            ("transfer", {"p2_scale": "0"}, ("C_infinity_morphism", "geometric_filtered_homotopy_executed", "full_W_F_DB_comparison")),
            ("metric", {"epsilon": "0", "point": ["1", "0", "9/8"]},
             ("zero_energy_reconstructs_marked_stop", "point_is_marked_stop", "repair.uniform_inverse_near_zero")),
            ("hyperkahler", {"V": [["0", "0"], ["1", "0"]]},
             ("integrable_constant_Dolbeault_operator", "leading_tangent_has_second_order_extension",
              "new_Hodge_class_produced", "all_twistor_fibres_claimed_projective")),
            ("producer", {"dimension": 2}, ("dimension_inequality_for_unique_Chow_extension",
                                             "actual_geometric_producer_supplied", "cycle_constructed_by_this_service")),
        ]
        rows = {row[3]: row for row in self.rows}
        runner = native.engine([given_record(rows[suffix], {**deepcopy(self.packets[suffix]), **changed}, suffix)
                                for suffix, changed, _ in cases])
        for suffix, _, fields in cases:
            result, _, _ = execute(runner, rows[suffix], suffix)
            self.assertEqual(result["status"], "constructed")
            for field in fields:
                with self.subTest(service=suffix, field=field):
                    self.assertIs(nested(result["result"], field), False)

    def test_every_dependency_is_rehashed_after_warm_success(self):
        packet = deepcopy(self.packets["producer"])
        services.producer(packet)
        expected = [services.ROOT/row["path"] for row in self.manifest["pins"]]
        actual_hash = services.file_sha
        for _ in range(2):
            with patch.object(services, "file_sha", wraps=actual_hash) as traced:
                services.producer(packet)
            self.assertEqual([call.args[0] for call in traced.call_args_list], expected)

    def test_warm_fold_cache_cannot_hide_changed_inherited_tensor(self):
        import theory318_corner as corner
        packet = deepcopy(self.packets["fold"])
        services.fold(packet)
        self.assertEqual(corner.tensor_table.cache_info().currsize, 1)
        actual_hash, target = services.file_sha, services.ROOT/"theory315-rdic-v5.json"
        def changed(path):
            return "0"*64 if path == target else actual_hash(path)
        with patch.object(services, "file_sha", side_effect=changed):
            with patch("theory319_fold.corner_receive", side_effect=AssertionError("native parser reached")) as parser:
                with self.assertRaisesRegex(ValueError, "changed runtime dependency: theory315-rdic-v5.json"):
                    services.fold(packet)
                parser.assert_not_called()
        services.fold(packet)

    def test_changed_last_dependency_rejects_before_native_parser(self):
        packet = deepcopy(self.packets["producer"])
        services.producer(packet)
        target = services.ROOT/self.manifest["pins"][-1]["path"]
        actual_hash = services.file_sha
        def changed(path):
            return "0"*64 if path == target else actual_hash(path)
        with patch.object(services, "file_sha", side_effect=changed):
            with patch("theory319_producer.receive_packet", side_effect=AssertionError("native parser reached")) as parser:
                with self.assertRaisesRegex(ValueError, "changed runtime dependency"):
                    services.producer(packet)
                parser.assert_not_called()
        services.verify()

    def test_changed_manifest_bytes_and_pending_authority_reject(self):
        packet = deepcopy(self.packets["producer"])
        services.producer(packet)
        path, real_read = services.ROOT/services.DEPENDENCY_PATH, Path.read_bytes
        def changed_read(value):
            raw = real_read(value)
            return raw+b" " if value == path else raw
        with patch.object(Path, "read_bytes", autospec=True, side_effect=changed_read):
            with self.assertRaisesRegex(ValueError, "unreviewed Theory319 runtime closure"):
                services.producer(packet)
        with patch.object(services, "DEPENDENCY_SHA", "PENDING"):
            with self.assertRaisesRegex(ValueError, "unreviewed Theory319 runtime closure"):
                services.producer(packet)
        services.verify()

    def test_zero_checker_budget_and_separately_bound_goal(self):
        row = self.rows[-1]
        runner = native.engine([given_record(row, self.packets["producer"])])
        stopped, goal, plan = execute(runner, row, budget=0)
        self.assertEqual(stopped["status"], "budget-stop")
        self.assertEqual(stopped["checker_calls"], 0)
        altered = deepcopy(goal)
        altered["output_type"] = self.rows[0][2]
        with self.assertRaisesRegex(GuardError, "separately requested goal"):
            runner.execute(plan, goal=altered, reviewer="independent audit", evidence="hostile", checker_budget=1)
        forged = deepcopy(plan)
        forged["candidates"][0]["steps"][0]["rule"] = self.rows[0][0]
        forged["digest"] = digest({k: v for k, v in forged.items() if k != "digest"})
        with self.assertRaisesRegex(GuardError, "current object-bound derivation"):
            runner.execute(forged, goal=goal, reviewer="independent audit", evidence="hostile", checker_budget=1)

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
        repeated = runner.execute(plan, goal=goal, reviewer="Theory319 independent native audit",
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
