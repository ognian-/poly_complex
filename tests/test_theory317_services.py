"""Real frozen closure, nine literal receivers and negative-analysis boundaries."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apoly'))
import theory317_services as services
from theory317_interfaces import SPECS, engine
from theory317_probe import fixtures, hostiles, negative_fixtures
from theory303_probe import example_payloads


class Theory317ServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        services.verify()  # Production closure, never a mocked successful check.
        cls.rows = fixtures()
        cls.functions = {name: fn for name, _, _, fn in SPECS}
        cls.by_name = {row[1]: row for row in cls.rows}

    def test_closure_is_rehashed_after_warm_success(self):
        packet = self.by_name['iterated-integral-minimum'][4]
        services.metric(packet)
        with patch.object(services, 'DEPENDENCY_SHA', 'PENDING'):
            with self.assertRaises(ValueError): services.metric(packet)
        with patch.object(services, 'file_sha', return_value='0'*64):
            with self.assertRaises(ValueError): services.metric(packet)
        services.verify()

    def test_nine_actual_literal_services_and_mutable_isolation(self):
        self.assertEqual(len(self.rows), 9)
        for row in self.rows:
            with self.subTest(service=row[1]):
                packet = deepcopy(row[4]); before = deepcopy(packet)
                first = self.functions[row[1]](packet)
                expected = deepcopy(first)
                self.assertEqual(packet, before)
                self.assertEqual(first.get('automatic_promotions'), 0)
                first.clear(); packet.clear()
                self.assertEqual(self.functions[row[1]](deepcopy(row[4])), expected)

    def test_eighteen_domain_and_source_cast_rejections(self):
        cases = hostiles(self.rows)
        self.assertEqual(len(cases), 18)
        for row, kind, packet in cases:
            with self.subTest(service=row[1], hostile=kind):
                with self.assertRaises(ValueError): self.functions[row[1]](packet)

    def test_global_literal_guard_runs_before_native_parser(self):
        for value in (1.0, (1, 2), {'bad': object()}, {'big': 'x'*4097},
                      {'big': 2**513}, {'array': [0]*5001}, {1: 'bad-key'}):
            with self.assertRaises(ValueError): services.literal(value)
        deep = 0
        for _ in range(26): deep = [deep]
        with self.assertRaises(ValueError): services.literal(deep)
        with patch('theory317_metric.receive_packet', side_effect=AssertionError('parser reached')):
            with self.assertRaises(ValueError): services.metric({'bad': (1, 2)})

    def test_constructed_analysis_retains_negative_flags(self):
        for row, label, packet, field, expected in negative_fixtures(self.rows):
            with self.subTest(negative=label):
                self.assertIs(self.functions[row[1]](packet)[field], expected)
        transfer = services.transfer(self.by_name['geometric-filtered-comparison'][4])
        self.assertFalse(transfer['strict_real_filtered_map_exists'])
        hom = services.hom(self.by_name['singular-hom-comparison'][4])
        self.assertFalse(hom['strict_inverse_exists'])
        self.assertFalse(hom['higher_arity_claimed'])
        self.assertFalse(hom['same_as_native_ST_receiver'])
        geometry = services.geometry(self.by_name['transverse-three-graph-chains'][4])
        self.assertFalse(geometry['nested_exact_cochain_pullback_comparison_exists'])
        corner = services.corner(self.by_name['noncentral-corner-correspondence'][4])
        self.assertFalse(corner['same_object_product_on_pM_supplied'])
        charts = services.charts(self.by_name['complex-projective-chart-transport'][4])
        self.assertFalse(charts['law_bundle']['same_fixed_law_glues'])

    def test_complete_inheritance_without_original_recursive_rebuild(self):
        from theory317_runtime import engine as inherited_engine
        inherited = inherited_engine([])
        disabled = engine([], include_new=False)
        current = engine([])
        self.assertEqual(list(disabled._rules.items()), list(inherited._rules.items()))
        self.assertEqual(list(disabled._interfaces.items()), list(inherited._interfaces.items()))
        self.assertEqual(disabled.registry.raw_types, inherited.registry.raw_types)
        self.assertEqual((len(current._rules), len(current._interfaces)), (221, 233))
        self.assertEqual(set(current._rules) - set(inherited._rules), {r[0] for r in SPECS})
        self.assertEqual(set(current._interfaces) - set(inherited._interfaces), {r[0] for r in SPECS})
        for _, ins, out, _ in SPECS:
            self.assertIn(ins, current.registry.raw_types)
            self.assertNotIn(out, current.registry.raw_types)

    def test_typed_execution_explicit_goal_and_budget_boundary(self):
        row = self.by_name['iterated-integral-minimum']
        given, request, goal = example_payloads(row)
        native = engine(given)
        self.assertEqual(native.translate(request)['goal'], goal)
        plan = native.plan(goal)
        args = dict(goal=goal, reviewer='Theory317 independent test', evidence='literal exact guard', checker_budget=1)
        result = native.execute(plan, **args)
        self.assertEqual(result['status'], 'constructed')
        self.assertEqual(native.execute(plan, **{**args, 'checker_budget': 0})['status'], 'budget-stop')
        changed = deepcopy(goal); changed['output_type'] = 'NativeWeightSpectralFamily'
        with self.assertRaises(ValueError): native.execute(plan, **{**args, 'goal': changed})
        given[0]['value']['boundary'] = 999
        self.assertEqual(native.execute(plan, **args), result)

    def test_facade_preserves_316_config_and_lazy_source(self):
        from theory316_live_search_current import CURRENT as PREVIOUS
        from theory317_live_search_current import AtlasObjectBoundSearch
        row = self.by_name['iterated-integral-minimum']
        given, _, _ = example_payloads(row)
        search = AtlasObjectBoundSearch(given=given, use_catalogue=False, config=PREVIOUS)
        try:
            self.assertIsNone(search._eager)
            self.assertEqual(len(search.native._rules), 221)
            self.assertEqual(search.config, PREVIOUS)
            search.config['atlas'] = 'unreviewed-atlas'
            self.assertNotEqual(search.config, PREVIOUS)
        finally:
            search.close()


if __name__ == '__main__': unittest.main()
