"""Independent T294 service and flat-facade preservation/security controls.

Uses T293 configured data deliberately, before T294 publication.  It does
not reconstruct every historical engine or materialize source text indexes.
"""
from copy import deepcopy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'apoly'))
import theory294_native as n
import theory294_live_search_current as live
from theory293_live_search_current import CURRENT as OLD_CONFIG
import theory261_live_search as issuance
from theory261_search import ObjectRegistry


HODGE_DEPENDENCIES = (
    'apoly/theory293_hodge.py', 'apoly/theory291_hodge_cycles.py',
    'apoly/theory290_hodge_gm.py', 'apoly/theory291_hodge.py')


def inverse_fixture():
    value = {'carrier': 'Fermat-octic-T0-e-Hodge4', 'coefficient': 'Q',
             'calibration': 'Theory293-actual-Betti-residue-comparison',
             'rows': [[0, 0, 0, 0] for _ in range(24)]}
    for row in (6, 14):
        value['rows'][row] = [0, 0, 512, 0]
    for row in (9, 17):
        value['rows'][row] = [0, 0, -1024, 0]
    return value


class LiteralReceivers(unittest.TestCase):
    def test_lexical_cost_guard_precedes_fraction_parsing(self):
        for value in ('1e999999999999999', '9'*25, '__import__("os")', True, 0.0):
            with patch.object(n, 'rational', side_effect=AssertionError('parser should not run')) as parser:
                with self.assertRaises(ValueError):
                    n.bounded_rational(value)
                parser.assert_not_called()
        self.assertEqual(str(n.bounded_rational('-2/3')), '-2/3')

    def test_actual_inverse_and_external_authority_boundary(self):
        result = n.inverse_cycle(inverse_fixture())
        self.assertEqual(result['coefficients_A_B_C_D'], ['1', '0', '0', '0'])
        self.assertFalse(result['arbitrary_external_column_calibration_verified'])
        self.assertFalse(result['integrality_claim'])
        self.assertFalse(result['effectivity_claim'])

    def test_inverse_literal_hostiles(self):
        for bad in (True, 0.0, '__import__("os")', '1/0', 1000001):
            value = inverse_fixture()
            value['rows'][0][0] = bad
            with self.assertRaises(ValueError):
                n.inverse_cycle(value)
        value = inverse_fixture()
        value['calibration'] = 'rational-polynomial-is-Betti'
        with self.assertRaises(ValueError):
            n.inverse_cycle(value)

    def test_spectral_leakage_not_native_filling(self):
        value = {'operator': [[2, 1], [1, 2]], 'inclusion': [[1], [0]],
                 'receiver': [[2]], 'coefficient': 'Q'}
        result = n.spectral_fold(value)
        self.assertFalse(result['exact_heat_intertwining'])
        self.assertFalse(result['native_filler_inferred'])
        for bad in (True, 0.0, '__import__("os")', '1/0', 1001):
            hostile = deepcopy(value)
            hostile['operator'][0][0] = bad
            with self.assertRaises(ValueError):
                n.spectral_fold(hostile)

    def test_intermediate_certificates_cannot_be_registered_raw(self):
        with self.assertRaises(ValueError):
            ObjectRegistry([{'id': 'fake', 'type': 'CalibratedCycleInverseCertificate',
                             'value': {'automatic_promotions': 0}}],
                           extra_raw_types={r.inputs[0] for r in n.RULES})

    def test_wrapped_cochain_and_heat_lexical_guards(self):
        with self.assertRaises(ValueError):
            n.comparison_five({'dimension': 1, 'direction': 'whitney-to-aw',
                'inputs': [{'degree': 1, 'values': ['1e999999999999999']}]*5})
        with self.assertRaises(ValueError):
            n.product_heat({'shape_a': '1e999999999999999', 'shape_b': '1',
                'power_a': '1', 'power_b': '1', 'coefficient': 'Q',
                'receiver': 'independent-gamma-product-positive-trace'})


class FlatFacade(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.period = {'block': 1, 'order': 3,
                      'receiver': 'octic-marked-local-projective-period', 'coefficient': 'Q'}
        cls.instance = live.AtlasObjectBoundSearch(given=[{'id': 'period',
            'type': 'OcticProjectivePeriodInput', 'value': cls.period}],
            use_catalogue=False, config=OLD_CONFIG)

    @classmethod
    def tearDownClass(cls):
        cls.instance.close()

    def test_package_qualified_dependency_pins(self):
        for path in HODGE_DEPENDENCIES:
            self.assertIn(path, self.instance.native._pins)
            self.assertIn(path, self.instance._pins)
            self.assertEqual(self.instance._pins[path], n.file_sha(ROOT/path))

    def test_preserved_instance_state_and_old_declarations(self):
        self.assertTrue({'config', '_eager', '_closed', 'native', 'reading', '_pins',
                         '_wrapper_pin', '_issued'} <= set(vars(self.instance)))
        rules, interfaces, raw = n.inherited_declarations()
        for rule in rules:
            self.assertEqual(self.instance.native._rules[rule.name], rule)
        for interface in interfaces:
            self.assertEqual(self.instance.native._interfaces[interface.name], interface)
        self.assertTrue(set(raw) <= self.instance.native.registry.raw_types)
        self.assertFalse(self.instance.source_materialized)

    def test_invalid_reading_rejected_before_materialization(self):
        for question, scope, limit, polarity in (
                ('', 'unknown', 4, None), ('period', [], 4, None),
                ('period', 'unknown', True, None), ('period', 'unknown', 4, {})):
            with self.assertRaises(ValueError):
                self.instance.source_proposals(question, scope, limit, polarity)
        self.assertFalse(self.instance.source_materialized)

    def test_supplied_goal_execution_and_envelope_tampering(self):
        request = {'interface': 'octic-projective-period-exact', 'inputs': ['period']}
        envelope = self.instance.propose(request, include_source=False)
        self.assertFalse(self.instance.source_materialized)
        goal = deepcopy(envelope['translation']['goal'])
        execution = self.instance.run(envelope, goal=goal, reviewer='independent-test',
                                     evidence='literal normalized period fixture', checker_budget=1)
        self.assertEqual(execution['status'], 'constructed')
        self.assertEqual(execution['checker_calls'], 1)
        tampered = deepcopy(envelope)
        tampered['automatic_promotions'] = 1
        with self.assertRaises(ValueError):
            self.instance.run(tampered, goal=goal, reviewer='independent-test', evidence='tampered')
        wrong_goal = deepcopy(goal)
        wrong_goal['output_type'] = 'CalibratedCycleInverseCertificate'
        with self.assertRaises(ValueError):
            self.instance.run(envelope, goal=wrong_goal, reviewer='independent-test', evidence='wrong goal')

    def test_dependency_mutation_invalidates_native_and_live(self):
        target = ROOT/HODGE_DEPENDENCIES[0]
        read = Path.read_bytes
        def changed(path):
            original = read(path)
            return original+b'\n# simulated changed dependency\n' if path == target else original
        # Mock read-only byte access; no source or user data is changed.
        with patch.object(Path, 'read_bytes', changed):
            with self.assertRaises(ValueError):
                self.instance.native._verify()
        original_sha = issuance.file_sha
        def altered_digest(path):
            return '0'*64 if path == target else original_sha(path)
        with patch.object(issuance, 'file_sha', altered_digest):
            with self.assertRaises(ValueError):
                self.instance.verify()
        self.instance.verify()


if __name__ == '__main__':
    unittest.main(verbosity=2)
