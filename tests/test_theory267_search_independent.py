"""Prospectively frozen skeptical tests, before this review's first execution.

Read-only receiver calls; no source, atlas, or evidence artifact regeneration.
This is code-informed independent review, not a blind mathematical holdout.
"""
from copy import deepcopy
from dataclasses import asdict
from fractions import Fraction
import itertools
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'apoly'))
sys.dont_write_bytecode = True
import theory267_search as binding
import theory267_ac_masks as masks
import theory267_ac_graph as graph
import theory267_ac_search as native
import theory264_ac_receiver as ac
import theory266_ac_acquisition as aq
import theory266_hodge as inherited_hodge
from theory258_constructors import GuardError
from theory266_hodge import polarized_retraction


def run_bound(sort_name, value, interface, *, second=None, budget=8):
    given = [{'id': 'input', 'type': sort_name, 'value': value}]
    names = ['input']
    if second is not None:
        other_sort, other_value = second
        given.append({'id': 'other', 'type': other_sort, 'value': other_value})
        names.append('other')
    runner = binding.engine(given)
    goal = runner.bind(interface, names)
    return runner.search(goal, reviewer='Theory267 independent skeptical reviewer',
                         evidence='prospectively frozen hostile tests', checker_budget=budget,
                         max_steps=4, max_nodes=100, max_candidates=4)


