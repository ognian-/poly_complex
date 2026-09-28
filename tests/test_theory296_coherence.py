"""Independent equations, exact polynomial identities and completion guards."""
from fractions import Fraction as Q
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'apoly'))
import theory296_coherence as c


class HigherSimplexComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = c.build_report(progress=lambda row: print(row, flush=True))

    def test_complete_new_dimension_bases(self):
        self.assertEqual(self.report['complete_bases']['3:2']['basis_tuples'], 225)
        self.assertEqual(self.report['complete_bases']['3:3']['basis_tuples'], 3375)
        self.assertEqual(self.report['complete_bases']['4:2']['basis_tuples'], 961)
        self.assertIsNone(self.report['mathematical_dimension_bound'])

    def test_polynomial_contraction_is_normalized_and_face_natural(self):
        self.assertEqual(self.report['polynomial_contraction_monomials'], 72)
        self.assertEqual(self.report['polynomial_face_checks'], 336)
        self.assertEqual(self.report['cone_basis_checks_dimensions_0_to_6'], 247)
        # Preserve the actual old polynomial contraction rather than replacing its gauge.
        for n in (1, 2):
            for degree in range(n+1):
                for wedge in c.p.simplices(n-1, degree-1) if degree else ((),):
                    a = c.p.monomial_form(n, (2,)+(0,)*(n-1), wedge)
                    self.assertEqual(c.homotopy(a), c.p.dupont(a))

    def test_old_seed_and_actual_fourth_component(self):
        for n in (1, 2):
            args = (c.basis(n)[n+1],)*6
            self.assertEqual(c.f(*args), c._old_value(c.old.f, args))
            self.assertEqual(c.inverse_f(*args), c._old_value(c.old.inverse_f, args))
        self.assertEqual(self.report['tetrahedron_arity4_fixtures'], 3)
        self.assertEqual(self.report['strict_unit_checks'], 36)

    def test_coefficient_adic_completion_and_truncation(self):
        self.assertTrue(self.report['adic']['two_sided_inverse'])
        self.assertFalse(self.report['adic']['original_operations_rescaled'])
        jet = [{(): Q(1)}, {(4, 14): Q(2, 3)}, {(4, 4, 14): Q(1, 7)}]
        full = c.adic_jet(3, jet, 3)
        self.assertEqual(c.adic_jet(3, jet[:2], 2), full[:2])
        self.assertEqual(c.adic_jet(3, full, 3, True), jet)
        for bad in (True, 0, 33):
            with self.assertRaises(ValueError):
                c.adic_jet(3, jet, bad)
        with self.assertRaises(ValueError):
            c.adic_jet(3, jet, 2)
        with self.assertRaises(ValueError):
            c.adic_jet(3, [[], {}], 2)
        for bad in (True, 0.5, '1/0'):
            with self.assertRaises(ValueError):
                c.adic_jet(3, [{(): bad}], 1)
        for bad in (True, -1, 0.5):
            with self.assertRaises(ValueError):
                c.adic_jet(bad, [{}], 1)
        with self.assertRaises(ValueError):
            c.bar_map(3, {}, inverse=1)

    def test_actual_mixed_dimensional_gluing(self):
        facets = ((0, 1, 2, 3), (1, 2, 3, 4), (0, 4))
        # Restrict globally labelled degree-one inputs; every facet gets native data.
        first, second = [], []
        for face in facets:
            edges = [tuple(face[j] for j in e) for e in c.simplices(len(face)-1, 1)]
            first.append(c.Cochain(len(face)-1, 1, tuple(Q(a+b+1) for a, b in edges)))
            second.append(c.Cochain(len(face)-1, 1, tuple(Q(2*a-b, 3) for a, b in edges)))
        for op in (c.f, c.inverse_f):
            outputs = tuple(op(a, b) for a, b in zip(first, second))
            glued = c.glue_outputs(facets, outputs)
            self.assertIn((1, 2), glued)
            broken = list(outputs)
            broken[1] = broken[1]+c.Cochain(3, 1, (1, 0, 0, 0, 0, 0))
            with self.assertRaisesRegex(ValueError, 'common-face mismatch'):
                c.glue_outputs(facets, broken)

    def test_service_native_receiver_and_budget_guards(self):
        value = {'dimension': 3, 'inputs': [{'degree': 1, 'values': [1, 0, 0, 0, 0, 0]},
                                           {'degree': 3, 'values': [1]}],
                 'direction': 'whitney-to-aw', 'arity_cap': 2, 'dimension_cap': 3,
                 'receiver': 'finite-ordered-rational-simplex'}
        answer = c.service(value)
        self.assertTrue(answer['morphism_residual_zero'])
        self.assertFalse(answer['naive_word_product_completion'])
        self.assertEqual(answer['automatic_promotions'], 0)
        for update in ({'dimension': True}, {'dimension_cap': 2}, {'arity_cap': 1},
                       {'arity_cap': True}, {'dimension_cap': 5}, {'receiver': 'geometric-partial-cochains'},
                       {'direction': 'strict-magma'}):
            with self.assertRaises(ValueError):
                c.service({**value, **update})
        for bad in (True, 0.5, '1/0', 10**7):
            with self.assertRaises(ValueError):
                c.service({**value, 'inputs': [{'degree': 3, 'values': [bad]}]})


if __name__ == '__main__':
    unittest.main()
