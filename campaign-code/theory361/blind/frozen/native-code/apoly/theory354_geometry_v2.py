"""Fixed-Q filtered cycle/period comparison with actual scheme-fiber producers.

The native coefficient receivers are separate.  Rational Hodge coordinates
never enter the integral cycle receiver.  Sparse multiplication operators
retain nonreduced fibers; no degree-only or smooth-to-integral filler cast is
used.  Mathematical map/transport helpers have no native power cap.
"""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from math import lcm
from pathlib import Path
import argparse
import json
import time

import theory352_geometry as whole
import theory353_geometry as forms

ROOT = Path(__file__).resolve().parents[1]
BASELINE = '9ef0e2609e53f266b7eb6433288313f7a7193581'
BLIND_SHA256 = '536d997013d5d5f5adc0e76b754a6ecfc1761e6a06179fe0dcc96edb910f1148'
SCHEMA = 'Theory354FixedQuadricFilteredCyclePeriodInput-v1'
INPUT_SORT = 'Theory354FixedQuadricFilteredCyclePeriodInput'
OUTPUT_SORT = 'Theory354FixedQuadricFilteredCyclePeriodConstruction'
MODES = ('integral-filtered-comparison', 'rational-cycle-construction',
         'actual-scheme-fibers')
MAX_INPUT_POWER = 8
MAX_SCHEME_DIMENSION = 64
MAX_COEFFICIENT_BITS = 64
GRAPH_VARIABLES = ('a', 'b', 'c', 'd', 'A', 'B', 'C', 'D')
COHOMOLOGY_BASIS = ('1', 'x=[eta1]', 'y=[eta2]', 'xy=[vol]')
CYCLE_BASIS = ('Q', 'L1', 'L2', 'P')
DEGREES = (0, 2, 2, 4)


def _powers(value, supplied=False):
    if (type(value) not in (list, tuple) or len(value) != 2 or
            any(type(k) is not int or k < 1 for k in value)):
        raise ValueError('two positive exact integer powers')
    if supplied and (type(value) is not list or max(value) > MAX_INPUT_POWER):
        raise ValueError('native supplied power list is bounded by eight')
    return tuple(value)


def _integral_coefficients(value):
    if (type(value) is not list or len(value) != 4 or
            any(type(k) is not int or abs(k).bit_length() > MAX_COEFFICIENT_BITS
                for k in value)):
        raise ValueError('four exact integral cycle coefficients within the bit budget')
    return tuple(value)


def _rational_coordinates(value):
    if type(value) is not list or len(value) != 2 or any(type(k) is not str for k in value):
        raise ValueError('two exact rational Hodge coordinate strings')
    try:
        result = tuple(Q(k) for k in value)
    except (ValueError, ZeroDivisionError):
        raise ValueError('two exact rational Hodge coordinate strings')
    if any(max(abs(k.numerator).bit_length(), k.denominator.bit_length()) > MAX_COEFFICIENT_BITS
           for k in result):
        raise ValueError('rational Hodge coordinate bit budget')
    return result


def _encoded(values):
    return [str(k) for k in values]


def _poly(terms):
    """Sparse homogeneous polynomial, in the fixed GRAPH_VARIABLES order."""
    return [{'coefficient': coefficient, 'exponents': list(exponents)}
            for coefficient, exponents in terms]


def polynomial_value(polynomial, coordinates):
    if len(coordinates) != len(GRAPH_VARIABLES):
        raise ValueError('eight graph coordinates')
    result = 0
    for term in polynomial:
        value = term['coefficient']
        for coordinate, exponent in zip(coordinates, term['exponents']):
            value *= coordinate**exponent
        result += value
    return result