class IndependentSearchReview(unittest.TestCase):
    def test_actual_two_hop_support(self):
        result = run_bound('SupportDescentInput',
                           {'contraction': [[1, 2, 0]], 'detector': [[0, 0, 7]]},
                           'lost-support-witness')
        self.assertEqual(result['status'], 'constructed')
        self.assertEqual([e['step']['rule'] for e in result['events']],
                         ['support-descent', 'lost-support-witness'])
        self.assertEqual(result['checker_calls'], 2)
        witness = [Fraction(r[0]) for r in result['result']['witness']]
        self.assertEqual(witness[0] + 2*witness[1], 0)
        self.assertNotEqual(7*witness[2], 0)
        self.assertEqual(str(7*witness[2]), result['result']['value'])

    def test_two_hop_support_budget_retains_useful_partial(self):
        data = {'contraction': [[1, 2, 0]], 'detector': [[0, 0, 7]]}
        first = run_bound('SupportDescentInput', data, 'lost-support-witness', budget=1)
        self.assertEqual(first['status'], 'budget-stop')
        self.assertIsNone(first['certificate'])
        self.assertEqual(first['checker_calls'], 1)
        self.assertEqual(len(first['partial_constructions']), 1)
        self.assertTrue(first['reopening_conditions'])
        completed = run_bound('SupportDescentInput', data, 'lost-support-witness', budget=2)
        self.assertEqual(completed['status'], 'constructed')
        self.assertEqual(completed['checker_calls'], 2)

    def test_actual_two_hop_mask(self):
        result = run_bound('ACMaskInput', {'state': [], 'spec': ac.STABLE}, 'verified-AC-mask')
        self.assertEqual(result['status'], 'constructed')
        self.assertEqual(result['checker_calls'], 2)
        self.assertEqual([e['step']['rule'] for e in result['events']], ['exact-AC-mask', 'verify-AC-mask'])
        self.assertEqual(result['result']['legal_ids'], [14])
        self.assertEqual(result['result']['recomputed_costs'],
                         {'validation_letter_visits': 0, 'support_letter_visits': 0, 'move_predicates': 257})

    def test_actual_two_hop_coefficients(self):
        result = run_bound('PolynomialLocalizationInput', {'q': [10, -3, 2]},
                           'coefficient-growth-witness',
                           second=('CoefficientFalsifierInput', {'p': 5, 'denominator_power': 11}))
        self.assertEqual(result['status'], 'constructed')
        self.assertEqual(result['checker_calls'], 2)
        self.assertEqual([e['step']['rule'] for e in result['events']],
                         ['polynomial-localization', 'coefficient-growth-witness'])
        self.assertGreater(result['result']['witness_denominator_exponent'],
                           result['result']['source_denominator_exponent_at_most'])

    def test_malformed_support_and_polynomial_inputs_are_typed_rejections(self):
        invalid = [True, 1.0, '1/0', '0/0', 'nan', 'oo', None]
        for coefficient in invalid:
            with self.subTest(coefficient=coefficient):
                result = run_bound('SupportDescentInput',
                                   {'contraction': [[coefficient]], 'detector': [[1]]}, 'support-descent')
                self.assertIsNone(result['certificate'])
                self.assertEqual(result['events'][0]['result']['status'], 'rejected')
        for q in ([True], [1.0], [0], [], None, ['1'], [10**6+1]):
            with self.subTest(q=q), self.assertRaises(GuardError):
                binding.localization([{'q': q}])

    def test_support_and_polynomial_metadata_forgery(self):
        p = binding.support([{'contraction': [[1, 0]], 'detector': [[0, 1]]}])['value']
        p['result']['kernel_dimension'] = True
        with self.assertRaises(GuardError):
            binding.support_witness([p])
        p = binding.localization([{'q': [2, 1]}])['value']
        p['authority'] = 'formally proved arbitrary solid theorem'
        with self.assertRaises(GuardError):
            binding.coefficient_witness([p, {'p': 2, 'denominator_power': 1}])

    def test_mask_input_hostiles(self):
        for state, spec in [([[True], [2]], ac.STABLE), ([[1.0], [2]], ac.STABLE),
                            ([[0], [2]], ac.STABLE), ([[3], [2]], ac.STABLE),
                            ([[1, -1], [2]], ac.STABLE), ([], ac.ORDINARY),
                            ([[1], [2]], 'ordinary'), (None, ac.STABLE)]:
            with self.subTest(state=state, spec=spec), self.assertRaises(GuardError):
                binding.masked([{'state': state, 'spec': spec}])
        with self.assertRaises(GuardError):
            binding.masked([{'state': [], 'spec': ac.STABLE, 'free_row_swap': True}])

    def test_forged_mask_metadata_and_json_aliases(self):
        genuine = binding.masked([{'state': [[1], [1, 2]], 'spec': ac.STABLE}])['value']
        mutations = []
        p = deepcopy(genuine); p['mask'][15] = True; mutations.append(p)
        p = deepcopy(genuine); p['mask'][0] = 1; mutations.append(p)
        p = deepcopy(genuine); p['costs']['move_predicates'] = 257.0; mutations.append(p)
        p = deepcopy(genuine); p['costs']['validation_letter_visits'] = 3; mutations.append(p)
        p = deepcopy(genuine); p['scope'] = 'proves reachability'; mutations.append(p)
        p = deepcopy(genuine); p['input']['spec'] = ac.ORDINARY; mutations.append(p)
        p = deepcopy(genuine); p['extra'] = 'forged'; mutations.append(p)
        for index, p in enumerate(mutations):
            with self.subTest(index=index), self.assertRaises(GuardError):
                binding.verified_mask([p])

    def test_intermediate_certificate_cannot_be_supplied_as_raw(self):
        with self.assertRaises(GuardError):
            binding.engine([{'id': 'forged', 'type': 'ACLegalMask', 'value': {}}])

    def test_safe_inherited_retraction_json_type_rejection(self):
        packet = polarized_retraction(injection=[[1]], source_transport=[[1]],
                                      target_transport=[[1]], target_pairing=[[1]])
        detector = {'source_detector': [[2]], 'source_vector': [3]}
        valid = binding.safe_transfer([packet, detector])
        self.assertEqual(valid['value']['detected'], ['6'])
        for field, replacement in [('source_dimension', True), ('source_dimension', 1.0),
                                    ('target_dimension', True), ('automatic_promotions', False),
                                    ('automatic_promotions', 0.0), ('authority', 'stronger authority')]:
            with self.subTest(field=field, replacement=replacement), self.assertRaises(GuardError):
                fake = deepcopy(packet); fake[field] = replacement
                binding.safe_transfer([fake, detector])

    def test_inherited_retraction_rule_actually_uses_safe_wrapper(self):
        data = {'injection': [[1]], 'source_transport': [[1]],
                'target_transport': [[1]], 'target_pairing': [[1]]}
        result = run_bound('PolarizedRetractionInput', data, 'transfer-coinvariant-detector',
                           second=('SourceCoinvariantDetector', {'source_detector': [[2]], 'source_vector': [3]}))
        self.assertEqual(result['status'], 'constructed')
        self.assertEqual(result['checker_calls'], 2)
        self.assertEqual(result['result']['detected'], ['6'])
        runner = binding.engine([])
        self.assertIs(runner._rules['transfer-coinvariant-detector'].fn, binding.safe_transfer)

    def test_exposure_budgets_modes_and_replay(self):
        base = {'source': [[1, 1, 2], [2, 1, -2]], 'arm': 'exposing',
                'budget': 512, 'named_budget': 4096, 'prefix_depth': 2, 'prefix_states': 16}
        result = binding.exposed([base])
        self.assertEqual(result['status'], 'constructed')
        cert = result['value']['certificate']
        self.assertEqual(cert['spec'], ac.STABLE)
        checked = ac.replay(tuple(map(tuple, cert['source'])), cert['moves'], spec=ac.STABLE,
                            target=(), limits=ac.Limits(300, 180, 20000))
        self.assertEqual(checked.states_digest, cert['states_digest'])
        for field, quota in [('budget', 0), ('budget', 1), ('named_budget', 0), ('prefix_states', 0)]:
            p = deepcopy(base); p[field] = quota
            with self.subTest(field=field, quota=quota):
                stopped = binding.exposed([p])
                self.assertEqual(stopped['status'], 'budget-stop')
                self.assertIsNone(stopped['value']['certificate'])
                self.assertTrue(stopped['value']['reopening'])
                self.assertLessEqual(stopped['value']['ledger']['native_probes'], p['budget'])
                self.assertLessEqual(stopped['value']['ledger']['named_charge'], p['named_budget'])
        for field, value in [('budget', True), ('budget', 1.0), ('named_budget', -1),
                              ('prefix_depth', 4), ('prefix_states', 65), ('arm', 'raw'),
                              ('arm', 'ordinary'), ('source', [])]:
            p = deepcopy(base); p[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(GuardError):
                binding.exposed([p])

    def test_generator_addressed_deletion_and_mask_not_budget(self):
        state = ((3,), (1, 2), (4,), (2, 1))
        flags, costs = masks.legal_mask(state)
        self.assertTrue(flags[15]); self.assertTrue(flags[17])
        self.assertEqual(ac.apply(state, 17, ac.STABLE), ((3,), (1, 2), (2, 1)))
        self.assertEqual(costs.validation_letter_visits, 12)
        self.assertTrue(masks.legal_mask(((1,), (2,)))[0][14])
        with self.assertRaises(ac.GuardError):
            ac.replay(((1,), (2,)), [14], spec=ac.STABLE, limits=ac.Limits(0, 2, 2))

    def test_mask_domain_biconditional_beyond_existing_panel(self):
        states = [((2,), (1,), (3, 1, -3)), ((-3,), (2, 3), (1,)),
                  ((4,), (3,), (2,), (1,)), tuple(() for _ in range(8))]
        for state in states:
            flags, _ = masks.legal_mask(state)
            for move, flag in enumerate(flags):
                try:
                    ac.apply(state, move, ac.STABLE)
                    accepted = True
                except ac.GuardError:
                    accepted = False
                self.assertEqual(flag, accepted, (state, move))

    def test_graph_kernel_forest_and_weighted_fold_reconstruction(self):
        result = graph.graph_pilot(3)
        vertices, edges, components = result['vertices'], result['edges'], result['components']
        self.assertEqual(len(vertices), 217)
        self.assertEqual(len(edges), 348)
        self.assertEqual(len(components), 28)
        adjacency = [set() for _ in vertices]
        for i, j in edges:
            adjacency[i].add(j); adjacency[j].add(i)
        for component, forest in zip(components, result['spanning_forest_native_witnesses']):
            self.assertEqual(len(forest), len(component)-1)
            reached = {component[0]}
            while True:
                expanded = reached | {v for u in reached for v in adjacency[u]}
                if expanded == reached:
                    break
                reached = expanded
            self.assertEqual(reached, set(component))
            for i, j, move in forest:
                self.assertEqual(ac.apply(vertices[i], move), vertices[j])
        orbits, q = result['fold']['orbits'], result['fold']['Q']
        owner = {v: k for k, orbit in enumerate(orbits) for v in orbit}
        d = [len(orbit) for orbit in orbits]
        for k, orbit in enumerate(orbits):
            for i in orbit:
                expected = [int(k == j)*len(adjacency[i]) - sum(owner[v] == j for v in adjacency[i])
                            for j in range(len(orbits))]
                self.assertEqual(q[k], expected)
        self.assertTrue(all(d[i]*q[i][j] == d[j]*q[j][i]
                            for i in range(len(q)) for j in range(len(q))))
        self.assertTrue(any(q[i][j] != q[j][i] for i in range(len(q)) for j in range(len(q))))
        self.assertEqual(sum(len(a) for a in adjacency), 696)
        self.assertEqual(sum(len(a)**2 for a in adjacency)+2*len(edges), 3312)

    def test_row_swap_automorphism_is_not_added_native_move(self):
        state, swapped = ((1,), (2,)), ((2,), (1,))
        self.assertNotIn('swap', {m.kind for m in ac.move_table(ac.STABLE)})
        self.assertNotIn(swapped, [ac.apply(state, m) for m in range(14)])
        with self.assertRaises(ac.GuardError):
            ac.replay(state, [], target=swapped)
        # This excludes a free identification / single ordinary atom only;
        # it does not assert absence of a longer native row-swap realization.


class SupplementalPartialReview(unittest.TestCase):
    """Frozen after the first 16 passed, before these probes were executed."""

    def test_compiler_cost_stop_retains_replayable_partial(self):
        source = ((1, 2), (2,))
        packet = aq.acquire(source)
        ledger = native.Ledger(100, 10000)
        stopped = native.compile_charged(packet, ledger, ac.Limits(300, 180, 3), (0, 3))
        self.assertEqual(stopped['status'], 'bounded_stop')
        replayed = ac.replay(source, stopped['moves'], spec=ac.STABLE)
        self.assertEqual(replayed.target, stopped['state'], stopped)
        self.assertEqual((stopped['moves'], stopped['state'], stopped['work'], stopped['peak']),
                         ((), source, 3, 3))
        attempt = stopped['failed_attempt']
        self.assertEqual(attempt['move'], 3)
        self.assertEqual(attempt['state'], ((1,), (2,)))
        self.assertEqual(attempt['work'], 5)
        self.assertFalse(attempt['accepted'])
        self.assertEqual(ledger.native, 1)

    def test_combined_work_cap_retains_separate_attempt(self):
        source = ((1, 2), (2,))
        packet = aq.acquire(source)
        ledger = native.Ledger(100, 10000)
        stopped = native.compile_charged(packet, ledger, ac.Limits(300, 180, 7), (1, 6))
        self.assertEqual(stopped['reason'], 'combined prefix/compiler work limit')
        self.assertEqual(stopped['moves'], ())
        self.assertEqual(stopped['state'], source)
        self.assertEqual(stopped['work'], 3)
        self.assertEqual(stopped['failed_attempt']['combined_work'], 8)

    def test_named_quota_interruption_retains_checked_acquisition_factors(self):
        source = ((1, 1, 2), (2, 1, -2))
        triggered = False
        for quota in range(1, 257):
            result = native.run(source, arm='exposing', budget=512, named_budget=quota,
                                prefix_depth=0, prefix_states=1)
            if not result['acquisition_attempts']:
                continue
            last = result['acquisition_attempts'][-1]
            checks = result['ledger']['components'].get('acquisition_factor_equality_checks', 0)
            if last.get('status') == 'quota_interrupted_acquisition' and checks > 0:
                triggered = True
                self.assertIn('acquisition', last, {'quota': quota, 'attempt': last})
                self.assertTrue(last['acquisition']['steps'])
                partial = last['acquisition']
                self.assertEqual(partial['status'], 'bounded_stop')
                self.assertIsNone(partial['witness'])
                for step in partial['steps']:
                    if step['status'] != 'checked':
                        continue
                    factor = step['factor']
                    helper = source[factor['row']]
                    signed = helper if factor['sign'] == 1 else ac.inverse(helper)
                    conjugator = tuple(factor['conjugator'])
                    expanded = ac.free_reduce(conjugator + signed + ac.inverse(conjugator))
                    self.assertEqual(expanded, ac.free_reduce(ac.inverse(tuple(step['before'])) + tuple(step['after'])))
                self.assertEqual(partial['projected_word'], partial['steps'][-1]['after'])
                break
        self.assertTrue(triggered, 'bounded quota scan must reach a partial-factor interruption')


class SupplementalCostReview(unittest.TestCase):
    """Frozen before execution, after source inspection of safe_transfer."""

    def test_retraction_recomputation_count_includes_safe_wrapper(self):
        packet = polarized_retraction(injection=[[1]], source_transport=[[1]],
                                      target_transport=[[1]], target_pairing=[[1]])
        detector = {'source_detector': [[2]], 'source_vector': [3]}
        with patch.object(binding.prev, 'polarized_retraction', wraps=polarized_retraction) as outer:
            with patch.object(inherited_hodge, 'polarized_retraction', wraps=polarized_retraction) as inner:
                result = binding.safe_transfer([packet, detector])
                performed = outer.call_count + inner.call_count
        self.assertEqual(result['value']['validation_costs']['pairing_retraction_recomputations'], performed)


if __name__ == '__main__':
    unittest.main(verbosity=2)
