"""Draft/activation boundaries, six typed ports and preserved344 corrections.

Before root activation, ordinary tests inspect guards and reject PENDING;
native engine tests explicitly skip instead of fabricating an authority pin.
After root's sole digest patch, all sixteen real native fixture modes run.
"""
from copy import deepcopy
import importlib
import json
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import theory345_activation as activation
import theory345_interfaces as interfaces
import theory345_services as services
import theory345_search as search
from theory257_adjudication import ROOT, file_sha

ACTIVE = services.DEPENDENCY_SHA != 'PENDING'


class DraftGuards(unittest.TestCase):
    def test_exact_six_registered_ports_and_native_fixture_sorts(self):
        self.assertEqual([row[0] for row in interfaces.SPECS], [
            'integral-three-skeleton', 'coefficient-normalization', 'lossless-hierarchy-reentry',
            'nonconstant-metric-jet', 'named-geometric-construction', 'marked-fan-duality'])
        self.assertEqual(len(interfaces.RULES), 6)
        self.assertEqual(len(interfaces.INTERFACES), 6)
        self.assertEqual(len(interfaces.RAW_TYPES), 6)
        modes = 0
        for family, spec in zip(interfaces.FAMILIES, interfaces.SPECS):
            module = importlib.import_module('theory345_'+family)
            expected_input = module.SCHEMA if family == 'overlap' else module.INPUT_SORT
            expected_output = module.OUTPUT_INTERFACE if family == 'overlap' else module.OUTPUT_SORT
            self.assertEqual(spec[1:3], (expected_input, expected_output))
            for mode in module.MODES:
                packet = module.fixture(mode)
                services.invoke.__globals__['literal'](packet)
                if 'input_sort' in packet: self.assertEqual(packet['input_sort'], spec[1])
                self.assertIs(type(packet['automatic_promotions']), int)
                self.assertEqual(packet['automatic_promotions'], 0)
                modes += 1
        self.assertEqual(modes, 16)
        self.assertEqual(interfaces.SPECS[1][1], 'CoefficientAwareNormalizationInput')

    def test_pending_service_and_real_engine_never_execute(self):
        with patch.object(services, 'DEPENDENCY_SHA', 'PENDING'):
            for family in interfaces.FAMILIES:
                module = importlib.import_module('theory345_'+family)
                with self.subTest(family=family), self.assertRaisesRegex(ValueError, 'unreviewed'):
                    getattr(services, family)(module.fixture())
        if not ACTIVE:
            with self.assertRaisesRegex(ValueError, 'unreviewed'): interfaces.engine([])

    def test_guard_is_reinstalled_even_when_new_extensions_are_omitted(self):
        from theory342_interfaces import RULES
        inherited = next(rule for rule in RULES if rule.name == 'forcing-covariance')
        for enabled in (True, False):
            fake = SimpleNamespace(_rules={'forcing-covariance': inherited},
                                   _contract_digest=Mock(return_value='guarded'), _verify=Mock())
            with patch.object(interfaces, 'extended_engine', return_value=fake) as factory:
                self.assertIs(interfaces.engine([], include_new=enabled), fake)
                factory.assert_called_once_with(345, [], interfaces.pins, enabled)
                rule = fake._rules['forcing-covariance']
                self.assertEqual(rule.contract_id, 'T344-inherited4D-chart-boundary-v1')
                self.assertIsNot(rule.fn, inherited.fn)
                fake._verify.assert_called_once_with()

    def test_record_local_declaration_and_coordinate_cautions_are_preserved(self):
        for backend in search.CURRENT_BACKENDS:
            config = {'backend': backend}
            result = {'matches': [{'declaration': {'id': 'P45498'}}, {'declaration': {'id': 'P45507'}},
                                  {'declaration': {'id': 'P00000'}}]}
            out = search.attach_declaration_cautions(result, SimpleNamespace(command='grammar'), config)
            self.assertIn('active_current_authority_annotation', out['matches'][0])
            self.assertIn('active_current_authority_annotation', out['matches'][1])
            self.assertNotIn('active_current_authority_annotation', out['matches'][2])
            coordinate = {'matches': [{'declaration': {'id': 'coord-t344-square-face-vector'}}]}
            out = search.attach_declaration_cautions(coordinate, SimpleNamespace(command='coordinates'), config)
            self.assertIn('active_coordinate_scope_clarification', out['matches'][0])
        historical = {'matches': []}
        self.assertEqual(search.attach_declaration_cautions(historical, SimpleNamespace(command='grammar'),
                                                           {'backend': 'theory343_live_search_current'}), historical)

    def test_activation_gate_and_complete_capture_pins(self):
        with self.assertRaisesRegex(ValueError, 'root-authorized'): activation.build()
        paths = activation.capture_paths()
        self.assertEqual(paths[0], 'hierarchy-captures/theory345/manifest.json')
        self.assertEqual(len(paths), 13)
        self.assertEqual(paths[1:], [f'hierarchy-captures/theory345/columns-{i:03d}.jsonl.gz' for i in range(12)])
        with patch.object(activation, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'changed or missing'): activation.capture_paths()
        with self.assertRaises(ValueError): activation.repository_path(ROOT, '../AGENTS.md')
        expected = '1'*64
        patch_text = activation.pending_patch(expected)
        self.assertIn("-DEPENDENCY_SHA = 'PENDING'", patch_text)
        self.assertIn("+DEPENDENCY_SHA = '"+expected+"'", patch_text)
        self.assertEqual(patch_text.count('*** Update File:'), 1)
        self.assertNotIn('search-current', patch_text)
        with self.assertRaises(ValueError): activation.pending_patch('PENDING')


