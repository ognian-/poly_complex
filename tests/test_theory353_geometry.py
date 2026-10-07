"""Independent focused checks for global forms and actual higher maps."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as F
import json
import unittest

import theory352_geometry as previous
import theory353_geometry as g


def factor_key(vertices):
    if all(v[0] == 0 for v in vertices): return ('pole', 0)
    if all(v[0] == 1 for v in vertices): return ('pole', 1)
    shift = vertices[0][2].numerator//vertices[0][2].denominator
    return ('affine-map', tuple(v[0] for v in vertices),
            tuple(v[1] for v in vertices), tuple(v[2]-shift for v in vertices))


def full_key(factors):
    return (len(factors[0])-1, *(factor_key(factor) for factor in factors))


def collect(chain):
    out = defaultdict(int)
    for c, factors in chain: out[full_key(factors)] += c
    return {key: c for key, c in out.items() if c}


def boundary(chain):
    out = defaultdict(int)
    for c, factors in chain:
        for i in range(len(factors[0])):
            face = tuple(f[:i]+f[i+1:] for f in factors)
            out[full_key(face)] += c*(-1)**i
    return {key: c for key, c in out.items() if c}


def expand(terms):
    """Recursive paths, independently of production combinations/shuffle code."""
    out = []
    for c, first, second in terms:
        for d, a in first:
            for e, b in second:
                def walk(i, j, sign, left, right):
                    if i == len(a)-1 and j == len(b)-1:
                        out.append((c*d*e*sign, (tuple(left), tuple(right))))
                        return
                    if i < len(a)-1:
                        walk(i+1, j, sign*(-1)**j, left+[a[i+1]], right+[b[j]])
                    if j < len(b)-1:
                        walk(i, j+1, sign, left+[a[i]], right+[b[j+1]])
                walk(0, 0, 1, [a[0]], [b[0]])
    return tuple(out)


def factor_boundary(chain):
    return tuple((c*(-1)**i, v[:i]+v[i+1:]) for c, v in chain for i in range(len(v)))


def tensors(terms):
    out = defaultdict(int)
    for c, a, b in terms:
        for d, av in a:
            for e, bv in b:
                out[(len(av)-1, factor_key(av), len(bv)-1, factor_key(bv))] += c*d*e
    return {key: c for key, c in out.items() if c}


def tensor_boundary(terms):
    out = []
    for c, a, b in terms:
        if not a or not b: continue
        out += [(c, factor_boundary(a), b),
                (c*(-1)**(len(a[0][1])-1), a, factor_boundary(b))]
    return tuple(out)


def hprime(k, t): return F(k)*t**(k-1)/(1+t**k)-F(k)/(1+t)


def hsecond(k, t):
    if k == 1: return F(0)
    return F(k)*((k-1)*t**(k-2)-t**(2*k-2))/(1+t**k)**2+F(k)/(1+t)**2


def eta_density(k, t): return F(k*k)*t**(k-1)/(1+t**k)**2


def complex_power(x, y, k):
    real, imag = F(1), F(0)
    for _ in range(k): real, imag = real*x-imag*y, real*y+imag*x
    return real, imag


class QuadricGlobalFormComparison(unittest.TestCase):
    def test_global_chart_gluing_and_strict_positive_log_composition(self):
        for k in (1, 2, 3, 9):
            for t in (F(1, 3), F(1), F(5, 2)):
                argument = (1+t**k)/(1+t)**k
                self.assertGreater(argument, 0)
                self.assertEqual(argument, (1+t**(-k))/(1+1/t)**k)
                self.assertEqual(hprime(k, 1/t), -t*t*hprime(k, t))
                self.assertEqual(eta_density(k, t), eta_density(k, 1/t)/t**2)
        for inner, outer in ((1, 3), (2, 3), (3, 2)):
            for t in (F(0), F(1, 3), F(2)):
                self.assertEqual(g.potential_argument(inner*outer, t),
                    g.potential_argument(outer, t**inner)*g.potential_argument(inner, t)**outer)
                self.assertEqual(hprime(inner*outer, t),
                    inner*t**(inner-1)*hprime(outer, t**inner)+outer*hprime(inner, t))

    def test_actual_local_derivative_and_holomorphic_metric_pullback(self):
        for k in (1, 2, 3, 9):
            for x, y in ((F(0), F(0)), (F(1, 2), F(1, 3)), (F(2), F(-1))):
                coords = g.variables((x, y, F(0), F(0)))
                t = x*x+y*y
                du = g.exterior_derivative(g.u_form(k, 0, coords))
                expected = hprime(k, t)+t*hsecond(k, t)
                self.assertEqual(du[(0, 1)].value, expected)
                self.assertEqual(expected, eta_density(k, t)-k/(1+t)**2)
                a, b = complex_power(x, y, k)
                c, d = complex_power(x, y, k-1)
                jacobian = k*k*(c*c+d*d)
                self.assertEqual(jacobian/(1+a*a+b*b)**2, eta_density(k, t))
                if k > 1 and t == 0:
                    self.assertEqual(jacobian, 0)
                    self.assertEqual(eta_density(k, t), 0)
        self.assertEqual(eta_density(1, F(0)), 1)

    def test_product_primitive_has_actual_top_form_boundary_and_sign(self):
        point = (F(1, 2), F(1, 3), F(2, 3), F(-1, 4))
        coords = g.variables(point)
        first_t, second_t = point[0]**2+point[1]**2, point[2]**2+point[3]**2
        m, n = 2, 3
        target = eta_density(m, first_t)*eta_density(n, second_t)-m*n/((1+first_t)**2*(1+second_t)**2)
        derivative = g.exterior_derivative(g.w_form((m, n), coords))[(0, 1, 2, 3)].value
        self.assertEqual(derivative, target)
        wrong = g._add_forms(g.wedge(g.u_form(m, 0, coords), g.eta_form(1, coords, n)),
                            g._scale_form(g.wedge(g.eta_form(0, coords), g.u_form(n, 1, coords)), -m))
        self.assertNotEqual(g.exterior_derivative(wrong)[(0, 1, 2, 3)].value, target)

    def test_actual_two_form_composition_and_higher_coherence(self):
        for point in ((F(1, 2), F(1, 3), F(2, 3), F(-1, 4)), (F(0), F(0), F(1), F(1, 3))):
            result = g.form_comparison((2, 3), (3, 2), (2, 1), point)
            self.assertTrue(result['composition_derivative_matches'])
            self.assertTrue(result['strict_T_associator_zero_at_exact_point'])
        coords = g.variables((F(1, 2), F(1, 3), F(2, 3), F(-1, 4)))
        correct = g.exterior_derivative(g.t_form((2, 3), (3, 2), coords))
        self.assertTrue(g.form_values(correct))
        wrong_sign = g._scale_form(correct, -1)
        wrong_chain_coefficient = g._scale_form(correct, F(2, 3))
        self.assertNotEqual(g.form_values(correct), g.form_values(wrong_sign))
        self.assertNotEqual(g.form_values(correct), g.form_values(wrong_chain_coefficient))

    def test_actual_F_associativity_cycle_independent_full_map_expansion(self):
        triple = ((2, 1), (2, 1), (2, 1))
        terms = g.associativity_terms(*triple)
        expanded = expand(terms)
        self.assertEqual(len(expanded), 46560)
        self.assertFalse(boundary(expanded))
        self.assertTrue(collect(expanded))
        remaining, h = g.reduction_terms(*triple)
        self.assertFalse(any(a and b for _, a, b in h))
        self.assertEqual(collect(expanded), collect(expand(remaining)))
        # Change an entire affine exponent, while retaining poles/vertices.
        c, factors = expanded[0]
        changed = list(factors[0])
        u, exponent, phase = changed[1]
        changed[1] = (u, exponent+1, phase)
        self.assertNotEqual(full_key(factors), full_key((tuple(changed), factors[1])))

    def test_bounded_actual_seven_filler_reduction_and_independent_3_4_shuffles(self):
        triple = ((2, 2), (1, 2), (2, 1))
        terms = g.associativity_terms(*triple)
        remaining, h = g.reduction_terms(*triple)
        self.assertFalse(tensors(remaining))
        self.assertTrue(tensors(terms))
        self.assertEqual(tensors(terms), tensors(tensor_boundary(h)))
        self.assertEqual(g.expanded_count(h), 131040)
        self.assertNotEqual(tensors(terms), tensors(tensor_boundary(tuple((-c, a, b) for c, a, b in h))))
        c, a, b = next(term for term in h if term[1] and term[2])
        self.assertEqual(c, -2)
        self.assertEqual((len(a[0][1])-1, len(b[0][1])-1), (3, 4))
        one = ((c, (a[0],), (b[0],)),)
        expanded = expand(one)
        self.assertEqual(len(expanded), 35)
        self.assertEqual(boundary(expanded), collect(expand(tensor_boundary(one))))
        self.assertEqual(expanded, previous.expand_terms(one))
        self.assertFalse(tensors(tensor_boundary(terms)))

    def test_normalized_period_lattice_variance_and_ramification_guards(self):
        forms = g.normalized_global_forms((2, 3), (3, 2))
        periods = forms['integral_period_comparison']
        self.assertEqual(periods['eta_on_K'], 1)
        self.assertEqual(periods['vol_on_Omega'], 1)
        self.assertEqual(periods['H2_period_matrix_on_L1_L2'], [[1, 0], [0, 1]])
        integral = previous.graded_transport((2, 3))
        self.assertEqual(integral['cohomology']['2']['pullback'], [[2, 0], [0, 3]])
        self.assertEqual(integral['cohomology']['4']['pullback'], [[6]])
        self.assertEqual(integral['cohomology']['2']['gysin'], [[3, 0], [0, 2]])
        self.assertFalse(forms['metric']['positive_definite_on_whole_quadric'])
        self.assertFalse(forms['metric']['isometry'])
        self.assertFalse(forms['metric']['Ricci_endomorphism_claim'])
        self.assertTrue(g.normalized_global_forms((1, 1), (2, 3))['metric']['isometry'])

    def test_native_modes_roundtrip_exact_inputs_and_hostile_cast_rejection(self):
        for mode in g.MODES:
            packet = json.loads(json.dumps(g.fixture(mode)))
            received = g.receive_packet(packet)
            self.assertTrue(received['accepted'])
            self.assertEqual(received['analysis']['input'], packet)
            self.assertEqual(received['analysis']['result']['output_sort'], g.OUTPUT_SORT)
            self.assertEqual(received['analysis']['result']['mode'], mode)
            self.assertEqual(received['automatic_promotions'], 0)
        for field, value in (('powers', [True, 2]), ('powers', [0, 2]), ('powers', [9, 2]),
                             ('point', ['0.2', '0', '1', 0.25]), ('point', ['1/0', '0', '1', '0']),
                             ('charts', ['finite', 'ambient']), ('ddc_convention', 'barpartial partial'),
                             ('receiver', 'original Work2'), ('domain', 'ambient P3'),
                             ('coefficient', 'integral cochains'), ('log_branch', 'complex principal log'),
                             ('metric_claim', 'Kahler isometry'), ('automatic_promotions', True)):
            packet = g.fixture(); packet[field] = value
            with self.assertRaises(ValueError): g.receive_packet(packet)
        packet = g.fixture(); packet['Floer_cast'] = True
        with self.assertRaises(ValueError): g.receive_packet(packet)
        with self.assertRaises(ValueError):
            g.receive_packet(g.fixture(g.MODES[3], powers=[3, 1]))


if __name__ == '__main__': unittest.main()
