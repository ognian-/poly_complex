"""Independent bounded checks: sketches are conditional plans, not promotion.

The only generator rerun intercepts install(), so published packets are never
rewritten. Metadata-neighborhood receipts are inspected, not reclassified as
native executions or independently blind discovery.
"""
from contextlib import ExitStack, redirect_stdout
from dataclasses import asdict
from fractions import Fraction
import hashlib
import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory317_discovery as discovery
import theory317_charts as charts
import theory317_spectral as spectral
import theory317_quotient as quotient
import theory317_metric as metric
from atlas_search_driver_v3 import AtlasSearchQueryV3


def load(name):
    return json.loads((ROOT / name).read_text())


def sha(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


class DiscoveryReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frozen = load('theory317-sketch-feedback.json')
        cls.deck = load('theory317-prospective-questions.json')
        cls.neighborhoods = load('theory317-multiscale-charts.json')
        cls.installs = []
        with ExitStack() as stack:
            receivers = [stack.enter_context(patch.object(module, 'receive_packet',
                         wraps=module.receive_packet))
                         for module in (charts, spectral, quotient, metric)]
            stack.enter_context(patch.object(discovery, 'install',
                side_effect=lambda name, data: cls.installs.append((name, data))))
            stack.enter_context(redirect_stdout(io.StringIO()))
            discovery.sketches()
            cls.receiver_calls = [receiver.call_count for receiver in receivers]
        cls.regenerated = json.loads(cls.installs[0][1])

    def test_frozen_packet_reproduces_with_exactly_eight_receiver_calls(self):
        self.assertEqual(self.receiver_calls, [2, 2, 2, 2])
        self.assertEqual(len(self.installs), 1)
        self.assertEqual(self.installs[0][0], 'theory317-sketch-feedback.json')
        self.assertEqual(self.regenerated, self.frozen)
        self.assertEqual(self.frozen['exact_receiver_probes'], 8)

    def test_budget_is_shared_across_stages_and_stops_before_call_65(self):
        budget = [63]
        first = discovery.Bounded([], [], budget=budget)
        self.assertEqual(len(first.solve(discovery.port('Absent'), depth=0)), 1)
        self.assertEqual((budget[0], first.calls), (64, 1))
        second = discovery.Bounded([], [], budget=budget)
        with self.assertRaisesRegex(RuntimeError, 'shared family call budget'):
            second.solve(discovery.port('Absent'), depth=0)
        self.assertEqual((budget[0], second.calls), (64, 0))

    def test_recursive_calls_also_consume_the_shared_budget(self):
        rule = discovery.Rule('parent', (discovery.port('Child'),),
                              discovery.port('Parent'), 'test', 'test', 'test')
        budget = [63]
        constructor = discovery.Bounded([], [rule], budget=budget)
        with self.assertRaisesRegex(RuntimeError, 'shared family call budget'):
            constructor.solve(discovery.port('Parent'), depth=3)
        self.assertEqual((budget[0], constructor.calls), (64, 1))

    def test_returned_rows_have_at_most_two_independent_holes(self):
        for count in (2, 3):
            rule = discovery.Rule('holes', tuple(discovery.port('Missing'+str(i))
                for i in range(count)), discovery.port('Target'), 'test', 'test', 'test')
            constructor = discovery.Bounded([], [rule], budget=[0])
            rows = constructor.solve(discovery.port('Target'), depth=3)
            if count == 2:
                self.assertEqual([len(row['holes']) for row in rows], [2])
            else:
                self.assertEqual(rows, [])

    def test_frozen_budgets_origin_and_conditional_authority(self):
        self.assertEqual(self.frozen['call_cap_per_family_all_stages'], 64)
        self.assertEqual((self.frozen['depth'], self.frozen['hole_cap']), (3, 2))
        self.assertEqual(self.frozen['first_origin_discoveries'], 0)
        self.assertEqual(self.frozen['automatic_promotions'], 0)
        self.assertFalse(self.frozen['universal_positive_answers'])
        self.assertEqual(self.frozen['question_deck_sha256'],
                         sha('theory317-prospective-questions.json'))
        for family in self.frozen['families']:
            self.assertEqual(family['constructor_calls'], [5, 5, 5])
            self.assertEqual(family['total_calls'], sum(family['constructor_calls']))
            self.assertLessEqual(family['total_calls'], 64)
            self.assertIn('manually designed post-proof', family['first_origin'])
            self.assertIn('no first-origin search theorem', family['first_origin'])
            self.assertEqual(family['proof']['sha256'], sha(family['proof']['path']))
            self.assertTrue(all(row['holes'] for row in family['before']))
            self.assertTrue(any(not row['holes'] and not row['debt'] for row in family['after']))
            self.assertEqual(family['hostile'], [])
            self.assertTrue(family['hard_rejections'])
            for row in family['before'] + family['after']:
                for step in row['steps']:
                    self.assertEqual(step['execution_authority'], 'typed-plan-only')

    def test_ports_preserve_frozen_coefficient_carrier_and_variance(self):
        expected = {f['id']: f['axes'] for f in self.deck['families']}
        for family in self.frozen['families']:
            axes = expected[family['family']]
            self.assertEqual(family['axes'], axes)
            tail = [axes['coefficient'], 'explicit',
                    '|'.join(axes[k] for k in ('carrier', 'operator_domain', 'variance')),
                    axes['realization'], 'none']
            for row in family['before'] + family['after']:
                for step in row['steps']:
                    for port in step['inputs'] + [step['output']]:
                        self.assertEqual(port[:2], ['app', 'Port'])
                        self.assertEqual([atom[1] for atom in port[2][1:]], tail)
            for rejection in family['hard_rejections']:
                self.assertEqual(rejection['reason'], 'hard-type-unification')

    def test_incompatible_same_sort_is_not_converted_to_a_hole(self):
        bad = discovery.Seed('wrong-field', discovery.port('Input', coefficient='F2'),
                             'test', 'test')
        constructor = discovery.Bounded([bad], [], budget=[0])
        self.assertEqual(constructor.solve(discovery.port('Input', coefficient='Q')), [])
        self.assertEqual(constructor.rejections[0]['reason'], 'hard-type-unification')
        self.assertTrue(constructor.proposal_questions[0]['does_not_discharge_hard_rejections'])

    def test_receiver_probe_separators_are_retained(self):
        families = {f['family']: f['probe'] for f in self.frozen['families']}
        self.assertFalse(families['chart-fold']['equal_rank_hostile']['supplied_fibre_projections_compatible'])
        self.assertFalse(families['chart-fold']['positive_fibre']['global_tangent_subbundle_certified'])
        self.assertTrue(families['weighted-repair']['constant_positive']['uniform_integrated_repair'])
        self.assertFalse(families['weighted-repair']['flat_separator']['uniform_integrated_repair'])
        self.assertTrue(families['primitive-glue']['residue_free']['global_primitive_exists'])
        self.assertFalse(families['primitive-glue']['logarithmic_separator']['global_primitive_exists'])
        self.assertEqual(families['integer-elimination']['nonzero_residue']['correction'], '75/11')
        self.assertEqual(families['integer-elimination']['zero_residue']['correction'], '0')

    def test_neighborhood_ids_are_source_contacts_not_invented_bindings(self):
        contacts = load('theory317-source-adjudication.json')['contacts']
        source_ids = {contact['id'] for contact in contacts}
        self.assertEqual(len(contacts), 64)
        for question in self.neighborhoods['questions']:
            selected = set(question['absent_atlas_ids'])
            for channel in question['arms'][0]['query']['channels']:
                selected.update(channel)
            self.assertEqual(len(selected), 2)
            self.assertTrue(selected <= source_ids)
        absent = {q['family']: q['absent_atlas_ids'] for q in self.neighborhoods['questions']}
        self.assertEqual(absent, {'chart-fold':['P572'], 'weighted-repair':[],
                                'primitive-glue':['P6229'], 'integer-elimination':[]})

    def test_query_axes_normalize_and_comparison_arms_keep_equal_caps(self):
        families = {f['id']: f for f in self.deck['families']}
        for question in self.neighborhoods['questions']:
            axes = families[question['family']]['axes']
            expected = {key: axes[key] for key in ('carrier', 'coefficient', 'variance')}
            expected['receiver'] = axes['operator_domain'] + '|' + axes['realization']
            lexical, typed = question['arms']
            self.assertEqual(lexical['query']['axes'], {})
            self.assertEqual(typed['query']['axes'], expected)
            for key, value in {'hops':2, 'beam_width':4, 'top_per_channel':2,
                               'chart_candidates':2, 'max_inputs':2, 'max_relaxed_axes':2}.items():
                self.assertEqual(lexical['query'][key], value)
                self.assertEqual(typed['query'][key], value)
            for arm in question['arms']:
                normalized = json.loads(json.dumps(asdict(AtlasSearchQueryV3.from_dict(arm['query']))))
                self.assertEqual(normalized, arm['result']['query_requested'])
                self.assertEqual(normalized, arm['result']['query'])
                self.assertEqual(normalized['relaxable_axes'], [])
                self.assertEqual(normalized['max_adapter_cost'], 0)

    def test_metadata_diagnostics_have_no_adapters_or_promotion(self):
        self.assertTrue(self.neighborhoods['adapter_registry_empty'])
        self.assertEqual(self.neighborhoods['automatic_promotions'], 0)
        self.assertIn('not independent blind evaluation', self.neighborhoods['chronology'])
        self.assertEqual(self.neighborhoods['axes_used'],
                         ['carrier', 'coefficient', 'variance', 'receiver'])
        for question in self.neighborhoods['questions']:
            lexical, typed = [arm['result'] for arm in question['arms']]
            self.assertEqual((len(lexical['strict']), len(typed['strict']),
                              len(typed['rejected'])), (4, 0, 4))
            for result in (lexical, typed):
                self.assertEqual(result['adapter_relaxed'], [])
                self.assertEqual(result['promotion'], 'forbidden-to-driver')
                self.assertEqual(result['external_checker'], 'unassigned')

    def test_campaign_dimension_profiles_remain_distinct_and_arithmetic_consistent(self):
        coords = {row[0]: row for row in load('theory317-publication-spec.json')['coordinates']}
        projective = coords['projective-dimensions']
        self.assertEqual(projective[1:3], [[2,4,2,2,1,8],
                         ['complex','real','Cech','tangent','tautological','octonion']])
        self.assertEqual(projective[4], 'DistinctDegreeProfile')
        self.assertIn('not interchangeable dimensions', projective[5]['scope'])
        self.assertEqual(coords['geometric-Betti'][1], [1,0,2,0,2,0,1])
        self.assertEqual(coords['geometric-Betti'][2], list(range(7)))
        self.assertEqual(coords['triple-shuffle'][2], ['top6','face4','doubleface2','corner0'])
        self.assertEqual(coords['singular-SDR'][1], [6,2,36])
        self.assertIn('not noncommutative S,T', coords['singular-SDR'][5]['scope'])
        self.assertEqual(sum(m for _,m in coords['law-positive-spectrum'][1]) + 14, 64)
        source, target, kernel = map(Fraction, coords['balanced-corner'][1])
        self.assertEqual(source - target, kernel)
        self.assertEqual(coords['balanced-corner'][4], 'VonNeumannModuleDimension')
        self.assertIn('normalized trace', coords['balanced-corner'][5]['scope'])
        exact, continuous, correction = map(Fraction, coords['integral-minimum-at-one'][1])
        self.assertEqual(exact - continuous, correction)
        self.assertEqual(coords['integral-period'][1], [3,5,22])
        self.assertEqual(coords['integral-period'][5]['coefficient'], 'Z')


if __name__ == '__main__':
    unittest.main(verbosity=2)
