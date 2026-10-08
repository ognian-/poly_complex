"""Three exact Wave41 receivers; source claims never become global promotions.

Stdlib rational polynomial reconstruction, stacky transition data, and a
finite-regularity positive-current pilot. No symbolic package is required.
"""
from __future__ import annotations

from copy import deepcopy
from fractions import Fraction as Q
from itertools import permutations
import json


class Poly:
    """Small exact Laurent polynomial ring used only by the fixed pilots."""
    def __init__(self, dimension, terms=None):
        self.n = dimension
        self.terms = {tuple(k): Q(v) for k, v in (terms or {}).items() if v}
        if any(len(k) != dimension for k in self.terms):
            raise ValueError('polynomial dimension mismatch')

    @classmethod
    def constant(cls, n, value):
        return cls(n, {(0,) * n: Q(value)})

    @classmethod
    def variable(cls, n, index, exponent=1):
        return cls(n, {tuple(exponent if i == index else 0 for i in range(n)): 1})

    def cast(self, other):
        if not isinstance(other, Poly):
            other = Poly.constant(self.n, other)
        if other.n != self.n:
            raise ValueError('different polynomial rings')
        return other

    def __add__(self, other):
        other = self.cast(other)
        terms = dict(self.terms)
        for key, value in other.terms.items():
            terms[key] = terms.get(key, Q(0)) + value
        return Poly(self.n, terms)

    __radd__ = __add__

    def __neg__(self):
        return Poly(self.n, {k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        other = self.cast(other)
        terms = {}
        for a, x in self.terms.items():
            for b, y in other.terms.items():
                key = tuple(i + j for i, j in zip(a, b))
                terms[key] = terms.get(key, Q(0)) + x * y
        return Poly(self.n, terms)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if type(exponent) is not int or not 0 <= exponent <= 16:
            raise ValueError('bounded nonnegative power required')
        result = Poly.constant(self.n, 1)
        for _ in range(exponent):
            result = result * self
        return result

    def __eq__(self, other):
        return self.terms == self.cast(other).terms

    def derivative(self, index):
        terms = {}
        for key, value in self.terms.items():
            if key[index]:
                new = list(key)
                new[index] -= 1
                terms[tuple(new)] = value * key[index]
        return Poly(self.n, terms)

    def integral(self):
        if self.n != 1 or any(k[0] == -1 for k in self.terms):
            raise ValueError('ordinary univariate primitive required')
        return Poly(1, {(k[0] + 1,): v / (k[0] + 1) for k, v in self.terms.items()})

    def evaluate(self, values):
        if len(values) != self.n:
            raise ValueError('point dimension mismatch')
        return sum((v * product(Q(x) ** e for x, e in zip(values, k))
                    for k, v in self.terms.items()), Q(0))

    def coefficient(self, index, degree):
        return Poly(self.n - 1, {k[:index] + k[index + 1:]: v
                    for k, v in self.terms.items() if k[index] == degree})

    def compose(self, values):
        if len(values) != self.n or any(any(e < 0 for e in k) for k in self.terms):
            raise ValueError('ordinary polynomial substitution required')
        return sum((v * product(x ** e for x, e in zip(values, k))
                    for k, v in self.terms.items()), Poly.constant(values[0].n, 0))

    def rows(self):
        return [{'exponents': list(k), 'coefficient': str(v)}
                for k, v in sorted(self.terms.items())]


def product(values):
    result = 1
    for value in values:
        result = result * value
    return result


def determinant(matrix):
    n = len(matrix)
    total = 0
    for order in permutations(range(n)):
        inversions = sum(order[i] > order[j] for i in range(n) for j in range(i + 1, n))
        total += (-1) ** inversions * product(matrix[i][order[i]] for i in range(n))
    return total


def compiler(n, x, y, z, T):
    p = 1 + x * y
    bracket = n * y * (y * T + Q(1, 2)) + z[0] * (p * T + x * Q(1, 2))
    bracket += sum((z[j - 3] * T ** (j - 2) for j in range(4, n + 1)), 0)
    return (1 - y * T) ** (n - 1) * (p * T - x) + (p * T - x) ** 2 * bracket


def cubic_polynomials():
    """The three-variable K_3 map compiled from an auxiliary cubic in T.

    Its coordinate total degrees are7,6,4; it is not a degree-three map.
    """
    x, y, z, T = (Poly.variable(4, j) for j in range(4))
    phi = compiler(3, x, y, [z], T)
    if phi.coefficient(3, 1) != 1:
        raise ArithmeticError('compiler lost normalized linear coefficient')
    return [phi.coefficient(3, 3), phi.coefficient(3, 2), -phi.coefficient(3, 0)]


COLLISION = ((Q(7, 4), Q(3, 7), Q(-964, 2401)),
             (Q(-14, 5), Q(6, 7), Q(3005, 2401)),
             (Q(21, 20), Q(-9, 7), Q(9620, 2401)))


def cubic_audit():
    functions = cubic_polynomials()
    x, y, z = (Poly.variable(3, j) for j in range(3))
    p = 1 + x * y
    direct = [p * (p ** 2 * z + 3 * x * y ** 3 + 4 * y ** 2),
              -Q(1, 2) * (3 * x * p ** 2 * z + 9 * x ** 2 * y ** 3 + 12 * x * y ** 2 + y),
              x - Q(3, 2) * x ** 2 * y - Q(1, 2) * x ** 3 * z]
    jac = determinant([[f.derivative(j) for j in range(3)] for f in functions])
    outputs = [tuple(f.evaluate(point) for f in functions) for point in COLLISION]
    if functions != direct or jac != Q(1, 2) or len(set(COLLISION)) != 3:
        raise ArithmeticError('cubic reconstruction failed')
    if outputs != [(Q(-1, 7), Q(0), Q(6, 7))] * 3:
        raise ArithmeticError('collision check failed')
    roots = [x / (1 + x * y) for x, y, z in COLLISION]
    return {'coefficient_order': ['C3', 'A2', 'A0'], 'coefficient_polynomials': [f.rows() for f in functions],
            'auxiliary_T_degree': 3,
            'coordinate_total_degrees': [max(sum(k) for k in f.terms) for f in functions],
            'jacobian': jac.rows(), 'distinct_points': [[str(v) for v in row] for row in COLLISION],
            'outputs': [[str(v) for v in row] for row in outputs], 'marked_roots': [str(v) for v in roots],
            'literal_noninjectivity': True, 'global_source_theorem_imported': False,
            'authority': 'exact identity and literal collision; no general-n theorem or field descent imported'}


def quartic_boundary_audit():
    # A rational Laurent path, not numerical tracking of a square-root branch.
    t, T = Poly.variable(2, 0), Poly.variable(2, 1)
    ti = Poly.variable(2, 0, -1)
    x, y, z3, z4 = -t, 2 * ti, 12 * ti ** 2 - 2 * t, 1 - 8 * ti ** 3
    phi = compiler(4, x, y, [z3, z4], T)
    target = T ** 4 - 2 * t ** 2 * T ** 2 + T - t + t ** 4
    if phi != target or 1 + x * y != -1:
        raise ArithmeticError('nonproperness path identity failed')
    # Independently construct all six nonzero-root source points over the
    # etale algebra Q[t,a]/(t^3+1,a^2+3), without using the source fibre theorem.
    rt, ra, TT = (Poly.variable(3, j) for j in range(3))
    rx, ry = -Q(1, 3) * rt * ra, -rt ** 2 * (1 - ra)
    rz3, rz4 = rt * (18 + 4 * ra), 8 * ra - 3
    nonzero_residual = quartic_reduce(compiler(4, rx, ry, [rz3, rz4], TT) - TT ** 4 - TT)
    marking_residual = quartic_reduce((1 + rx * ry) * ra - 1)
    if nonzero_residual != 0 or marking_residual != 0:
        raise ArithmeticError('six-sheet exact reconstruction failed')
    # P0=T(T^3+1): zero root derivative1; each nonzero root derivative -3.
    finite_cover_length, source_count = 2 + 3 * 2, 1 + 3 * 2
    if finite_cover_length - source_count != 1:
        raise ArithmeticError('missing marked sheet not retained')
    # Fibre etaleness differentiates in t,a at fixed target. The b,a
    # determinant instead supplies total-chart smoothness; retain both.
    ft, fa = Poly.variable(2, 0), Poly.variable(2, 1)
    fibre_equations = [ft ** 4 + ft, fa ** 2 - 4 * ft ** 3 - 1]
    fibre_det = determinant([[f.derivative(i).evaluate([0, -1]) for i in range(2)]
                             for f in fibre_equations])
    fb, ca = Poly.variable(2, 0), Poly.variable(2, 1)
    chart_equations = [-fb, ca ** 2 - 1]
    chart_det = determinant([[f.derivative(i).evaluate([0, -1]) for i in range(2)]
                             for f in chart_equations])
    if fibre_det != -2 or chart_det != 2:
        raise ArithmeticError('fibre/chart Jacobian distinction failed')
    return {'limit_polynomial': 'T^4+T', 'simple_projective_roots': 4,
            'cover_length': finite_cover_length, 'source_points': source_count,
            'zero_root_markings': ['1', '-1'], 'retained_zero_marking': '1',
            'omitted_zero_marking': '-1', 'omitted_is_unramified': True,
            'fibre_jacobian_in_t_a_at_0_minus1': str(fibre_det),
            'total_chart_jacobian_in_b_a_at_0_minus1': str(chart_det),
            'path': {'x': '-t', 'y': '2/t', 'z3': '12/t^2-2*t', 'z4': '1-8/t^3',
                     'target': 'T^4-2*t^2*T^2+T-(t-t^4)', 't': 'nonzero, tends to zero'},
            'path_polynomial_residual': (phi - target).rows(),
            'six_sheet_algebra': 'Q[t,a]/(t^3+1,a^2+3)',
            'six_sheet_source': ['-t*a/3', '-t^2*(1-a)', 't*(18+4*a)', '8*a-3'],
            'six_sheet_compiler_residual': nonzero_residual.rows(),
            'six_sheet_marking_residual': marking_residual.rows(),
            'retained_zero_source': ['0', '0', '0', '1'],
            'pole_order_y': 1, 'finite_cover_not_source_open': True,
            'ramification_does_not_detect_all_missing_sheets': True,
            'global_normalization_theorem_imported': False}


def quartic_reduce(poly):
    if poly.n != 3 or any(any(e < 0 for e in key) for key in poly.terms):
        raise ValueError('ordinary polynomial in t,a,T required')
    result = Poly.constant(3, 0)
    for (t, a, T), coefficient in poly.terms.items():
        result += Poly(3, {(t % 3, a % 2, T): coefficient * (-1) ** (t // 3) * (-3) ** (a // 2)})
    return result


def stacky_audit(k=1):
    if type(k) is not int or not -4 <= k <= 4:
        raise ValueError('integer character in [-4,4] required')
    transition, inverse = Poly.variable(1, 0, k), Poly.variable(1, 0, -k)
    if transition * inverse != 1:
        raise ArithmeticError('transition inverse failed')
    # Complete character/cocycle identity in two independent invertible variables.
    left = Poly(2, {(k, k): 1})
    right = Poly.variable(2, 0, k) * Poly.variable(2, 1, k)
    if left != right:
        raise ArithmeticError('groupoid cocycle failed')
    isotropy = Q(-1) ** k
    reflected = Poly(1, {(k,): Q(isotropy)})
    if reflected != isotropy * transition:
        raise ArithmeticError('overlap equivariance failed')
    return {'carrier': 'P(1,2)=[(A2-{0})/Gm]', 'group': 'GL2',
            'bundle': 'L_k direct_sum O', 'character': k,
            'cox_action': '(u,v,q1,q0)->(lambda*u,lambda^2*v,lambda^k*q1,q0)',
            'chart_Uu': 'z=v/u^2, q_u=q/u^k',
            'chart_Uv': '[A1_s/mu2], s=u/sqrt(v), q_v=q/v^(k/2)',
            'coarse_overlap': 'z=s^-2', 'transition': ['s^k', '1'],
            'transition_first_entry': transition.rows(), 'inverse_first_entry': inverse.rows(),
            'mu2_isotropy_diagonal': [str(Q(isotropy)), '1'],
            'cocycle_residual': (left - right).rows(),
            'stacky_rays': [2, -1], 'stacky_building_values': [[k, 0], [0, 0]],
            'primitive_positive_ray_value': [str(Q(k, 2)), '0'],
            'frame': '(u,v)=(1,1), standard ordered fibre basis',
            'descends_to_coarse': k % 2 == 0,
            'coarse_rank_does_not_determine_stack_isotropy': True,
            'scope': 'explicit split GL2 bundle and diagonal torus reduction; not a classification executor',
            'source_guards': ['connected reductive H over C', 'framed torus-equivariant bundle',
                              'stacky rather than primitive-ray lattice integrality'],
            'global_classification_imported': False}


def integral_between(poly, a, b):
    primitive = poly.integral()
    return primitive.evaluate([b]) - primitive.evaluate([a])


def bump(width, power):
    y = Poly.variable(1, 0)
    a, b = Q(1, 4) - width, Q(1, 4) + width
    raw = ((y - a) * (b - y)) ** power
    factor = 1 / (2 * integral_between(raw, a, b))
    left = factor * raw
    reflected = left.compose([1 - y])
    return [(a, b, left), (1 - b, 1 - a, reflected)]


def piece_at(pieces, y):
    for a, b, poly in pieces:
        if a <= y <= b:
            return poly
    return Poly.constant(1, 0)


def current_audit(power=2):
    if type(power) is not int or not 2 <= power <= 4:
        raise ValueError('bump power must be an integer in [2,4]')
    first, second = bump(Q(1, 8), power), bump(Q(1, 16), power)
    mass = [sum((integral_between(p, a, b) for a, b, p in pieces), Q(0))
            for pieces in (first, second)]
    if mass != [1, 1]:
        raise ArithmeticError('normalization failed')
    for pieces in (first, second):
        for a, b, polynomial in pieces:
            derivative = polynomial
            for _ in range(power):
                if derivative.evaluate([a]) or derivative.evaluate([b]):
                    raise ArithmeticError('endpoint regularity failed')
                derivative = derivative.derivative(0)
    cuts = sorted({Q(0), Q(1), *[v for pieces in (first, second) for a, b, p in pieces for v in (a, b)]})
    H, integrated, rows, primitives = Q(0), Q(0), [], []
    for a, b in zip(cuts, cuts[1:]):
        mid = (a + b) / 2
        difference = piece_at(first, mid) - piece_at(second, mid)
        primitive = difference.integral()
        primitive += H - primitive.evaluate([a])
        if primitive.derivative(0) != difference:
            raise ArithmeticError('current primitive identity failed')
        H = primitive.evaluate([b])
        integrated += integral_between(difference, a, b)
        primitives.append((a, b, primitive))
        rows.append({'interval': [str(a), str(b)], 'difference': difference.rows(), 'primitive_H': primitive.rows()})
    if H or integrated:
        raise ArithmeticError('primitive not periodic')
    y = Poly.variable(1, 0)
    for a, b, primitive in primitives:
        reflected = piece_at(primitives, 1 - (a + b) / 2)
        if primitive != -reflected.compose([1-y]):
            raise ArithmeticError('primitive not odd on the circle')
    for point in (Q(1, 16), Q(1, 2), Q(15, 16)):
        if piece_at(primitives, point) != 0:
            raise ArithmeticError('primitive failed fixed-point-neighborhood guard')
    witness = Q(5, 32)
    values = [piece_at(pieces, witness).evaluate([witness]) for pieces in (first, second)]
    if not values[0] > values[1] == 0:
        raise ArithmeticError('currents not separated')
    # Exterior period determinant, with theta encoded in Q[sqrt(2)].
    theta_dx = [(Q(1), Q(0)), (Q(0), Q(1)), (Q(0), Q(0)), (Q(0), Q(0))]
    dy = [0, 0, 1, 0]
    periods = [[str(theta_dx[i][c] * dy[j] - theta_dx[j][c] * dy[i]) for c in range(2)]
               for i in range(4) for j in range(i + 1, 4)]
    return {'carrier': 'C2/BZ4 and its +/-1 Kummer resolution', 'theta': 'sqrt(2)',
            'coefficient_basis': ['1', 'sqrt(2)'], 'period_order': ['12', '13', '14', '23', '24', '34'],
            'periods': periods, 'square_zero': True,
            'irrational_ray_argument': 'coordinate13 forces scalar rational; coordinate23 then forces scalar zero',
            'bump_power': power, 'regularity': 'C^'+str(power - 1)+' globally; piecewise polynomial, not C-infinity',
            'nonnegative': True, 'smooth_source_family_not_claimed': True,
            'normalization_masses': [str(v) for v in mass],
            'vanishing_neighborhoods': ['distance(y, (1/2)Z)<1/8'],
            'primitive_identity': 'T_h1-T_h2=d(-H(y1)*dx1)', 'primitive_pieces': rows,
            'primitive_is_periodic_and_odd': True,
            'distinguishing_y': str(witness), 'distinct_values': [str(v) for v in values],
            'same_class_distinct_positive_currents': True,
            'Kummer_extension': 'zero near fixed points; extends by zero over exceptional neighborhoods',
            'metric_collapse_theorem_imported': False, 'algebraic_cycle_constructed': False}


def fixture(mode='marked-root'):
    if mode == 'marked-root':
        return {'mode': mode, 'coefficient': 'Q', 'receiver': 'literal-K3-K4-marked-root', 'request': 'finite-boundary'}
    if mode == 'stacky-line':
        return {'mode': mode, 'coefficient': 'C-with-integer-characters', 'receiver': 'P(1,2)-split-GL2', 'character': 1}
    if mode == 'kummer-current':
        return {'mode': mode, 'coefficient': 'Q(sqrt(2))-periods', 'receiver': 'marked-Kummer-current-pilot', 'power': 2}
    raise ValueError('unknown Wave41 mode')


def receive_packet(value):
    if type(value) is not dict or type(value.get('mode')) is not str:
        raise ValueError('literal Wave41 dictionary and mode required')
    mode = value['mode']
    expected = fixture(mode)
    if set(value) != set(expected):
        raise ValueError('unknown or missing literal field')
    for key in ('coefficient', 'receiver'):
        if value[key] != expected[key]:
            raise ValueError('changed '+key)
    if mode == 'marked-root':
        if value['request'] != 'finite-boundary':
            raise ValueError('global theorem requests are not this receiver')
        result = {'cubic': cubic_audit(), 'quartic': quartic_boundary_audit()}
    elif mode == 'stacky-line':
        result = stacky_audit(value['character'])
    else:
        result = current_audit(value['power'])
    return {'schema': 'Theory326Wave41Native-v1', 'mode': mode,
            'result': deepcopy(result), 'automatic_promotions': 0,
            'authority': 'receiver-local written argument and exact bounded arithmetic; no global source theorem imported'}


def audit():
    return {mode: receive_packet(fixture(mode)) for mode in ('marked-root', 'stacky-line', 'kummer-current')}


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2, sort_keys=True))