def actual_graph(powers):
    """Actual graph over Q in (P1 x P1)_source x (P1 x P1)_target."""
    m, n = _powers(powers)
    equations = [
        {'expression': f'A*b^{m}-B*a^{m}',
         'polynomial': _poly(((1, (0, m, 0, 0, 1, 0, 0, 0)),
                             (-1, (m, 0, 0, 0, 0, 1, 0, 0))))},
        {'expression': f'C*d^{n}-D*c^{n}',
         'polynomial': _poly(((1, (0, 0, 0, n, 0, 0, 1, 0)),
                             (-1, (0, 0, n, 0, 0, 0, 0, 1))))}]
    return {'base_field': 'Q embedded in C', 'variables': list(GRAPH_VARIABLES),
            'ambient': '(P1 x P1)_source x (P1 x P1)_target',
            'source_Segre': '[2ac:2bd:ad-bc:ad+bc]',
            'target_Segre': '[2AC:2BD:AD-BC:AD+BC]',
            'equations': equations,
            'projective_saturation': 'by the four irrelevant ideals (a,b),(c,d),(A,B),(C,D)',
            'graph_not_extra_components': 'a^m,b^m and c^n,d^n never vanish together on their projective factors; each target pair is uniquely their proportional pair',
            'affine_chart': {'source': 'a=c=1; z=b/a,w=d/c',
                             'target': 'A=C=1; Z=B/A,W=D/C',
                             'equations': [f'Z-z^{m}', f'W-w^{n}'],
                             'ring_map': [f'Z -> z^{m}', f'W -> w^{n}']},
            'actual_map': whole.actual_map((m, n)),
            'degree': m*n,
            'free_chart_basis': {'monomial': 'z^i*w^j', 'i_range': [0, m-1],
                                 'j_range': [0, n-1], 'rank': m*n},
            'finite_flat_proof': 'monic division in z and w gives a free Q[Z,W]-basis z^i w^j; use reciprocal charts at zero/infinity',
            'variance': 'actual graph defines covariant proper pushforward and contravariant flat/cohomological pullback separately'}


def named_cycles():
    """Schemes over Q and their actual normalized complex cycle representatives."""
    k = whole.sphere_cycle()
    point = ((1, ((Q(0), Q(1), Q(0)),)),)
    descriptors = {name: whole.encode_terms(((1, first, second),))
                   for name, first, second in (('Q', k, k), ('L1', k, point),
                                               ('L2', point, k), ('P', point, point))}
    return {
        'Q': {'codimension': 0, 'ideal_in_P3': ['x0*x1+x2^2-x3^2'],
              'fundamental_cycle': 'S_*(K x K)=Omega; ordered product complex orientation',
              'actual_singular_representative': descriptors['Q'],
              'normalized_class': ['1', '0', '0', '0']},
        'L1': {'codimension': 1, 'product_ideal': ['d'],
               'ideal_in_P3': ['x1', 'x2+x3'],
               'parameterization': '[a:b] -> [2a:0:-b:b]',
               'fundamental_cycle': 'S_*(K x [1:0])',
               'actual_singular_representative': descriptors['L1'],
               'normalized_class': ['0', '0', '1', '0']},
        'L2': {'codimension': 1, 'product_ideal': ['b'],
               'ideal_in_P3': ['x1', 'x2-x3'],
               'parameterization': '[c:d] -> [2c:0:d:d]',
               'fundamental_cycle': 'S_*([1:0] x K)',
               'actual_singular_representative': descriptors['L2'],
               'normalized_class': ['0', '1', '0', '0']},
        'P': {'codimension': 2, 'product_ideal': ['b', 'd'],
              'ideal_in_P3': ['x1', 'x2', 'x3'], 'point': '[1:0:0:0]',
              'fundamental_cycle': 'S_*([1:0] x [1:0])',
              'actual_singular_representative': descriptors['P'],
              'normalized_class': ['0', '0', '0', '1']},
        'Chow_basis_proof': 'projective bundle formula twice, or stratify by the two P1 affine cells; CH*=Z[H1,H2]/(H1^2,H2^2), H1=L2,H2=L1, H1 H2=P',
        'rational_equivalence_witnesses': {
            'first_factor': 'div(b/a)={b=0}-{a=0}; its pullback exchanges two L2 fibers',
            'second_factor': 'div(d/c)={d=0}-{c=0}; its pullback exchanges two L1 fibers',
            'point_intersection': 'L1 and L2 meet transversely at the reduced Q-rational P with length one'},
        'effectivity_guard': 'integer coefficients may be signed; only nonnegative combinations are asserted effective'}


