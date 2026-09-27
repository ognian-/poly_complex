"""Exhaustive fifth comparison, inverse, face and length-five bar audits."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'apoly'))
import theory294_coherence as c
from theory290_coherence import associator


class FifthComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = c.build_report()

    def test_complete_native_audit(self):
        for n in (1, 2):
            local = self.report['local'][str(n)]
            self.assertEqual(local['arity5_basis_tuples'], len(c.basis(n))**5)
            self.assertEqual(local['morphism_checks'], 2*len(c.basis(n))**5)
            self.assertEqual(local['two_sided_inverse_checks'], 2*len(c.basis(n))**5)
        self.assertEqual(self.report['local']['1']['linear_solver']['rank'], 1)
        self.assertEqual(self.report['local']['2']['directed_edge_naturality_checks'], 6*7**5)
        count = 2*sum(3**i+7**i for i in range(1, 6))
        for key in ('chain_map_checks', 'two_sided_inverse_checks', 'differential_square_checks', 'deconcatenation_checks'):
            self.assertEqual(self.report['truncated_bar'][key], count)
        self.assertEqual(self.report['strict_unit_arity5_checks'], 10*(3**4+7**4))
        saved = ROOT/'theory294-coherence.json'
        if saved.exists():
            self.assertEqual(json.loads(saved.read_text()), json.loads(json.dumps(self.report)))

    def test_interval_independent_scalar_inverse(self):
        e0, _, u = c.basis(1)
        self.assertEqual(c.f(u, u, u, u, u).values, (Q(1, 120),))
        self.assertEqual(c.inverse_f(u, u, u, u, u).values, (Q(1, 5),))
        # Independent scalar composition: exp(t)-1 and log(1+t), through degree5.
        f = {1: Q(1), 2: Q(1, 2), 3: Q(1, 6), 4: Q(1, 24), 5: Q(1, 120)}
        g = {n: Q((-1)**(n+1), n) for n in range(1, 6)}
        for outer, inner in ((f, g), (g, f)):
            total = Q(0)
            for cuts in c.compositions(5):
                term = outer[len(cuts)]
                for size in cuts:
                    term *= inner[size]
                total += term
            self.assertEqual(total, 0)
        self.assertEqual(c.morphism_residual((e0, u, u, u, u), omit_highest=True).values, (Q(1, 120),))
        self.assertTrue(c.morphism_residual((e0, u, u, u, u)).is_zero())
        self.assertEqual(c.zero_sixth_extension_residual((e0, u, u, u, u, u)).values, (Q(1, 720),))

    def test_all_frozen_lower_components(self):
        for n in (1, 2):
            for arity in range(1, 5):
                for args in product(c.basis(n), repeat=arity):
                    self.assertEqual(c.f(*args), c.parent.f(*args))
                    self.assertEqual(c.inverse_f(*args), c.parent.inverse_f(*args))

    def test_dense_triangle_and_face_mismatch(self):
        args = (c.Cochain(2, 0, (Q(2, 3), -4, 7)), c.Cochain(2, 1, (2, Q(-1, 3), 5)),
                c.Cochain(2, 1, (Q(1, 5), -2, 4)), c.Cochain(2, 2, (Q(4, 5),)),
                c.Cochain(2, 2, (Q(8, 9),)))
        for inverse in (False, True):
            self.assertTrue(c.morphism_residual(args, inverse=inverse).is_zero())
            self.assertTrue(c.composition_residual(args, reverse=inverse).is_zero())
        k = c.Complex(((0, 1, 2), (1, 2, 3)))
        with self.assertRaisesRegex(ValueError, 'common-face mismatch'):
            c.glue(k, (c.Cochain(2, 1, (0, 0, 1)), c.Cochain(2, 1, (0, 0, 0))))

    def test_literal_services_and_bounds(self):
        packet = {'dimension': 1, 'direction': 'whitney-to-aw',
                  'inputs': [{'degree': 1, 'values': [1]} for _ in range(5)]}
        self.assertEqual(c.service(packet)['higher_map_values'], ['1/120'])
        packet['direction'] = 'aw-to-whitney'
        self.assertEqual(c.service(packet)['higher_map_values'], ['1/5'])
        for bad in (True, 0.5, '1/0', 10**7):
            packet['inputs'][0]['values'] = [bad]
            with self.assertRaises(ValueError):
                c.service(packet)
        with self.assertRaisesRegex(ValueError, 'word-length'):
            c.bar_map(1, {(2,)*6: Q(1)})
        with self.assertRaises(ValueError):
            c.service({'dimension': 3, 'direction': 'whitney-to-aw', 'inputs': []})

    def test_real_sphere_and_all_shared_edges(self):
        packet = {'receiver': c.SPHERE_RECEIVER, 'direction': 'whitney-to-aw',
                  'inputs': [{'degree': 1, 'values': [1]*6} for _ in range(5)]}
        self.assertEqual(c.sphere_service(packet)['values'], ['1/120']*6)
        packet['direction'] = 'aw-to-whitney'
        self.assertEqual(c.sphere_service(packet)['values'], ['1/5']*6)
        for facet in c.SPHERE.facets:
            for weights in ((Q(1, 3),)*3, (1, 0, 0), (0, Q(1, 2), Q(1, 2))):
                point = c.sphere_chart(facet, weights)
                self.assertGreater(point['normalizing_square'], 0)
                self.assertEqual(sum(x*x for x in point['numerator']), point['normalizing_square'])
        for left in c.SPHERE.facets:
            for right in c.SPHERE.facets:
                shared = tuple(sorted(set(left)&set(right)))
                if len(shared) == 2:
                    for t in (Q(0), Q(2, 5), Q(1)):
                        weights = {shared[0]: 1-t, shared[1]: t}
                        self.assertEqual(c.sphere_chart(left, [weights.get(i, 0) for i in left]),
                                         c.sphere_chart(right, [weights.get(i, 0) for i in right]))
        args = tuple(c.GlobalCochain(c.SPHERE, 1, tuple(Q(j+i+1, i+2) for j in range(6))) for i in range(5))
        for inverse in (False, True):
            result = c.global_f(*args, inverse=inverse)
            for facet in c.SPHERE.facets:
                operation = c.inverse_f if inverse else c.f
                self.assertEqual(result.restrict(facet), operation(*(a.restrict(facet) for a in args)))
        for bad in ((0, 0, 0), (1, 1, -1), (0.5, 0.5, 0)):
            with self.assertRaises(ValueError):
                c.sphere_chart((0, 1, 2), bad)
        packet['receiver'] = 'complex-algebraic-sphere-scheme'
        with self.assertRaises(ValueError):
            c.sphere_service(packet)

    def test_strict_etp_boundary(self):
        e0, _, u = c.basis(1)
        self.assertEqual(associator(e0, e0, u).values, (Q(1, 4),))
        self.assertFalse(self.report['strict_magma_transport'])
        self.assertEqual(self.report['ETP_boundary']['new_ETP_edges'], 0)


if __name__ == '__main__':
    unittest.main()
