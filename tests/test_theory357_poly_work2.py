"""Meaningful receiver and authority controls for the new Theory357 probes."""
import unittest
from fractions import Fraction as Q
from itertools import product

import theory357_poly_work2 as t


class ReceiverChecks(unittest.TestCase):
    def test_native_groups_use_order_and_full_circuits(self):
        g=t.group_probe()
        self.assertEqual(g['cycle_lengths'],{'4':14,'6':3})
        self.assertEqual(len(g['endpoint_quotient']['components']),12)
        self.assertEqual(g['endpoint_quotient']['endpoint_classes'],52)
        self.assertFalse(g['tree_clique_spanner']['exists'])
        self.assertEqual(len(g['commutator_hostile']['word']),4)
        self.assertTrue(g['commutator_hostile']['abelianization_zero'])
        self.assertEqual(g['lower_central_degree2']['independent_count'],91)
        self.assertFalse(g['source_BBG_or_OMG_is_native_pi1'])
        import json
        edges=json.loads((t.ROOT/'evidence/Work2-native-prism-incidence-v1.json').read_text())['incidence']['face_endpoints']
        word=g['complete_ordered_circuits'][0]
        self.assertTrue(t.native_circuit_lifts(word,edges))
        wrong=(-word[0],)+tuple(word[1:])
        self.assertFalse(t.native_circuit_lifts(wrong,edges))
        self.assertNotEqual(t.canonical_circuit(word),t.canonical_circuit(wrong))

    def test_prefix_constraints_keep_history_and_metric(self):
        p=t.prefix_probe()
        self.assertFalse(p['derivative']['same_side6_torus_self_map'])
        self.assertEqual(p['derivative']['pulled_back_euclidean_metric'],[Q(25),Q(1),Q(1,25)])
        self.assertNotEqual(p['retained_projection_counterexample']['targets'][0][2],p['retained_projection_counterexample']['targets'][1][2])
        self.assertFalse(p['formal_two_step_prism_comparison']['original_native_C4_or_C5_supplied'])
        # More than the fixture tails; actual inverse and the all-tail box
        # equations are independently checked at rational boundary/interior.
        for digit in (1,3):
            for tail in product((Q(0),Q(1,13),Q(12,13),Q(1)),repeat=3):
                source=t.box.source(digit,tail)
                self.assertEqual(t.box.inverse(digit,t.box.affine(digit,source)),source)

    def test_compactification_has_three_points_per_triple(self):
        c=t.compactification_probe()
        self.assertEqual(c['H3_weight_dimensions'],{3:10,4:30,5:20,6:24})
        self.assertEqual(c['boundary_complex']['ranks'],[4,6])
        self.assertFalse(c['MHS_split_claimed'])
        self.assertFalse(c['integral_native_filtered_chain_comparison'])
        # Collapsing each triple's3points to1 changes boundaryH2 from24to4.
        thin=[row[::3] for row in c['boundary_complex']['d2']]
        self.assertEqual(10-t.rank(thin),4)

    def test_actual_cover_and_abelian_metric_guards(self):
        a=t.affine_metric_probe()
        self.assertTrue(a['euclidean_metric']['no_global_upper_or_positive_lower_distortion'])
        self.assertEqual(a['examples'][0]['euclidean_energy_ratio'],Q(9,10000))
        b=t.abelian_metric_bridge_probe()
        self.assertEqual(b['fixed_metric_hostile']['fixed_flat_target_rate_over4pi2'],2)
        self.assertFalse(b['Theory348_affiliated_multiplier_cast'])
        self.assertFalse(b['Theory356_side6_T3_cast'])
        self.assertTrue(all(x['source_normalized_rate']==x['transported_metric_rate'] for x in b['Fourier_checks']))

    def test_actual_deck_preserves_equations_not_fixed_metric(self):
        d=t.native_deck_probe()
        self.assertEqual(d['retained_C4'],0)
        self.assertTrue(d['metric']['fixed_metric_laplacian_commutator'])
        self.assertEqual(d['metric']['energy_e0_before'],Q(17,16))
        self.assertEqual(d['metric']['energy_translated_fixed_metric'],1)
        self.assertTrue(d['actual_nonuniform_period_test']['all85_periods'])
        self.assertFalse(d['actual_nonuniform_period_test']['exact_radius_or_global_improvement_claimed'])

    def test_integral_exterior_and_parallel_choice_controls(self):
        e=t.exterior_probe();c=t.retained_choices_probe()
        self.assertEqual(e['integral_commutator_period'],2)
        self.assertEqual(e['missing_attachment_classes'],80)
        self.assertEqual(len(c['whole_diagonal_fibre']),4)
        self.assertTrue(c['parallel_control']['common_section_impossible'])


if __name__=='__main__': unittest.main()