def cycle_class(coefficients):
    """Codimension-ordered cycle coordinates (Q,L1,L2,P) -> (1,x,y,xy)."""
    u, c, d, e = coefficients
    return (u, d, c, e)


def cup(first, second):
    a, x, y, z = first
    b, X, Y, Z = second
    return (a*b, a*X+x*b, a*Y+y*b, a*Z+x*Y+y*X+z*b)


def cycle_product(first, second):
    return cycle_class(cup(cycle_class(first), cycle_class(second)))


def cycle_pushforward(coefficients, powers):
    u, c, d, e = coefficients
    m, n = _powers(powers)
    return (m*n*u, m*c, n*d, e)


def cycle_flat_pullback(coefficients, powers):
    u, c, d, e = coefficients
    m, n = _powers(powers)
    return (u, n*c, m*d, m*n*e)


def cohomology_pullback(coordinates, powers):
    a, x, y, z = coordinates
    m, n = _powers(powers)
    return (a, m*x, n*y, m*n*z)


def cohomology_gysin(coordinates, powers):
    a, x, y, z = coordinates
    m, n = _powers(powers)
    return (m*n*a, n*x, m*y, z)


def periods(coordinates):
    """Periods on the actual P,L1,L2,Omega, with each matched form degree."""
    return tuple(coordinates)


def graded_pairing(form_coordinates, homology_coordinates):
    """Homology coordinates are (P,L1,L2,Omega), in increasing dimension."""
    return sum(a*b for a, b in zip(form_coordinates, homology_coordinates))


