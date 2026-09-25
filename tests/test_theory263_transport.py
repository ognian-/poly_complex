import unittest
from copy import deepcopy

from theory263_transport import *


class TransportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = transport(fixture(4))

    def test_strict_interchange_all_contraction_data(self):
        self.assertTrue(all(self.receipt['strict_interchange'].values()))

    def test_nonzero_initial_and_transferred_target(self):
        self.assertTrue(self.receipt['nonzero_base_H_differential'])
        self.assertTrue(self.receipt['nonzero_transferred_H_differential'])
        self.assertTrue(self.receipt['transferred_H_differential_changed'])

    def test_independent_rational_linear_solve(self):
        self.assertTrue(all(self.receipt['independent_gauss_jordan_stage_comparison'].values()))

    def test_roos_correction_and_higher_t_terms(self):
        self.assertTrue(self.receipt['nonzero_Roos_degree_minus_two'])
        self.assertTrue(self.receipt['higher_t_homotopy_coefficients'])
        self.assertTrue(self.receipt['hostile_residuals']['omitted_Roos_correction']['coefficients'])

    def test_wrong_totalization_sign_detected(self):
        self.assertTrue(self.receipt['hostile_residuals']['wrong_second_column_sign_square']['coefficients'])

    def test_supplied_homotopy_not_merely_strict_naturality(self):
        b = self.receipt['bond_homotopy']
        self.assertTrue(all(b['checks'].values()))
        self.assertTrue(b['nonzero_stage_homotopy'])
        self.assertTrue(b['nonzero_compressed_homotopy'])
        self.assertTrue(b['nonzero_inclusion_homotopy'])
        self.assertTrue(b['inclusion_square_residual']['coefficients'])

    def test_precision_compatibility(self):
        lower = transport(fixture(2))
        for branch in ('stage', 'stage_then_roos', 'roos_then_filtered_transfer'):
            for key in ('d','e','i','p','h'):
                high = deepcopy(self.receipt[branch][key])
                high['coefficients'] = [v for v in high['coefficients'] if v['t'] < 2]
                self.assertEqual(lower[branch][key], high)

    def test_zero_precision_rejected(self):
        p = fixture(); p['precision'] = 0
        with self.assertRaises(GuardError): transport(p)

    def test_topology_not_inferred(self):
        p = fixture(); p['topology'] = 'bounded-product'
        with self.assertRaises(GuardError): transport(p)

    def test_coefficient_not_coerced(self):
        p = fixture(); p['coefficient'] = 'Z[[t]]'
        with self.assertRaises(GuardError): transport(p)

    def test_base_target_chain_guard(self):
        p = fixture(); p['e'][1][0] = '2'
        with self.assertRaises(GuardError): transport(p)

    def test_normalization_guard(self):
        p = fixture(); p['h'][0][2] = '1'
        with self.assertRaises(GuardError): transport(p)

    def test_constant_bond_change_not_t_small(self):
        p = fixture()
        for j in range(8):
            p['bond'][0][j][j] = str(Q(p['bond'][0][j][j])+1)
        with self.assertRaisesRegex(GuardError, 'bond change.*positive t-gain'): transport(p)

    def test_bad_bond_rejected_before_jet(self):
        p = fixture(1); p['bond'][-1][0][0] = '17'
        with self.assertRaisesRegex(GuardError, 'exact perturbed bond'): transport(p)

    def test_high_order_square_rejected_at_precision_one(self):
        p = fixture(1); p['delta'][-1][2][0] = '19'
        with self.assertRaisesRegex(GuardError, 'exact all-degree perturbed square'): transport(p)

    def test_constant_perturbation_is_not_t_gain(self):
        p = fixture(); p['delta'][0] = deepcopy(p['d'])
        # May also fail exact square; guard direct Neumann independently below.
        with self.assertRaises(GuardError): transport(p)
        with self.assertRaisesRegex(GuardError, 'positive t-gain'):
            neumann(ident(2, 3), 't-gain')

    def test_column_nilpotence_is_not_t_gain(self):
        a = Jet(constant(matrix([[0,0],[1,0]],2,2)), 3)
        self.assertEqual(neumann(a, 'two-column'), ident(2,3)-a)
        with self.assertRaises(GuardError): neumann(a, 't-gain')

    def test_non_nilpotent_column_return_rejected(self):
        with self.assertRaises(GuardError): neumann(ident(2,3), 'two-column')

    def test_bond_homotopy_degree_guard(self):
        p = fixture(); p['bond_homotopy'][1][0][0] = '1'
        with self.assertRaises(GuardError): transport(p)

    def test_supplied_bond_homotopy_equality_not_assumed(self):
        p = fixture(1); p['bond_homotopy'][1][4][6] = '2'
        with self.assertRaisesRegex(GuardError, 'supplied bond-homotopy equality'): transport(p)

    def test_no_automatic_native_promotion(self):
        self.assertEqual(self.receipt['automatic_promotions'],0)
        self.assertFalse(self.receipt['solid_realization_verified'])
        self.assertFalse(self.receipt['ordinary_limit_equivalence'])
        self.assertFalse(self.receipt['lean_verified'])


if __name__ == '__main__':
    unittest.main()
