"""Three guarded local geometric receivers; no atlas or source-mirror writes.

The analytic objects are exact defining formulas and written estimates, not
numerically evaluated exponential normalization integrals or metric solvers.
"""
from __future__ import annotations

from copy import deepcopy
from fractions import Fraction as Q
from math import factorial


class Laurent:
    """Small independent rational Laurent ring for explicit overlap checks."""
    def __init__(self, n, terms=None):
        self.n = n
        self.terms = {tuple(k): Q(v) for k, v in (terms or {}).items() if v}
        if any(len(k) != n for k in self.terms):
            raise ValueError('Laurent dimension mismatch')

    @classmethod
    def constant(cls, n, q):
        return cls(n, {(0,) * n: Q(q)})

    @classmethod
    def variable(cls, n, i):
        return cls(n, {tuple(int(j == i) for j in range(n)): 1})

    def cast(self, value):
        if not isinstance(value, Laurent):
            value = Laurent.constant(self.n, value)
        if value.n != self.n:
            raise ValueError('different Laurent rings')
        return value

    def __add__(self, value):
        value = self.cast(value)
        terms = dict(self.terms)
        for k, q in value.terms.items():
            terms[k] = terms.get(k, Q(0)) + q
        return Laurent(self.n, terms)

    __radd__ = __add__

    def __neg__(self):
        return Laurent(self.n, {k: -q for k, q in self.terms.items()})

    def __sub__(self, value):
        return self + -self.cast(value)

    def __rsub__(self, value):
        return self.cast(value) + -self

    def __mul__(self, value):
        value = self.cast(value)
        terms = {}
        for a, qa in self.terms.items():
            for b, qb in value.terms.items():
                k = tuple(i + j for i, j in zip(a, b))
                terms[k] = terms.get(k, Q(0)) + qa * qb
        return Laurent(self.n, terms)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if type(exponent) is not int or abs(exponent) > 32:
            raise ValueError('bounded integer exponent')
        if exponent < 0:
            if len(self.terms) != 1:
                raise ValueError('negative powers require one nonzero monomial')
            (k, q), = self.terms.items()
            return Laurent(self.n, {tuple(e * exponent for e in k): q ** exponent})
        answer = Laurent.constant(self.n, 1)
        for _ in range(exponent):
            answer *= self
        return answer

    def __eq__(self, value):
        return self.terms == self.cast(value).terms

    def derivative(self, i):
        terms = {}
        for k, q in self.terms.items():
            if k[i]:
                a = list(k)
                a[i] -= 1
                terms[tuple(a)] = q * k[i]
        return Laurent(self.n, terms)

    def substitute(self, values):
        if len(values) != self.n or not values:
            raise ValueError('substitution dimension')
        answer = Laurent.constant(values[0].n, 0)
        for k, q in self.terms.items():
            term = Laurent.constant(values[0].n, q)
            for value, e in zip(values, k):
                term *= value ** e
            answer += term
        return answer

    def evaluate(self, values):
        if len(values) != self.n:
            raise ValueError('evaluation dimension')
        return sum((q * product(Q(v) ** e for v, e in zip(values, k))
                    for k, q in self.terms.items()), Q(0))

    def rows(self):
        return [{'exponents': list(k), 'coefficient': str(q)}
                for k, q in sorted(self.terms.items())]


def product(values):
    answer = 1
    for v in values:
        answer *= v
    return answer


def multiply(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), 0)
             for j in range(len(b[0]))] for i in range(len(a))]


def determinant2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def rows(a):
    return [[x.rows() for x in row] for row in a]