def hodge_filtration(p):
    if type(p) is not int:
        raise ValueError('an exact integral filtration index')
    return tuple(int(degree//2 >= p) for degree in DEGREES)


def filtered_comparison():
    return {'cycle_basis': list(CYCLE_BASIS), 'normalized_cohomology_basis': list(COHOMOLOGY_BASIS),
            'homology_period_basis': ['P', 'L1', 'L2', 'Omega'],
            'integral_period_matrix': [[int(i == j) for j in range(4)] for i in range(4)],
            'PD_cycle_to_cohomology': [[1, 0, 0, 0], [0, 0, 1, 0],
                                      [0, 1, 0, 0], [0, 0, 0, 1]],
            'integral_groups': {'0': 'Z of type (0,0)', '2': 'Z^2 of type (1,1)',
                                '4': 'Z of type (2,2)', 'others': 'zero'},
            'complex_Hodge_groups': {'H00': ['1'], 'H11': ['eta1', 'eta2'],
                                     'H22': ['vol'], 'others': []},
            'filtration_projectors': {str(p): list(hodge_filtration(p)) for p in (-1, 0, 1, 2, 3)},
            'filtration_guard': 'Hodge filtration is on H_dR(Q_C); the integral groups denote its pure Hodge lattice after complexification',
            'normalized_smooth_forms': {'1': 'constant function one',
                'eta1': 'dx1 wedge dy1/(pi*(1+|z|^2)^2)',
                'eta2': 'dx2 wedge dy2/(pi*(1+|w|^2)^2)',
                'vol': 'eta1 wedge eta2; ordered first then second factor'},
            'integration_proof': {'sphere_antiderivative': '-1/(1+t); integral_0^infinity (1+t)^(-2) dt=1',
                'power_antiderivative': '-k/(1+t^k); integral_0^infinity k^2*t^(k-1)/(1+t^k)^2 dt=k',
                'actual_K': 'R=u/(1-u); pullback eta=2 R R_prime/(1+R^2)^2 du wedge dtheta; constant caps have zero area',
                'actual_Omega': 'Fubini over the ordered shuffle triangulation of K x K gives period one'},
            'cup_ring': 'Z[x,y]/(x^2,y^2), degrees 2,2; x*y has unit period',
            'deRham_lattice': 'integral exactly when all four normalized periods are integral; no torsion',
            'Tate_normalization': 'use untwisted positive Betti generators of period one; algebraic de Rham codimension-p cycle class after base change to C is divided by (2*pi*i)^p in this normalized analytic comparison',
            'no_coefficient_cast': 'smooth representatives and rational periods do not create integral cycles or arbitrary integral cochain fillers'}


def sparse_identity(dimension):
    return {(i, i): 1 for i in range(dimension)}


def sparse_product(left, right):
    result = {}
    by_row = {}
    for (row, column), value in right.items():
        by_row.setdefault(row, []).append((column, value))
    for (row, inner), value in left.items():
        for column, other in by_row.get(inner, ()):
            result[row, column] = result.get((row, column), 0)+value*other
    return {key: value for key, value in result.items() if value}


def sparse_power(matrix, exponent, dimension):
    if type(exponent) is not int or exponent < 0:
        raise ValueError('nonnegative exact matrix exponent')
    result = sparse_identity(dimension)
    base = matrix
    while exponent:
        if exponent % 2:
            result = sparse_product(result, base)
        base = sparse_product(base, base)
        exponent //= 2
    return result


def _matrix_entries(matrix):
    return [[row, column, coefficient] for (row, column), coefficient in sorted(matrix.items())]


def fiber_algebra(powers, unit_fiber=False, max_dimension=None):
    """Q[z,w]/(z^m-e,w^n-e), e=0 or 1; allocate only after a budget check.

    The zero fiber is local Artin.  The unit fiber is etale over Q and has mn
    distinct geometric points over C; it need not split into Q-rational points.
    """
    m, n = _powers(powers)
    if type(unit_fiber) is not bool:
        raise ValueError('literal boolean fiber selector')
    dimension = m*n
    if max_dimension is not None and (type(max_dimension) is not int or max_dimension < 1):
        raise ValueError('positive explicit algebra allocation budget')
    if max_dimension is not None and dimension > max_dimension:
        raise ValueError('scheme dimension budget exceeded before basis or matrix allocation')
    basis = [(i, j) for i in range(m) for j in range(n)]
    positions = {pair: index for index, pair in enumerate(basis)}
    operators = []
    for axis, bound in enumerate((m, n)):
        matrix = {}
        for column, pair in enumerate(basis):
            target = list(pair)
            target[axis] += 1
            if target[axis] == bound:
                if not unit_fiber:
                    continue
                target[axis] = 0
            matrix[positions[tuple(target)], column] = 1
        operators.append(matrix)
    z, w = operators
    assert sparse_product(z, w) == sparse_product(w, z)
    relation = sparse_identity(dimension) if unit_fiber else {}
    assert sparse_power(z, m, dimension) == sparse_power(w, n, dimension) == relation
    if not unit_fiber:
        assert sparse_power(z, m-1, dimension) and sparse_power(w, n-1, dimension)
    return {'powers': [m, n], 'target_affine_point': [int(unit_fiber)]*2,
            'fiber_ideal': [f'z^{m}'+('-1' if unit_fiber else ''),
                            f'w^{n}'+('-1' if unit_fiber else '')],
            'quotient_ring': f'Q[z,w]/(z^{m}'+('-1' if unit_fiber else '')+
                             f',w^{n}'+('-1' if unit_fiber else '')+')',
            'basis_exponents': [list(pair) for pair in basis], 'length': dimension,
            'multiplication_matrices': {'convention': 'columns are input basis vectors',
                'dimension': dimension, 'z': _matrix_entries(z), 'w': _matrix_entries(w)},
            'commuting_checked': True,
            'exact_operator_relation': 'Mz^m=Mw^n=I' if unit_fiber else 'Mz^m=Mw^n=0',
            'relation_checked': True,
            'nilpotence_indices': None if unit_fiber else [m, n],
            'local': not unit_fiber or dimension == 1, 'reduced': unit_fiber or m == n == 1,
            'geometric_support_count': dimension if unit_fiber else 1,
            'residue_field_zero_fiber': None if unit_fiber else 'Q',
            'Jacobian': f'm*n*z^(m-1)*w^(n-1) = {m*n}*z^{m-1}*w^{n-1}',
            'etale_proof': 'z,w are units and mn is nonzero; Jacobian is a unit in the quotient' if unit_fiber else None,
            'field_guard': 'unit fiber splits into mn distinct points over C, not necessarily over Q',
            'allocation_budget': max_dimension}


def actual_fibers(powers, after_powers):
    m, n = _powers(powers)
    p, q = _powers(after_powers)
    composed = (p*m, q*n)
    dimension = composed[0]*composed[1]
    derived = {'powers': list(composed), 'exact_length': dimension,
               'dimension_budget': MAX_SCHEME_DIMENSION, 'allocated': dimension <= MAX_SCHEME_DIMENSION}
    if derived['allocated']:
        derived['zero_fiber'] = fiber_algebra(composed, max_dimension=MAX_SCHEME_DIMENSION)
    else:
        derived['bounded_residual'] = 'derived fiber basis and operators not allocated; exact composed graph and length retained; reopen with explicit larger allocation budget'
    return {'graph': actual_graph((m, n)),
            'ramified_zero_fiber': fiber_algebra((m, n), max_dimension=MAX_SCHEME_DIMENSION),
            'unramified_unit_fiber': fiber_algebra((m, n), True, MAX_SCHEME_DIMENSION),
            'actual_ruling_pullbacks': {
                'L1': {'target_product_equation': 'D=0', 'source_product_equation': f'd^{n}=0',
                       'generic_quotient': f'Q(z)[w]/(w^{n})', 'basis': list(range(n)),
                       'length': n, 'cycle': [{'name': 'L1', 'coefficient': n}],
                       'generic_multiplication_w': [[i+1, i, 1] for i in range(n-1)]},
                'L2': {'target_product_equation': 'B=0', 'source_product_equation': f'b^{m}=0',
                       'generic_quotient': f'Q(w)[z]/(z^{m})', 'basis': list(range(m)),
                       'length': m, 'cycle': [{'name': 'L2', 'coefficient': m}],
                       'generic_multiplication_z': [[i+1, i, 1] for i in range(m-1)]},
                'P': {'ideal': [f'b^{m}', f'd^{n}'], 'zero_fiber_length': m*n,
                      'cycle': [{'name': 'P', 'coefficient': m*n}]}},
            'composition': {'exact_composed_graph': actual_graph(composed),
                            'derived_zero_fiber': derived},
            'metric_guard': 'ramified pullback of the normalized metric is semipositive and degenerates at zero/infinity for any power >1'}


def form_cycle_square(coefficients, powers):
    """Actual U/W derivatives witnessing the new cycle-class pullback square."""
    _, c, d, e = coefficients
    m, n = _powers(powers)
    point = (Q(1, 2), Q(1, 3), Q(2, 3), Q(-1, 4))
    coords = forms.variables(point)
    one = forms._add_forms(forms._scale_form(forms.u_form(m, 0, coords), d),
                           forms._scale_form(forms.u_form(n, 1, coords), c))
    target_two = forms._add_forms(
        forms._scale_form(forms.eta_form(0, coords, m), d),
        forms._scale_form(forms.eta_form(0, coords), -m*d),
        forms._scale_form(forms.eta_form(1, coords, n), c),
        forms._scale_form(forms.eta_form(1, coords), -n*c))
    three = forms._scale_form(forms.w_form((m, n), coords), e)
    target_four = forms._add_forms(
        forms._scale_form(forms.wedge(forms.eta_form(0, coords, m), forms.eta_form(1, coords, n)), e),
        forms._scale_form(forms.wedge(forms.eta_form(0, coords), forms.eta_form(1, coords)), -m*n*e))
    assert forms.form_values(forms.exterior_derivative(one)) == forms.form_values(target_two)
    assert forms.form_values(forms.exterior_derivative(three)) == forms.form_values(target_four)
    return {'actual_primitive_formula': 'd U_m(first)+c U_n(second)+e W_(m,n), for C=u Q+c L1+d L2+e P',
            'comparison_formula': 'f^*cl(C)-cl(f_flat^*C)=d_dR(actual_primitive)',
            'point': _encoded(point), 'pi_times_degree_one_primitive': forms.form_values(one),
            'pi_times_degree_two_difference': forms.form_values(target_two),
            'pi_squared_times_degree_three_primitive': forms.form_values(three),
            'pi_squared_times_degree_four_difference': forms.form_values(target_four),
            'actual_differentials_checked': True,
            'filtration_on_classes': 'difference exact; target degree-two/four forms have types (1,1)/(2,2)',
            'chain_guard': 'the smooth primitives are not integral singular-chain fillers'}


def transport_square(coefficients, powers, after_powers):
    m, n = _powers(powers)
    p, q = _powers(after_powers)
    cl = cycle_class(coefficients)
    pushed = cycle_pushforward(coefficients, powers)
    pulled = cycle_flat_pullback(coefficients, powers)
    assert cycle_class(pushed) == cohomology_gysin(cl, powers)
    assert cycle_class(pulled) == cohomology_pullback(cl, powers)
    assert cycle_pushforward(pushed, after_powers) == cycle_pushforward(coefficients, (p*m, q*n))
    assert cycle_flat_pullback(cycle_flat_pullback(coefficients, after_powers), powers) == cycle_flat_pullback(coefficients, (p*m, q*n))
    return {'input_cycle_coefficients': list(coefficients), 'cycle_basis': list(CYCLE_BASIS),
            'normalized_class': _encoded(cl),
            'pushforward_cycle': list(pushed), 'flat_pullback_cycle': list(pulled),
            'cycle_class_pushforward_equals_Gysin': _encoded(cycle_class(pushed)),
            'cycle_class_flat_pullback_equals_cohomology_pullback': _encoded(cycle_class(pulled)),
            'graded_cohomology_pullback_diagonal': [1, m, n, m*n],
            'graded_Gysin_diagonal': [m*n, n, m, 1],
            'graded_cycle_pushforward_diagonal': [m*n, m, n, 1],
            'graded_cycle_flat_pullback_diagonal': [1, n, m, m*n],
            'homology_pushforward_diagonal_on_P_L1_L2_Omega': [1, m, n, m*n],
            'PD_H2': [[0, 1], [1, 0]],
            'intersection_H2': [[0, 1], [1, 0]],
            'exact_composed_powers': [p*m, q*n],
            'strict_cycle_map_composition_checked': True,
            'period_naturality': '<f^*omega,C>=<omega,f_#C>; both use normalized actual periods',
            'projection_formula': 'f_!(f^*a cup b)=a cup f_!b',
            'push_pull': 'f_! f^*=f^* f_!=mn identity on this fixed full graded cohomology',
            'filtration_naturality': 'all operators preserve each F^p projector after complexification',
            'Gysin_realization_guard': 'integral cohomological Gysin is PD of actual proper cycle pushforward; no globally smooth pointwise pushforward form at branch loci is asserted',
            'form_square': form_cycle_square(coefficients, powers)}


def rational_cycle(alpha, beta):
    """Construct an actual integral cycle before a separately typed Q-division."""
    alpha, beta = Q(alpha), Q(beta)
    denominator = lcm(alpha.denominator, beta.denominator)
    c, d = int(denominator*beta), int(denominator*alpha)
    actual = [{'name': name, 'coefficient': coefficient,
               'scheme': named_cycles()[name]}
              for name, coefficient in (('L1', c), ('L2', d)) if coefficient]
    return {'rational_Hodge_class': {'basis': ['x=[eta1]', 'y=[eta2]'],
                                    'coordinates': [str(alpha), str(beta)], 'type': '(1,1)'},
            'least_common_denominator': denominator,
            'actual_integral_cycle': actual,
            'integral_cycle_coefficients_Q_L1_L2_P': [0, c, d, 0],
            'integral_cycle_class': ['0', str(denominator*alpha), str(denominator*beta), '0'],
            'rational_cycle': {'receiver': 'CH^1(Q) tensor Q', 'formal_divisor': denominator,
                              'numerator_integral_cycle_L1_L2': [c, d],
                              'coordinates': [str(beta), str(alpha)]},
            'normalized_rational_periods_on_L1_L2': [str(alpha), str(beta)],
            'integral_realization_of_original_class': alpha.denominator == beta.denominator == 1,
            'effectivity': c >= 0 and d >= 0,
            'division_guard': 'division by D occurs only in CH^1(Q) tensor Q and H^2(Q,Q); D times the class has the emitted integral cycle',
            'integral_obstruction': None if alpha.denominator == beta.denominator == 1 else 'an integral cycle cannot have a nonintegral normalized period on L1 or L2'}


def fixture(mode=MODES[0], powers=None, after_powers=None,
            cycle_coefficients=None, hodge_coordinates=None):
    if mode not in MODES:
        raise ValueError('reviewed fixed-Q filtered cycle/period mode')
    result = {'schema': SCHEMA, 'mode': mode,
              'powers': [2, 3] if powers is None else powers,
              'after_powers': [3, 2] if after_powers is None else after_powers,
              'receiver': 'fixed smooth Segre quadric Q over Q embedded in C',
              'domain': 'named P1 x P1 through S([a:b],[c:d])=[2ac:2bd:ad-bc:ad+bc]',
              'orientation': 'positive complex product orientation; first factor before second',
              'variance': 'proper pushforward covariant; flat and cohomological pullback contravariant; Gysin via PD',
              'filtration': 'normalized analytic comparison to H_dR(Q_C) with Hodge filtration and explicit Tate factors',
              'realization': 'named algebraic cycles, actual holomorphic graph and exact scheme fibers; U/W are smooth primitives only',
              'automatic_promotions': 0}
    if mode == MODES[0]:
        result.update(coefficient='Z cycles and integral Betti lattice; normalized complex de Rham comparison',
                      cycle_coefficients=[1, 2, -1, 3] if cycle_coefficients is None else cycle_coefficients)
    elif mode == MODES[1]:
        result.update(coefficient='Q Hodge coordinates; integral numerator cycle and separately typed rational division',
                      hodge_coordinates=['1/2', '-2/3'] if hodge_coordinates is None else hodge_coordinates,
                      division_receiver='CH^1(Q) tensor Q -> H^2(Q,Q)')
    else:
        result.update(coefficient='Q scheme algebras; Z cycle lengths',
                      fiber_targets=['zero', 'unit'])
    return result


def receive_packet(packet):
    if type(packet) is not dict or packet.get('mode') not in MODES:
        raise ValueError('reviewed fixed-Q filtered cycle/period packet')
    mode = packet['mode']
    powers = _powers(packet.get('powers'), True)
    after = _powers(packet.get('after_powers'), True)
    coefficients = None
    rational = None
    if mode == MODES[0]:
        coefficients = _integral_coefficients(packet.get('cycle_coefficients'))
    elif mode == MODES[1]:
        rational = _rational_coordinates(packet.get('hodge_coordinates'))
    expected = fixture(mode, list(powers), list(after),
                       packet.get('cycle_coefficients'), packet.get('hodge_coordinates'))
    if json.dumps(packet, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError('changed schema, domain, coefficient, orientation, variance, filtration or realization guards')
    if powers[0]*powers[1] > MAX_SCHEME_DIMENSION:
        raise ValueError('native scheme dimension budget exceeded before allocation')
    construction = {'actual_named_cycles': named_cycles(),
                    'actual_graph': actual_graph(powers),
                    'filtered_period_comparison': filtered_comparison(),
                    'native_budgets': {'supplied_power_max': MAX_INPUT_POWER,
                        'scheme_dimension_max': MAX_SCHEME_DIMENSION,
                        'supplied_coefficient_bit_max': MAX_COEFFICIENT_BITS,
                        'derived_power_guard': 'map/transport products exact and uncapped; scheme allocation checked before creating any derived basis'},
                    'authority': 'advisory written receiver-local mathematical proof with exact executable finite checks; root adjudication only',
                    'formal_verification': False,
                    'unchanged_obligations': ['general ruling triple five-filler', 'general ambient seven-filler',
                        'generic geometric/cochain/Floer producer', 'standing global filtered Hodge benchmark',
                        'original Work2 C4=0', 'ramified global Kahler/Ricci metric']}
    if mode == MODES[0]:
        construction['integral_transport'] = transport_square(coefficients, powers, after)
        construction['scheme_multiplicity_witnesses'] = actual_fibers(powers, after)
        construction['inherited_actual_form_naturality'] = forms.normalized_global_forms(powers, after)
    elif mode == MODES[1]:
        construction['rational_cycle_construction'] = rational_cycle(*rational)
        denominator = construction['rational_cycle_construction']['least_common_denominator']
        coefficients = tuple(construction['rational_cycle_construction']['integral_cycle_coefficients_Q_L1_L2_P'])
        construction['integral_numerator_transport'] = transport_square(coefficients, powers, after)
        construction['rational_transport_divisor'] = denominator
    else:
        construction['scheme_fibers'] = actual_fibers(powers, after)
    return {'accepted': True, 'analysis': {'input': deepcopy(packet),
            'result': {'output_sort': OUTPUT_SORT, 'mode': mode,
                       'construction': construction, 'automatic_promotions': 0}},
            'automatic_promotions': 0}


def evidence(validation=None):
    started = time.monotonic()
    native = {mode: receive_packet(fixture(mode)) for mode in MODES}
    paths = ('apoly/theory354_geometry_v2.py', 'tests/test_theory354_geometry_v2.py',
             'theory354-geometry_v2.md', 'apoly/theory353_geometry.py',
             'theory353-geometry.md', 'theory353-geometry-evidence.json',
             'apoly/theory352_geometry.py', 'theory352-geometry.md',
             'theory352-geometry-evidence.json', 'apoly/theory351_geometry.py',
             'apoly/theory350_geometry.py', 'apoly/theory349_geometry.py',
             'theory354-baseline.json', 'theory354-scope.md',
             'theory354-blind-halo.json', 'theory328-compiler.md')
    payload = {'schema': 'Theory354FixedQuadricFilteredCyclePeriodEvidence-v1',
               'baseline_commit': BASELINE, 'blind_halo_sha256': BLIND_SHA256,
               'baseline_versions': json.loads((ROOT/'theory354-baseline.json').read_text())['data'],
               'automatic_promotions': 0, 'formal_verification': False,
               'authority': 'advisory receiver-local derivation and finite exact computations; root alone adjudicates',
               'first_origin': 'normalized fixed-Q Hodge/cycle square and scheme-operator construction in Theory354; actual maps/cells/U/W inherited as pinned proof inputs',
               'earlier_cycles_retained': 'Theory328 split quadric fourfold and Fermat cubic fourfold cycle compilers remain; this is no first algebraic-cycle claim',
               'native_execution': native,
               'hostile_receipts': {'nonintegral_original_class': rational_cycle(Q(1, 2), Q(1, 3)),
                   'derived_before_allocation': actual_fibers((8, 8), (8, 8))['composition'],
                   'unequal_powers': {'powers': [2, 3], 'H2_homology_push': [2, 3],
                                      'H2_divisor_flat_pull': [3, 2], 'PD_exchange': [[0, 1], [1, 0]]}},
               'nonclaims': ['no standing global Hodge/filtered-period closure', 'no first algebraic-cycle claim',
                   'no generic geometric or integral cochain compiler', 'no integral rational-denominator cast',
                   'no Floer or Ricci adapter', 'no ramified positive-definite metric',
                   'no general ruling triple five or ambient seven filler', 'no Lean/kernel verification'],
               'pins': [{'path': path, 'sha256': sha256((ROOT/path).read_bytes()).hexdigest()} for path in paths],
               'executed_evidence_seconds': round(time.monotonic()-started, 3)}
    if validation is not None:
        payload['executed_validation'] = validation
    return payload


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet', help='read and receive one native JSON packet')
    parser.add_argument('--fixture', choices=MODES, help='print a native fixture')
    parser.add_argument('--evidence', action='store_true', help='write the full construction evidence')
    parser.add_argument('--validation-json', help='attach an actual validation receipt when writing evidence')
    args = parser.parse_args()
    if args.packet:
        print(json.dumps(receive_packet(json.loads(Path(args.packet).read_text())), indent=2, sort_keys=True))
    elif args.fixture:
        print(json.dumps(fixture(args.fixture), indent=2, sort_keys=True))
    else:
        validation = json.loads(Path(args.validation_json).read_text()) if args.validation_json else None
        payload = evidence(validation)
        (ROOT/'theory354-geometry_v2-evidence.json').write_text(json.dumps(payload, indent=2, sort_keys=True)+'\n')
        print('PASS Theory354 actual fixed-Q filtered cycle/period and scheme fibers')
