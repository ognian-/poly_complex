"""Independent bounded checks of the actual integral-curve presentation."""
import copy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import sympy as s

from theory301_hodge import rational_hodge, seed_support
from theory304_lattice import (
    SEED_TERMS, cycle_polynomial, degree, digest, exceptional_cycles,
    intersection, line_intersection, lines, modular_pivots, pack_matrix,
    presentation, primitive_presentation, receipt, reduce_field_terms,
    unpack_matrix, validate,
)


class IntegralCurvePresentation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.curves, cls.G = presentation(True)

    def test_seed_coefficients_reconstructed_by_actual_differentiation(self):
        a = s.Symbol('a')
        expected = {alpha: c*s.I*a**power for alpha, c, power in SEED_TERMS}
        self.assertEqual(seed_support('surface4'), expected)

    def test_line_polynomial_direct_jacobian_with_orientation(self):
        x = s.symbols('x0:4')
        eta = s.Symbol('eta')
        for m, slots in enumerate(((0,1,2,3), (0,2,1,3), (0,3,1,2))):
            a, b = 3, 5
            factors = []
            for i, j, power in ((slots[0],slots[1],a), (slots[2],slots[3],b)):
                factors += [x[i]-eta**power*x[j],
                            sum(x[i]**(7-r)*(eta**power*x[j])**r for r in range(8))]
            determinant = s.Matrix(factors).jacobian(x).det(method='domain-ge')
            determinant = s.rem(s.expand(determinant),eta**8+1,eta)
            actual = {tuple(e+1 for e in powers): c
                      for powers,c in s.Poly(determinant,*x).terms()}
            expected = {}
            for alpha, (c, a_power, e) in cycle_polynomial(('line',m,a,b)).items():
                self.assertEqual(a_power,0)
                expected[alpha] = s.rem(c*eta**e, eta**8+1, eta)
            self.assertEqual(actual,expected)

    def test_field_relations(self):
        self.assertEqual(reduce_field_terms([(1,4,0)]), (2,)+(0,)*15)
        self.assertEqual(reduce_field_terms([(1,2,0),(-1,0,2),(1,0,6)]), (0,)*16)
        self.assertEqual(reduce_field_terms([(1,0,8)]), (-1,)+(0,)*15)
        self.assertEqual(reduce_field_terms([(1,3,0),(-1,1,2),(1,1,6)]), (0,)*16)

    def test_complete_line_incidence(self):
        L = lines()
        self.assertEqual(len(set(L)),192)
        self.assertEqual(line_intersection(L[0],L[0]),-6)
        self.assertEqual(line_intersection(L[0],L[1]),1)
        self.assertEqual(line_intersection(L[0],L[9]),0)
        for i in range(192):
            row = self.G[i][:192]
            self.assertEqual(row.count(1),30)
            self.assertEqual(row.count(0),161)
            for j in range(i+1):
                self.assertEqual(row[j],line_intersection(L[i],L[j]))

    def test_native_curves_and_hyperplane(self):
        self.assertEqual(len(exceptional_cycles()),48)
        for i, curve in enumerate(self.curves):
            self.assertEqual(self.G[i][i], -6 if i<192 else -16)
            self.assertEqual(sum(self.G[i][j] for j in range(8)), degree(curve))
            self.assertTrue(all(self.G[i][j]>=0 for j in range(i)))
        self.assertEqual(sum(self.G[i][j] for i in range(8) for j in range(8)),8)
        for i in range(192,240):
            self.assertEqual(self.G[i][i]-2*8+8,-24)

    def test_all_character_support_and_ranks(self):
        linear = set().union(*(cycle_polynomial(c) for c in lines()))
        complete = set().union(*(cycle_polynomial(c) for c in self.curves))
        self.assertEqual((len(linear),len(complete)),(127,175))
        self.assertTrue(all(rational_hodge(alpha) for alpha in complete))
        orbit_blocks = []
        for c in exceptional_cycles()[::4]:
            orbit_blocks.append(set(cycle_polynomial(c))-linear)
        self.assertTrue(all(len(b)==4 for b in orbit_blocks))
        self.assertEqual(len(set().union(*orbit_blocks)),48)
        self.assertEqual(len(modular_pivots(self.G)),176)
        self.assertEqual(len(modular_pivots(primitive_presentation(True))),175)

    def test_integral_degree_kernel_not_rational_projection(self):
        G = primitive_presentation(True)
        self.assertEqual(len(G),239)
        self.assertTrue(all(G[i][i]%2==0 and G[i][i]<0 for i in range(239)))
        # Disjoint and meeting line differences have square -12 and -14.
        self.assertEqual(G[0][0],-14)
        self.assertEqual(G[8][8],-12)
        # Rational primitive projection of a line has nonintegral square.
        self.assertEqual(s.Rational(-6)-s.Rational(1,8),-s.Rational(49,8))

    def test_missing_volume_character_is_rejected(self):
        original = cycle_polynomial
        translated = exceptional_cycles()[1]
        def missing_det(c):
            p = original(c)
            return {alpha:(a,b,(e-2)%16) for alpha,(a,b,e) in p.items()} if c==translated else p
        with patch('theory304_lattice.cycle_polynomial',side_effect=missing_det):
            with self.assertRaisesRegex(ArithmeticError,'nonconstant'):
                intersection(translated,translated)

    def test_exact_literal_guards(self):
        for bad in (('line',True,1,1), ('line',0,2,1), ('line',0,1.0,1),
                    ['line',0,1,1], ('surface4',(0,1,1,3),0),
                    ('surface4',(0,1,2,3),True)):
            with self.assertRaises(ValueError): validate(bad)
        with self.assertRaises(ValueError): modular_pivots([[1]],15)

    def test_packed_matrix_digest_and_type_guards(self):
        packet = pack_matrix(self.G)
        self.assertEqual(unpack_matrix(packet), [list(row) for row in self.G])
        bad = copy.deepcopy(packet)
        bad['sha256'] = '0'*64
        with self.assertRaisesRegex(ValueError,'digest'): unpack_matrix(bad)
        bad = copy.deepcopy(packet)
        bad['columns'] = 239
        with self.assertRaisesRegex(ValueError,'shape'): unpack_matrix(bad)

    def test_frozen_receipt_matches_constructed_gram(self):
        path = Path(__file__).resolve().parents[1]/'theory304-integral-lattice.json'
        if not path.exists():
            self.skipTest('frozen receipt not installed yet')
        frozen = json.loads(path.read_text())
        self.assertEqual(unpack_matrix(frozen['gram']), [list(row) for row in self.G])
        self.assertEqual(frozen['gram_sha256'],digest(self.G))
        self.assertEqual(frozen['full_curve_lattice']['discriminant_factorization'],[[2,420]])
        self.assertEqual(frozen['primitive_full_curve_lattice']['discriminant_factorization'],[[2,423]])
        self.assertFalse(frozen['eight_saturation_proved'])
        self.assertFalse(frozen['integral_NS_generation_proved'])

    def test_receipt_guard_boundary(self):
        result = receipt()
        self.assertEqual(result['ordered_skew_pairs'],30912)
        self.assertFalse(result['primitive_short_vector_count']['enumerated_by_lattice_short_vector_solver'])
        self.assertTrue(result['contains_all_lines'])
        self.assertTrue(result['full_rank_NS_sublattice'])
        self.assertFalse(result['all_prime_isotropic_subgroups_tested'])
        self.assertEqual(result['automatic_promotions'],0)


if __name__ == '__main__':
    unittest.main()