def rational(value):
    if type(value) is not str or len(value) > 64:
        raise ValueError('explicit bounded rational string required')
    try:
        q = Q(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError('invalid rational string') from None
    if str(q) != value or max(abs(q.numerator), q.denominator) > 10 ** 8:
        raise ValueError('canonical bounded rational string required')
    return q


def quartic_compiler(x, y, z3, z4):
    T = Laurent.variable(1, 0)
    p = 1 + x * y
    return ((1 - y * T) ** 3 * (p * T - x)
            + (p * T - x) ** 2 * (4 * y * (y * T + Q(1, 2))
                                  + z3 * (p * T + x / 2) + z4 * T ** 2))


def root_reconstruction(coefficients, marked_root, marking):
    if type(coefficients) is not dict or set(coefficients) != {'q', 'r', 'c', 'b'}:
        raise ValueError('four named quartic target coefficients required')
    q, r, c, b = (rational(coefficients[k]) for k in ('q', 'r', 'c', 'b'))
    t, a = rational(marked_root), rational(marking)
    if q == 0:
        raise ValueError('degree-drop/infinity chart requires a separate receiver')
    P = Laurent(1, {(4,): q, (3,): r, (2,): c, (1,): 1, (0,): -b})
    if P.evaluate([t]) or a * a != P.derivative(0).evaluate([t]):
        raise ValueError('supplied root or derivative marking does not match target')
    fibre_det = 2 * a * P.derivative(0).evaluate([t])
    common = {'target': coefficients.copy(), 'root': str(t), 'marking': str(a),
              'fibre_jacobian_determinant': str(fibre_det),
              'finite_chart_only': True, 'all_target_fibres_enumerated': False,
              'global_source_theorem_imported': False}
    if a == 0:
        return {**common, 'status': 'critical-omitted', 'source_point': None,
                'unramified': False, 'guard': 'a=0 cannot equal the finite source marking 1/p'}
    if t == 0 and a != 1:
        return {**common, 'status': 'unramified-omitted', 'source_point': None,
                'unramified': True, 'inverse_y_pole_numerator': str(1 - a),
                'guard': 'nonidentity zero-root marking is not an affine source point'}
    if t == 0:
        point = [Q(0), -c, r - 7 * c * c, q - c ** 3]
    else:
        x, y = t / a, (1 - a) / t
        p = 1 + x * y
        z3 = 2 * (x - 2 * x * x * y - b) / x ** 3
        z4 = (c + y + 10 * x * y ** 2 + 6 * x ** 2 * y ** 3
              + Q(3, 2) * x * p * p * z3) / x ** 2
        point = [x, y, z3, z4]
    residual = quartic_compiler(*point) - P
    if residual != 0:
        raise ArithmeticError('coefficientwise reconstructed source does not match target')
    return {**common, 'status': 'retained-source', 'source_point': [str(v) for v in point],
            'compiler_residual': residual.rows(), 'unramified': True,
            'inverse_remaining_coefficient_determinant': str(-t ** 6) if t else None,
            'zero_branch_removable': t == 0}


def tangent_client(k=2):
    if type(k) is not int or k not in (2, 3):
        raise ValueError('native tangent weights are exactly (1,1,2) or (1,1,3)')
    a, b = (Laurent.variable(2, i) for i in range(2))
    s, t = a, b
    Juv = [[-a ** -2, Laurent.constant(2, 0)],
           [-k * b * a ** (-k - 1), a ** -k]]
    Jvu = [[-a ** -2, Laurent.constant(2, 0)],
           [-k * b * a ** (-k - 1), a ** -k]]
    pulled_inverse = [[entry.substitute([a ** -1, b * a ** -k]) for entry in row]
                      for row in Jvu]
    ident = multiply(pulled_inverse, Juv)
    if any(ident[i][j] != int(i == j) for i in range(2) for j in range(2)):
        raise ArithmeticError('u/v tangent transitions are not inverse')
    Jwu = [[-t * s ** -2, s ** -1], [-k * s ** (-k - 1), Laurent.constant(2, 0)]]
    Jwv = [[t ** -1, -s * t ** -2], [Laurent.constant(2, 0), -k * t ** (-k - 1)]]
    uv_at_w = [[entry.substitute([t * s ** -1, s ** -k]) for entry in row] for row in Juv]
    triple = multiply(uv_at_w, Jwu)
    if triple != Jwv:
        raise ArithmeticError('tangent triple overlap failed')
    # Jwu(zeta*s,zeta*t)*(zeta*xi)=Jwu(s,t)*xi in zeta^k=1.
    inertia_residuals = []
    for row in Jwu:
        for entry in row:
            transformed = Laurent(3, {(i, j, (i + j + 1) % k): v
                                      for (i, j), v in entry.terms.items()})
            original = Laurent(3, {(i, j, 0): v for (i, j), v in entry.terms.items()})
            residue = transformed - original
            if residue != 0:
                raise ArithmeticError('residual stack inertia not intertwined')
            inertia_residuals.append(residue.rows())
    # The actual local quotient differential annihilates the infinitesimal gauge.
    Du = [[-a, Laurent.constant(2, 1), Laurent.constant(2, 0)],
          [-k * b, Laurent.constant(2, 0), Laurent.constant(2, 1)]]
    gauge = [[Laurent.constant(2, 1)], [a], [k * b]]
    if any(row[0] != 0 for row in multiply(Du, gauge)):
        raise ArithmeticError('Euler sequence gauge vector not killed')
    c1, c2 = k + 2, 2 * k + 1
    discriminant = c1 * c1 - 4 * c2
    if discriminant >= 0:
        raise ArithmeticError('native negative-discriminant splitting certificate failed')
    return {'carrier': f'P(1,1,{k})', 'bundle': 'tangent bundle; principal GL2 frame bundle',
            'weight': k, 'rank': 2, 'base_dimension': 2,
            'charts': {'u': '(a,b)=(v/u,w/u^k)', 'v': '(c,d)=(u/v,w/v^k)',
                       'w': '[A2_(s,t)/mu_k], (s,t)=(u/w^(1/k),v/w^(1/k))'},
            'transition_u_to_v': rows(Juv), 'transition_w_to_u': rows(Jwu),
            'transition_w_to_v': rows(Jwv), 'triple_overlap_residual': rows(
                [[triple[i][j] - Jwv[i][j] for j in range(2)] for i in range(2)]),
            'determinants': [determinant2(J).rows() for J in (Juv, Jwu, Jwv)],
            'inertia_residuals': inertia_residuals,
            'stack_point_fibre_weights_mod_k': [1, 1],
            'determinant_inertia_weight_mod_k': 2 % k,
            'coarse_pullback_descent': False,
            'Euler_sequence': '0 -> O -> O(1)^2 plus O(k) -> T -> 0; gauge=(u,v,k*w)',
            'chern_coefficients_in_h': [c1, c2], 'splitting_discriminant': discriminant,
            'split_as_two_line_bundles': False,
            'h_squared_nonzero_witness': 'P2 -> P(1,1,k), [U:V:W] -> [U:V:W^k], pulls h back to ordinary hyperplane',
            'frame': 'tangent coordinate basis at u=v=w=1 in u chart',
            'rank_less_than_dimension_source_gate': False,
            'source_classification_executed': False}


def smooth_derivative_polynomials(order):
    if type(order) is not int or not 0 <= order <= 6:
        raise ValueError('derivative order must be an integer in [0,6]')
    t, r = (Laurent.variable(2, i) for i in range(2))
    P = Laurent.constant(2, 1)
    answers = []
    for j in range(order + 1):
        D = sum((abs(q) * factorial(k[1]) for k, q in P.terms.items()), Q(0))
        answers.append({'order': j, 'P_j': P.rows(), 'derivative_absolute_bound': str(D)})
        P = P.derivative(0) + 2 * t * r ** 2 * P.derivative(1) - 2 * t * r ** 2 * P
    return answers


def green_client(widths=('1/8', '1/16'), order=4):
    if type(widths) not in (list, tuple) or len(widths) != 2:
        raise ValueError('two distinct supported widths required')
    if any(type(w) is not str or w not in ('1/8', '1/16', '1/32') for w in widths):
        raise ValueError('native smooth widths are 1/8,1/16,1/32')
    if len(set(widths)) != 2:
        raise ValueError('two distinct supported widths required')
    w1, w2 = map(Q, widths)
    derivative_data = smooth_derivative_polynomials(order)
    # Exact upper exponential series bound: after degree7, successive ratios <=1/6.
    x = Q(4, 3)
    exp_upper = sum((x ** j / factorial(j) for j in range(7)), Q(0))
    exp_upper += x ** 7 / factorial(7) / (1 - x / 8)
    if not exp_upper < 4:
        raise ArithmeticError('normalization lower bound e^(-4/3)>1/4 failed')
    y = Laurent.variable(1, 0)
    G = Q(1, 2) * y ** 2 - Q(1, 2) * y + Q(1, 12)
    mass = sum((q / (k[0] + 1) for k, q in G.terms.items()), Q(0))
    jump = G.derivative(0).evaluate([0]) - G.derivative(0).evaluate([1])
    if mass or G.evaluate([0]) != G.evaluate([1]) or jump != -1 or G.derivative(0).derivative(0) != 1:
        raise ArithmeticError('periodic circle Green kernel identity failed')
    if (G.evaluate([0]), G.evaluate([Q(1, 2)])) != (Q(1, 12), -Q(1, 24)):
        raise ArithmeticError('Green extrema failed')
    return {'carrier': 'same irrational marked torus and Kummer resolution as Theory326',
            'theta': 'sqrt(2)', 'coefficient_basis': ['1', 'sqrt(2)'],
            'period_order': ['12', '13', '14', '23', '24', '34'],
            'periods': [['0', '0'], ['1', '0'], ['0', '0'], ['0', '1'], ['0', '0'], ['0', '0']],
            'smooth_seed': 'rho(t)=exp(-1/(1-t^2)) for |t|<1, zero otherwise',
            'normalization': 'I0=integral_-1^1 rho(t)dt; h_w(y)=[rho((y-1/4)/w)+rho((y-3/4)/w)]/(2*w*I0)',
            'normalization_I0_bounds': ['1/4', '2'],
            'normalization_integral_numerically_evaluated': False,
            'exp_4_over_3_upper_rational': str(exp_upper), 'widths': list(widths),
            'regularity': 'C-infinity; all boundary jets vanish',
            'derivative_polynomials': derivative_data,
            'bump_derivative_bounds': [
                {'order': row['order'], 'bounds': [str(2 * Q(row['derivative_absolute_bound']) * w ** (-row['order'] - 1))
                                                 for w in (w1, w2)]} for row in derivative_data],
            'fixed_point_neighborhood_vanishing': 'distance(y,(1/2)Z)<1/8',
            'Green_kernel': G.rows(), 'Green_mean': str(mass), 'Green_derivative_jump': str(jump),
            'Green_equation': '-G_double_prime=delta_0-1; Phi=-G*(h_w1-h_w2), Phi_double_prime=h_w1-h_w2',
            'potential_sup_bound': '1/6', 'potential_first_derivative_sup_bound': '1',
            'potential_L2_squared_bound': str(4 / w1 + 4 / w2) + '/(4*pi^2)^2',
            'exact_current_difference': 'T_w1-T_w2=ddc Phi, d^c=-d(Phi) composed with J; also d(-H(y1)dx1)',
            'potential_even_and_locally_constant_at_fixed_levels': True,
            'potential_and_currents_extend_to_Kummer_resolution': True,
            'same_class_distinct_smooth_positive_representatives': True,
            'native_metric_produced': False, 'GH_collapse_certified': False,
            'rational_Hodge_class_or_algebraic_cycle': False,
            'source_global_metric_equivalence_used': False}


def fixture(mode='stacky-tangent'):
    if mode == 'root-reconstruction':
        return {'mode': mode, 'coefficient': 'Q', 'receiver': 'literal-quartic-finite-marked-chart',
                'coefficients': {'q': '1', 'r': '0', 'c': '0', 'b': '0'},
                'root': '0', 'marking': '-1', 'retain_omitted_sheets': True}
    if mode == 'stacky-tangent':
        return {'mode': mode, 'coefficient': 'Q-to-C', 'receiver': 'weighted-plane-tangent-frame',
                'weight': 2, 'retain_isotropy': True}
    if mode == 'smooth-kummer-green':
        return {'mode': mode, 'coefficient': 'real-smooth-with-Q(sqrt(2))-periods',
                'receiver': 'marked-Kummer-smooth-current', 'theta': 'sqrt(2)',
                'widths': ['1/8', '1/16'], 'derivative_order': 4,
                'fixed_point_neighborhoods': True}
    raise ValueError('unknown geometric mode')


def receive_packet(packet):
    if type(packet) is not dict or type(packet.get('mode')) is not str:
        raise ValueError('literal dictionary and mode required')
    expected = fixture(packet['mode'])
    if set(packet) != set(expected):
        raise ValueError('unknown or missing geometric field')
    for key in ('coefficient', 'receiver'):
        if packet[key] != expected[key]:
            raise ValueError('changed ' + key)
    mode = packet['mode']
    if mode == 'root-reconstruction':
        if packet['retain_omitted_sheets'] is not True:
            raise ValueError('omitted sheet data cannot be erased')
        result = root_reconstruction(packet['coefficients'], packet['root'], packet['marking'])
    elif mode == 'stacky-tangent':
        if packet['retain_isotropy'] is not True:
            raise ValueError('stack inertia cannot be erased')
        result = tangent_client(packet['weight'])
    else:
        if packet['theta'] != 'sqrt(2)' or packet['fixed_point_neighborhoods'] is not True:
            raise ValueError('changed lattice or missing exceptional-neighborhood guard')
        result = green_client(packet['widths'], packet['derivative_order'])
    return {'schema': 'Theory327GeometricNative-v1', 'mode': mode, 'result': deepcopy(result),
            'authority': 'bounded exact companion plus receiver-local written proof; root alone adjudicates',
            'automatic_promotions': 0}


def audit():
    return {mode: receive_packet(fixture(mode)) for mode in
            ('root-reconstruction', 'stacky-tangent', 'smooth-kummer-green')}


if __name__ == '__main__':
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