@unittest.skipUnless(ACTIVE, 'real native execution requires root-reviewed PENDING-only activation')
class ActivatedNativePorts(unittest.TestCase):
    def test_inventory_and_individually_pinned_capture_closure(self):
        services.verify()
        manifest = json.loads((ROOT/services.DEPENDENCY_PATH).read_text())
        pins = {row['path']: row['sha256'] for row in manifest['pins']}
        for path in activation.capture_paths(): self.assertEqual(pins[path], file_sha(ROOT/path))
        for path in ('apoly/theory344_inherited_guard.py', 'theory344-inherited-declaration-correction.json',
                     'apoly/theory345_interfaces.py', 'apoly/theory345_live_search_current.py'):
            self.assertEqual(pins[path], file_sha(ROOT/path))
        self.assertNotIn('search-current.json', pins) # mutable pointer is a receipt, not an inherited dependency.
        self.assertNotIn('search-manual.md', pins)
        enabled, omitted = interfaces.engine([]), interfaces.engine([], include_new=False)
        self.assertEqual((len(enabled._rules), len(enabled._interfaces)), (352, 364))
        self.assertEqual((len(omitted._rules), len(omitted._interfaces)), (346, 358))

    def test_all_sixteen_actual_fixture_modes_and_immutable_inputs(self):
        from theory303_probe import example_payloads
        for family, spec in zip(interfaces.FAMILIES, interfaces.SPECS):
            module = importlib.import_module('theory345_'+family)
            for mode in module.MODES:
                with self.subTest(family=family, mode=mode):
                    packet = module.fixture(mode); before = deepcopy(packet)
                    given, request, goal = example_payloads((family, *spec[:3], packet))
                    engine = interfaces.engine(given)
                    self.assertEqual(engine.translate(request)['goal'], goal)
                    result = engine.execute(engine.plan(goal), goal=goal, reviewer='Theory345 root',
                                            evidence='reviewed exact supplied native receiver; scoped obligations retained', checker_budget=1)
                    self.assertEqual(result['status'], 'constructed')
                    self.assertEqual(result['checker_calls'], 1)
                    self.assertEqual(packet, before)

    def test_native_hostile_unknown_authority_sort_and_budget_controls(self):
        from theory303_probe import example_payloads
        for family, spec in zip(interfaces.FAMILIES, interfaces.SPECS):
            module = importlib.import_module('theory345_'+family)
            packet = module.fixture(); packet['promote_to_global_theorem'] = True
            given, _, goal = example_payloads((family, *spec[:3], packet))
            engine = interfaces.engine(given)
            outcome = engine.execute(engine.plan(goal), goal=goal, reviewer='Theory345 root',
                                     evidence='hostile authority widening', checker_budget=1)
            self.assertEqual(outcome['status'], 'no-certificate')
            clean = module.fixture()
            given, request, goal = example_payloads((family, *spec[:3], clean))
            engine = interfaces.engine(given)
            self.assertEqual(engine.execute(engine.plan(goal), goal=goal, reviewer='Theory345 root',
                                           evidence='zero budget', checker_budget=0)['status'], 'budget-stop')
            wrong_given = deepcopy(given)
            wrong_given[0]['type'] = next(s[1] for s in interfaces.SPECS if s[1] != spec[1])
            wrong = interfaces.engine(wrong_given).translate(request)
            self.assertEqual(wrong['status'], 'type-mismatch')
            self.assertEqual(wrong['checker_calls'], 0)

    def test_actual_inherited_chart_rotation_is_rejected_in_both_modes(self):
        from theory303_probe import example_payloads
        import theory342_pole as old
        from theory342_interfaces import SPECS
        spec = next(row for row in SPECS if row[0] == 'forcing-covariance')
        given, _, goal = example_payloads(('guard', *spec[:3], old.fixture('chart-isometry')))
        for enabled in (True, False):
            engine = interfaces.engine(given, include_new=enabled)
            self.assertEqual(engine._rules[spec[0]].contract_id, 'T344-inherited4D-chart-boundary-v1')
            outcome = engine.execute(engine.plan(goal), goal=goal, reviewer='Theory345 root',
                                     evidence='preserved inherited actual4D boundary', checker_budget=1)
            self.assertEqual(outcome['status'], 'no-certificate')


if __name__ == '__main__': unittest.main()
