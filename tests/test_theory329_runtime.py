"""Focused public bindings/defaults; do not replay historical mathematics.

The real twelve CLI executions are separately captured by the campaign runner.
These tests check the six changed supplied bindings and their authority guards,
not a second execution of the historic atlas or additional mathematical claims.
"""
from copy import deepcopy
import importlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'apoly'))
from theory257_adjudication import ROOT
from theory329_interfaces import SPECS, RULES, INTERFACES, RAW_TYPES
import theory329_services as services


EXPECTED = (
    ('nonlinear-scroll-producer', 'NonlinearScrollInput', 'NativeScrollProducerSpan'),
    ('proper-section-trace', 'ProperSectionTraceInput', 'NativeWork2SectionTrace'),
    ('marked-chain-cap-push', 'MarkedChainCapInput', 'NativeMarkedCapChain'),
    ('regulator-higher-comparison', 'RegulatorHigherInput', 'NativeRegulatorHigherComparison'),
    ('patch-supported-Green', 'PatchSupportedGreenInput', 'NativePatchRangeGreen'),
    ('completion-fracture-cone', 'CompletionFractureInput', 'NativeCompletionFractureCone'),
)
RECEIVERS = {
    'scroll': ('theory329_scroll', 'receive_packet'),
    'work2': ('theory329_work2', 'receive_packet'),
    'marked': ('theory329_work2', 'receive_packet'),
    'hodge': ('theory329_hodge', 'analysis'),
    'metric': ('theory329_metric', 'receive_packet'),
    'completion': ('theory329_completion', 'receive_packet'),
}


def supplied(name, raw_sort):
    path = ROOT/f'search-examples/t329-{name}-inputs.json'
    objects = json.loads(path.read_text())
    if len(objects) != 1 or objects[0]['type'] != raw_sort:
        raise ValueError('reviewed one-input public example changed: '+name)
    return objects[0]['value']


class Theory329PublicBindings(unittest.TestCase):
    def test_exact_public_names_and_sorts(self):
        self.assertEqual(tuple(tuple(row[:3]) for row in SPECS), EXPECTED)
        self.assertEqual(RAW_TYPES, frozenset(row[1] for row in EXPECTED))

    def test_one_step_rule_and_interface_bindings(self):
        self.assertEqual(len(RULES), len(EXPECTED))
        self.assertEqual(len(INTERFACES), len(EXPECTED))
        for (name, raw_sort, output), rule, interface in zip(EXPECTED, RULES, INTERFACES):
            with self.subTest(interface=name):
                self.assertEqual((rule.name, rule.inputs, rule.output), (name, (raw_sort,), output))
                self.assertEqual((interface.name, interface.input_types, interface.output_type),
                                 (name, (raw_sort,), output))
                self.assertEqual(interface.templates, ({'rule': name, 'inputs': [{'slot': 0}]},))

    def test_six_default_services_preserve_direct_receiver_results(self):
        for name, raw_sort, _, service in SPECS:
            with self.subTest(interface=name):
                packet = supplied(name, raw_sort)
                module, operation = RECEIVERS[service.__name__]
                direct = getattr(importlib.import_module(module), operation)
                self.assertEqual(service(packet), direct(deepcopy(packet)))

    def test_supplied_payload_isolation(self):
        for name, raw_sort, _, service in SPECS:
            with self.subTest(interface=name):
                packet = supplied(name, raw_sort)
                before = deepcopy(packet)
                result = service(packet)
                self.assertEqual(packet, before)
                result['automatic_promotions'] = 1
                self.assertEqual(service(packet)['automatic_promotions'], 0)
                self.assertEqual(packet, before)

    def test_literal_theorem_promotion_rejected(self):
        for name, raw_sort, _, service in SPECS:
            with self.subTest(interface=name):
                packet = supplied(name, raw_sort)
                with self.assertRaises(ValueError):
                    service({**packet, 'promote_to_global_theorem': True})

    def test_unreviewed_or_changed_dependency_closure_rejected(self):
        services.verify()
        with patch.object(services, 'DEPENDENCY_SHA', 'PENDING'):
            with self.assertRaisesRegex(ValueError, 'unreviewed Theory329 closure'):
                services.verify()
        with patch.object(services, 'DEPENDENCY_SHA', '0'*64):
            with self.assertRaisesRegex(ValueError, 'changed Theory329 closure'):
                services.verify()
        with patch.object(services, 'file_sha', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'changed dependency'):
                services.verify()

    def test_direct_new_service_rejects_changed_flattened_inherited_dependency(self):
        manifest = json.loads((ROOT/services.DEPENDENCY_PATH).read_text())
        parent = json.loads((ROOT/manifest['inherited_flattened_manifest']['path']).read_text())
        actual = {row['path']: row['sha256'] for row in manifest['pins']}
        inherited = {row['path']: row['sha256'] for row in parent['pins']}
        self.assertEqual({path: actual[path] for path in inherited}, inherited)
        changed = 'apoly/theory328_compiler.py'  # scroll imports its exact-rational parser
        self.assertIn(changed, inherited)
        real = services.file_sha
        with patch.object(services, 'file_sha', side_effect=lambda path:
                          '0'*64 if path == ROOT/changed else real(path)):
            with self.assertRaisesRegex(ValueError, 'changed dependency '+changed):
                services.scroll(supplied(EXPECTED[0][0], EXPECTED[0][1]))

    def test_six_public_native_defaults_do_not_execute_or_load_catalogue(self):
        from theory324_search import parser
        for name, _, _ in EXPECTED:
            with self.subTest(interface=name):
                prefix = str(ROOT/f'search-examples/t329-{name}')
                arguments = parser().parse_args(['native', '--request', prefix+'-request.json',
                                                 '--given', prefix+'-inputs.json'])
                self.assertFalse(arguments.execute)
                self.assertFalse(arguments.catalogue)
                self.assertIsNone(arguments.goal)
                self.assertIsNone(arguments.reviewer)
                self.assertIsNone(arguments.evidence)
                self.assertIsNone(arguments.checker_budget)


if __name__ == '__main__':
    unittest.main(verbosity=2)
