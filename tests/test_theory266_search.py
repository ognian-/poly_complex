import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apoly'))

from theory258_constructors import GuardError
from theory261_search import digest
from theory266_search import engine, acquire_ac, compile_ac, transferred
from theory266_search_experiment import build, requests, execute, restore_plan, verify_pins, QUESTION_PINS
import theory266_ac_acquisition as aq
import theory264_ac_receiver as ac


class Theory266SearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.search, cls.policy = build()
        cls.rows = {row['id']: row for row in cls.search['rows']}

    def test_frozen_originals_and_canonical_translation(self):
        verify_pins(QUESTION_PINS)
        self.assertEqual(self.search['independent_frozen_request_count'], 19)
        self.assertEqual(len(self.rows), 24)
        self.assertTrue(self.search['all_frozen_and_main_key_checks_pass'])
        for row in self.rows.values():
            self.assertIn('original_request', row)
            self.assertIn('Manual canonical', row['translation_disclosure'])
        self.assertTrue(all(row['original_translation'] is None for row in list(self.rows.values())[:9]))

    def test_actual_success_rejection_and_partial_counts(self):
        self.assertEqual(self.search['status_counts'], {'constructed': 10, 'no-certificate': 11,
                                                       'budget-stop': 2, 'unresolved-input': 1})
        self.assertEqual(self.search['cost']['primary_checker_calls'], 29)
        self.assertEqual(self.search['cost']['total_search_checker_calls'], 36)

    def test_two_hop_retraction_transfer_and_noninvariant_detector(self):
        good = self.rows['main-nonfixed-detection']['execution']
        self.assertEqual([event['step']['rule'] for event in good['events']],
                         ['polarized-retraction', 'transfer-coinvariant-detector'])
        self.assertEqual(good['result']['detected'], ['3'])
        self.assertFalse(good['result']['source_fixed_by_transport'])
        self.assertIn('no geometry', good['result']['authority'])
        bad = self.rows['main-noninvariant-detector']['execution']
        self.assertEqual(bad['status'], 'no-certificate')
        self.assertEqual(len(bad['partial_constructions']), 1)
        self.assertIn('annihilate', bad['events'][-1]['result']['value']['reason'])

    def test_incomplete_zero_and_checker_budget(self):
        zero = self.rows['main-incomplete-zero']['execution']['result']
        self.assertEqual(zero['detected'], ['0'])
        self.assertIn('inconclusive', zero['zero_means'])
        partial = self.rows['main-twohop-budget-one']['execution']
        self.assertIsNone(partial['certificate'])
        self.assertEqual(len(partial['partial_constructions']), 1)
        self.assertEqual(self.search['feedback']['execution']['status'], 'constructed')

    def test_ac_two_hop_exact_native_replay_and_recomputation_cost(self):
        for name in ('ac-row-swap', 'ac-inverted-helper'):
            ex = self.rows[name]['execution']
            self.assertEqual([event['step']['rule'] for event in ex['events']],
                             ['ac-acquire-witness', 'ac-compile-acquired'])
            result = ex['result']
            p = result['certificate']
            certificate = ac.Certificate(**{**p, 'source': tuple(map(tuple, p['source'])),
                                             'target': tuple(map(tuple, p['target'])), 'moves': tuple(p['moves'])})
            ac.check_certificate(certificate)
            original = ex['events'][0]['result']['value']['input']
            acquired = aq.acquire(tuple(map(tuple, original['source'])), aq.AcquisitionLimits(**original['acquisition_limits']))
            independent, _ = aq.compile_acquisition(acquired, budget=original['native_budget'], limits=ac.Limits(**original['native_limits']))
            self.assertEqual(certificate, independent)
            self.assertEqual(result['validation_costs']['acquisition_recomputations'], 1)
            self.assertEqual(result['validation_costs']['recomputed_acquisition_counters'],
                             ex['events'][0]['result']['value']['acquisition']['costs'])

    def test_ac_failed_compile_retains_checked_acquisition(self):
        ex = self.rows['ac-exhausted-native-budget']['execution']
        self.assertIsNone(ex['certificate'])
        self.assertEqual(len(ex['partial_constructions']), 1)
        failure = ex['events'][1]['result']['value']
        self.assertEqual(failure['partial_native']['atomic_probes'], 1)
        self.assertEqual(failure['validation_costs']['acquisition_recomputations'], 1)
        self.assertIsNone(failure['certificate'])

    def test_forged_intermediates_recomputed_and_raw_sorts_denied(self):
        audit = self.search['supplemental_boundary_checks']
        self.assertTrue(audit['forged_retraction']['rejected'])
        self.assertIn('forged', audit['forged_retraction']['reason'])
        self.assertEqual(audit['forged_acquisition']['status'], 'rejected')
        self.assertEqual(audit['forged_acquisition']['value']['validation_costs']['acquisition_recomputations'], 1)
        self.assertEqual(len(audit['raw_intermediate_sort_rejections']), 2)
        packet = copy.deepcopy(self.rows['ac-row-swap']['execution']['events'][0]['result']['value'])
        packet['acquisition']['costs']['free_reductions'] = 0
        packet['acquisition_digest'] = digest(packet['acquisition'])
        self.assertEqual(compile_ac([packet])['status'], 'rejected')
        packet = copy.deepcopy(self.rows['ac-row-swap']['execution']['events'][0]['result']['value'])
        # Same claimed digest, Python-equal field: exact JSON identity must
        # still reject True standing in for the integer equality-check count.
        packet['acquisition']['costs']['aggregate_equality_checks'] = True
        self.assertEqual(compile_ac([packet])['status'], 'rejected')
        packet = copy.deepcopy(self.rows['ac-row-swap']['execution']['events'][0]['result']['value'])
        packet['automatic_promotions'] = False
        self.assertEqual(compile_ac([packet])['status'], 'rejected')

    def test_transitive_pins_and_lossless_plan_reconstruction(self):
        pins = self.search['environment']['source_pins']
        verify_pins(pins)
        for path in ('apoly/theory266_search.py', 'apoly/theory266_hodge.py', 'apoly/theory266_solid.py',
                     'apoly/theory266_ac_acquisition.py', 'apoly/theory265_ac_substitution.py',
                     'apoly/theory264_ac_receiver.py', 'apoly/presentation_residual_core.py',
                     'apoly/theory258_constructors.py'):
            self.assertIn(path, pins)
        for row in self.rows.values():
            if row['execution']:
                restored = restore_plan(row['execution']['plan'], pins)
                self.assertEqual(restored['digest'], row['execution']['packet_digest'])

    def test_old_rule_interfaces_retained(self):
        runner = engine([{'id': 'old', 'type': 'DenominatorFamilyInput',
                          'value': {'p': 3, 'c': 1, 'r': 0, 's': 2}}])
        translated = runner.translate('Classify the denominator family old')
        self.assertEqual(translated['status'], 'bound')
        result = runner.search(translated['goal'], reviewer='test old receiver', evidence='explicit old typed input', checker_budget=1)
        self.assertEqual(result['status'], 'constructed')
        self.assertIn('classification', result['result'])

    def test_no_claim_from_solid_finite_pilots_and_no_model_training(self):
        stage = self.rows['solid-stage-13']['execution']['result']
        self.assertFalse(stage['native_solid_category_evaluator'])
        self.assertFalse(stage['finite_prefix_proves_infinite_comparison'])
        self.assertEqual(len(self.policy['trajectories']), 25)
        self.assertEqual(len(self.policy['family_grouping']), 6)
        self.assertTrue(all(self.policy['training'][key] is False for key in
                            ('model_training', 'new_weights', 'supervised_ready', 'return_conditioned_ready', 'RL_ready')))
        self.assertEqual(self.policy['baseline']['arms'], 1)
        self.assertEqual(self.policy['automatic_promotions'], 0)


if __name__ == '__main__':
    unittest.main()
