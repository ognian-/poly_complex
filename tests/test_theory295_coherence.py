"""All-arity recursion, independently checked equations and hostile guards."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'apoly'))
import theory295_coherence as c
import theory290_coherence as forms


class AllArityComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = c.build_report(progress=lambda x: print(x, flush=True))

    def test_complete_interval_and_symbolic_constructor_receipt(self):
        self.assertIsNone(self.report['mathematical_arity_bound'])
        self.assertEqual(self.report['complete_cone_basis_checks'], 10)
        for n in (6, 7):
            self.assertEqual(self.report['interval'][str(n)]['directed_morphism_checks'], 2*3**n)
        saved = ROOT/'theory295-coherence.json'
        if saved.exists():
            self.assertEqual(json.loads(saved.read_text())['validation'], self.report)

    def test_interval_arities_not_a_sixth_table(self):
        u = c.basis(1)[2]
        for n in (8, 9, 10):
            self.assertEqual(c.f(*((u,)*n)).values, (Q(1, factorial(n)),))
            self.assertEqual(c.inverse_f(*((u,)*n)).values, (Q((-1)**(n+1), n),))

    def test_supplied_arity_budget_and_receiver_guards(self):
        value = {'dimension': 1, 'direction': 'whitney-to-aw', 'arity_cap': 8,
                 'inputs': [{'degree': 1, 'values': [1]} for _ in range(8)]}
        self.assertEqual(c.service(value)['values'], ['1/40320'])
        for cap in (True, 0, 13):
            with self.assertRaises(ValueError):
                c.service({**value, 'arity_cap': cap})
        with self.assertRaises(ValueError):
            c.service({**value, 'arity_cap': 7})
        for bad in (True, 0.5, '1/0', 10**7):
            hostile = {**value, 'inputs': [{'degree': 1, 'values': [bad]}]}
            with self.assertRaises(ValueError):
                c.service(hostile)
        with self.assertRaises(ValueError):
            c.service({**value, 'dimension': 3})
        with self.assertRaises(ValueError):
            c.service({**value, 'direction': 'strict-magma'})

    def test_native_sphere_gluing_all_arity(self):
        k = c.frozen.SPHERE
        for n in (6, 7, 8):
            args = tuple(c.GlobalCochain(k, 1, tuple(Q(j+i+1, i+2) for j in range(6))) for i in range(n))
            for reverse in (False, True):
                operation = c.inverse_f if reverse else c.f
                result = c.global_f(*args, inverse=reverse)
                for face in k.facets:
                    self.assertEqual(result.restrict(face), operation(*(a.restrict(face) for a in args)))
        with self.assertRaisesRegex(ValueError, 'common-face mismatch'):
            c.glue(c.Complex(((0, 1, 2), (1, 2, 3))),
                   (c.Cochain(2, 1, (0, 0, 1)), c.Cochain(2, 1, (0, 0, 0))))

    def test_augmentation_and_opposite_orientation_boundary(self):
        # Every higher component has zero degree-zero output, including dense
        # simplex cochains; hence every vertex augmentation is respected.
        e = c.basis(2)
        for n in (6, 7, 8):
            args = (e[0],)+(e[3],)*(n-1)
            self.assertTrue(c.f(*args).is_zero())
            self.assertTrue(c.inverse_f(*args).is_zero())
        self.assertEqual(self.report['orientation_reversal_hostile']['pullback_f2_u_u'], ['-1/2'])
        self.assertEqual(self.report['orientation_reversal_hostile']['f2_pullbacks'], ['1/2'])

    def test_new_all_polynomial_triangle_proof_kernels(self):
        # Beyond the inherited degree-three bound: exact Stokes/decomposition
        # kernels used in the written arbitrary-polynomial proof.
        count = 0
        for total in (4, 5, 6):
            for a in range(total+1):
                powers = (a, total-a)
                for wedge in ((), (0,), (1,), (0, 1)):
                    alpha = forms.monomial_form(2, powers, wedge)
                    h = forms.dupont(alpha)
                    self.assertEqual(h.d()+forms.dupont(alpha.d()), alpha-forms.whitney(forms.integration(alpha)))
                    self.assertTrue(forms.dupont(h).is_zero())
                    self.assertTrue(forms.integration(h).is_zero())
                    if len(wedge) == 1:
                        for i, j in ((0, 1), (0, 2), (1, 2)):
                            edge_value = forms.integration(alpha).values[((0, 1), (0, 2), (1, 2)).index((i, j))]
                            lhs = forms.vertex_homotopy(forms.vertex_homotopy(alpha.d(), i), j)
                            rhs = forms.vertex_homotopy(alpha, j)-forms.vertex_homotopy(alpha, i)+forms.constant(2, edge_value)
                            self.assertEqual(lhs, rhs)
                    if len(wedge) == 2:
                        big = forms.vertex_homotopy(forms.vertex_homotopy(alpha, 0), 1)
                        big = big-forms.vertex_homotopy(forms.vertex_homotopy(alpha, 0), 2)
                        big = big+forms.vertex_homotopy(forms.vertex_homotopy(alpha, 1), 2)
                        self.assertEqual(big, forms.constant(2, forms.integration(alpha).values[0]))
                    count += 1
        self.assertEqual(count, 72)


if __name__ == '__main__':
    unittest.main()
