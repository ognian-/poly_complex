"""Receiver-pinned producer and guarded affine-cover component tests."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import sympy as s
import theory356_geometry as g


def pinned_equation():
    data = json.loads((g.ROOT/'theory329-scroll-receiver.json').read_text())
    variables = s.symbols('x0:6')
    return variables, s.sympify(data['integral_cubic'], locals=dict(zip(map(str, variables), variables)))


class ResidualProducer(unittest.TestCase):
    def test_actual_residual_and_integral_class_relation(self):
        out = g.construct(g.fixture())
        variables, polynomial = pinned_equation()
        point = tuple(map(F, out['point']))
        subs = dict(zip(variables, map(s.Rational, point)))
        self.assertEqual(polynomial.subs(subs), 0)
        for equation in out['ideal']:
            self.assertEqual(s.sympify(equation, locals=dict(zip(map(str, variables), variables))).subs(subs), 0)
        a, b, _, d, e, _ = point
        self.assertEqual(a*e-b*d, 3)  # This point is outside the original scroll.
        gram = s.Matrix([[3, 3], [3, 7]])
        vector = s.Matrix([[2, -1]])
        self.assertEqual(list(vector*gram), [3, -1])
        self.assertEqual((vector*gram*vector.T)[0], 7)
        self.assertEqual(out['coordinates_in_V'], ['2', '-1'])
        self.assertEqual(out['pairings'], ['3', '-1'])
        self.assertEqual(out['self_square'], '7')
        self.assertEqual(out['cycle_relation'], '[S]+[R]=2h^2 in CH^2(X)')
        self.assertEqual(s.Matrix([[1, 0], [0, 1], [2, -1]]).rank(), 2)
        self.assertEqual((out['rank_before'], out['rank_after']), (2, 2))
        self.assertIs(out['rank_growth'], False)
        self.assertIs(out['negative_pairing_is_excess_curve'], True)
        self.assertIs(out['native_arbitrary_cycle_class_solver'], False)

    def test_actual_standard_scroll_parameters_on_pinned_cubic(self):
        out = g.construct(g.fixture())
        transform = s.Matrix([[s.Rational(x) for x in row] for row in out['coordinate_change']])
        self.assertEqual(transform.det(), -3)
        variables, polynomial = pinned_equation()
        tested = 0
        for u, v, a, b in product((0, 1, -2), repeat=4):
            if not (u or v) or not (a or b):
                continue
            standard = s.Matrix([v*a*a, v*a*b, v*b*b, u*a, u*b])
            if standard == s.zeros(5, 1):
                continue
            original = tuple(transform.inv()*standard)+(s.Integer(0),)
            subs = dict(zip(variables, original))
            self.assertEqual(polynomial.subs(subs), 0)
            for equation in out['ideal']:
                self.assertEqual(s.sympify(equation, locals=dict(zip(map(str, variables), variables))).subs(subs), 0)
            tested += 1
        self.assertEqual(tested, 64)
        scaled = g.fixture(); scaled['point'] = ['6', '0', '0', '4', '2', '0']
        self.assertEqual(g.construct(scaled)['coordinates_in_V'], ['2', '-1'])

    def test_wrong_sign_changed_cubic_and_characteristic_two_hostiles(self):
        variables, polynomial = pinned_equation()
        x0, x1, x2, x3, x4, _ = variables
        l2 = -x1-2*x2+x3-2*x4
        l3 = x0-2*x1+2*x2-2*x3+x4
        wrong_sign_point = dict(zip(variables, (1, 1, 1, 0, -2, 0)))
        self.assertEqual((x0*l2+x1*l3).subs(wrong_sign_point), 0)
        self.assertEqual((x0*l2-x1*l3).subs(wrong_sign_point), 2)
        # A point on S but outside R is the correct membership rejection.
        packet = g.fixture(); packet['point'] = ['0', '0', '1', '0', '0', '0']
        with self.assertRaisesRegex(ValueError, 'actual residual scroll'):
            g.construct(packet)
        self.assertEqual((polynomial+x0**3).subs(dict(zip(variables, (3, 0, 0, 2, 1, 0)))), 27)
        a, b, u, v = s.symbols('a b u v')
        D = u*(a*a-4*a*b+b*b)+2*v*b*b*(b-2*a)
        self.assertEqual(s.Poly(D-u*(a+b)**2, a, b, u, v, modulus=2).as_expr(), 0)
        self.assertIn('char0', g.construct(g.fixture())['curve_characteristic'])

    def test_receiver_digest_rejects_changed_equation_before_construction(self):
        original = json.loads((g.ROOT/'theory329-scroll-receiver.json').read_text())
        original['integral_cubic'] += '+x0^3'
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'theory329-scroll-receiver.json').write_text(json.dumps(original))
            with patch.object(g, 'ROOT', root), self.assertRaisesRegex(ValueError, 'stale exact cubic receiver'):
                g.construct(g.fixture())


class AffineCubeCover(unittest.TestCase):
    def test_literal_torus_point_cubing_etale_basis_and_marking(self):
        out = g.construct(g.fixture('affine-cube-cover'))
        point, image = tuple(map(F, out['point'])), tuple(map(F, out['image']))
        self.assertEqual(point, (F(-8), F(-7), F(5), F(9)))
        self.assertEqual(sum(z**3 for z in point), -1)
        self.assertEqual(image, tuple(z**3 for z in point))
        self.assertEqual(sum(image), -1)
        self.assertTrue(all(3*z*z for z in point))
        exponents = set(map(tuple, out['algebra_basis_exponents']))
        self.assertEqual(exponents, set(product(range(3), repeat=4)))
        self.assertEqual(len(exponents), 81)
        self.assertEqual(out['finite_etale_degree'], 81)
        self.assertNotEqual(out['finite_etale_degree'], 27)
        self.assertEqual(out['marked_pi1_image'], '3Z^4')
        self.assertEqual(out['image_lattice_scales'], dict(H1=3, H2=9, ambient_H3=27))
        self.assertEqual(out['coordinate_log_identity'], 'p* dlog(w_i)=3 dlog(z_i)')

    def test_skeletal_counts_integral_split_and_native_comparison_boundaries(self):
        out = g.construct(g.fixture('affine-cube-cover'))
        self.assertEqual(out['abstract_lifted_cells'], [81, 324, 486, 324])
        self.assertEqual(out['abstract_betti'], [1, 4, 6, 84])
        self.assertEqual(sum((-1)**k*n for k, n in enumerate(out['abstract_lifted_cells'])), -81)
        self.assertEqual(sum((-1)**k*n for k, n in enumerate(out['abstract_betti'])), -81)
        self.assertEqual(out['extra_H3_kernel_rank'], 81-1)
        self.assertEqual(out['C4'], 0)
        self.assertIs(out['deck_equivariant_integral_H3_splitting'], False)
        self.assertIs(out['native_affine_chain_map'], False)
        self.assertIs(out['cell_metric_comparison'], False)
        self.assertIs(out['general_period_adapter'], False)
        # Inserting all ambient four-cells kills the extra80 classes.
        self.assertEqual(out['abstract_betti'][3]-out['extra_H3_kernel_rank'], 4)
        self.assertNotEqual(out['abstract_betti'][3], 4)

    def test_zero_coordinate_or_wrong_cubic_point_fails(self):
        for point in (['0', '-7', '5', '9'], ['-8', '-7', '5', '8'], ['0']*4):
            packet = g.fixture('affine-cube-cover'); packet['point'] = point
            with self.subTest(point=point), self.assertRaisesRegex(ValueError, 'named torus affine cubic'):
                g.construct(packet)


class GeometricGuards(unittest.TestCase):
    def test_runtime_wrapper_preserves_input_and_scoped_geometry(self):
        self.assertEqual(g.MODES, ('residual-scroll', 'affine-cube-cover'))
        for mode in g.MODES:
            with self.subTest(mode=mode):
                packet = g.fixture(mode)
                original = deepcopy(packet)
                received = g.receive_packet(packet)
                self.assertIs(received['accepted'], True)
                self.assertEqual(received['automatic_promotions'], 0)
                result = received['analysis']['result']
                self.assertEqual(result['output_sort'], g.OUTPUT_SORT)
                self.assertEqual(result['mode'], mode)
                self.assertEqual(result['automatic_promotions'], 0)
                self.assertIs(result['full_rational_hodge_exhaustion'], False)
                self.assertIs(result['standing_octic_target'], False)
                frozen = deepcopy(received)
                packet['point'][0] = '0'
                packet['requested_claim'] = 'changed-after-call'
                packet['automatic_promotions'] = 1
                self.assertEqual(received, frozen)
                self.assertEqual(received['analysis']['input'], original)
        packet = g.fixture(); packet['requested_claim'] = 'hodge-theorem'
        with self.assertRaisesRegex(ValueError, 'changed requested_claim'):
            g.receive_packet(packet)

    def test_hodge_claim_domain_receiver_and_field_guards(self):
        for mode in ('residual-scroll', 'affine-cube-cover'):
            out = g.construct(g.fixture(mode))
            self.assertIs(out['full_rational_hodge_exhaustion'], False)
            self.assertIs(out['standing_octic_target'], False)
            for key, value in {'schema': 'other', 'receiver': 'generic-smooth-cubic',
                               'coefficient': 'F2', 'comparison': 'native-period-identification',
                               'requested_claim': 'hodge-theorem', 'automatic_promotions': True}.items():
                packet = g.fixture(mode); packet[key] = value
                with self.subTest(mode=mode, key=key), self.assertRaises(ValueError):
                    g.construct(packet)
        bad = g.fixture(); bad['mode'] = 'arbitrary-variety'
        # Use the matching literal cover fields, so it reaches the named-mode guard.
        bad['receiver'] = 'affine-cube-cover/char0'
        with self.assertRaisesRegex(ValueError, 'named geometric mode'):
            g.construct(bad)

    def test_exact_fields_point_arity_and_projective_zero_guards(self):
        for bad in (None, [], {**g.fixture(), 'budget': 100},
                    {k: v for k, v in g.fixture().items() if k != 'requested_claim'}):
            with self.subTest(packet=bad), self.assertRaisesRegex(ValueError, 'literal geometric producer fields'):
                g.construct(bad)
        for mode in ('residual-scroll', 'affine-cube-cover'):
            for bad in ([], tuple(g.fixture(mode)['point']), g.fixture(mode)['point'][:-1]):
                packet = g.fixture(mode); packet['point'] = bad
                with self.subTest(mode=mode, point=bad), self.assertRaisesRegex(ValueError, 'point arity'):
                    g.construct(packet)
        packet = g.fixture(); packet['point'] = ['0']*6
        with self.assertRaisesRegex(ValueError, 'actual residual scroll'):
            g.construct(packet)

    def test_canonical_rational_coordinates_and_exact_bit_budget(self):
        for mode in ('residual-scroll', 'affine-cube-cover'):
            for bad in (0, True, '03', '6/2', '3.0', ' 3', 'bad', '1/0',
                        str(2**32), '1/'+str(2**32), '0'*65):
                packet = g.fixture(mode); packet['point'][0] = bad
                with self.subTest(mode=mode, value=bad), self.assertRaises(ValueError):
                    g.construct(packet)


if __name__ == '__main__':
    unittest.main()
