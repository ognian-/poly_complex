"""An actual nonconstant quadric, ruling degeneration and shrinking sphere.

All constructors use the named family x0*x1+x2^2-s*x3^2=0.  The split
coordinate t is supplied on t^2=s, never manufactured as a global square
root.  Exact graph identities, local quotient algebras and integral lattices
are checked here; topology and cycle-localization arguments are in the proof
record.  No receiver for arbitrary smooth-fiber specialization is provided.
"""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROOT = Path(__file__).resolve().parents[1]
BASELINE = '52bd98d4025c07a32714eeb6282bd5df09f7ed95'
BLIND_SHA256 = 'd1d9581ab16d5c1c813e49143b15c7fa522bf07b9274f2ba858bee638ace22d0'
SCHEMA = 'Theory355RelativeQuadricMonodromyInput-v1'
INPUT_SORT = 'Theory355RelativeQuadricMonodromyInput'
OUTPUT_SORT = 'Theory355RelativeQuadricMonodromyConstruction'
MODES = ('relative-ruling-monodromy', 'cone-specialization',
         'vanishing-sphere-integral-lattice', 'local-kernel-resolution')
MAX_BITS = 64
MAX_WINDING = 16
MAX_POINT_ABS = 16
PRODUCT_VARIABLES = ('a', 'b', 'c', 'd', 't')
GRAPH_VARIABLES = PRODUCT_VARIABLES + ('x0', 'x1', 'x2', 'x3')


def _rat(value, nonzero=False):
    if type(value) is not str:
        raise ValueError('exact rational coordinate string')
    try:
        result = Q(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError('exact rational coordinate string') from None
    if max(abs(result.numerator).bit_length(), result.denominator.bit_length()) > MAX_BITS:
        raise ValueError('rational coordinate bit budget')
    if nonzero and not result:
        raise ValueError('split graph requires nonzero t; central cone uses a separate constructor')
    return result


def _integers(value):
    if (type(value) is not list or len(value) != 2 or
            any(type(k) is not int or abs(k).bit_length() > MAX_BITS for k in value)):
        raise ValueError('two exact integral ruling coefficients within the bit budget')
    return tuple(value)


def _point(value):
    if type(value) is not list or len(value) != 2:
        raise ValueError('two exact rational sphere coordinates')
    result = tuple(_rat(k) for k in value)
    if any(abs(k) > MAX_POINT_ABS for k in result):
        raise ValueError('native sphere chart radius budget')
    return result


def _variable(position, size):
    exponent = [0]*size
    exponent[position] = 1
    return {tuple(exponent): 1}


def _scale(poly, scalar):
    return {key: value*scalar for key, value in poly.items() if value*scalar}


def _add(*polys):
    result = {}
    for poly in polys:
        for exponent, value in poly.items():
            result[exponent] = result.get(exponent, 0)+value
    return {key: value for key, value in result.items() if value}


def _multiply(left, right):
    result = {}
    for exponent, value in left.items():
        for other, coefficient in right.items():
            combined = tuple(a+b for a, b in zip(exponent, other))
            result[combined] = result.get(combined, 0)+value*coefficient
    return {key: value for key, value in result.items() if value}


def _segre_polys(size=5):
    a, b, c, d, t = (_variable(i, size) for i in range(5))
    ad, bc = _multiply(a, d), _multiply(b, c)
    return (_scale(_multiply(t, _multiply(a, c)), 2),
            _scale(_multiply(t, _multiply(b, d)), 2),
            _multiply(t, _add(ad, _scale(bc, -1))), _add(ad, bc))


def _encoded_poly(poly):
    return [{'coefficient': value, 'exponents': list(exponent)}
            for exponent, value in sorted(poly.items())]


def polynomial_value(polynomial, coordinates):
    value = 0
    for term in polynomial:
        if len(term['exponents']) != len(coordinates):
            raise ValueError('polynomial variable count')
        monomial = term['coefficient']
        for coordinate, exponent in zip(coordinates, term['exponents']):
            monomial *= coordinate**exponent
        value += monomial
    return value


def segre(t, first, second):
    """Polynomial projective tuple, with central nonextension guarded."""
    if not t:
        raise ValueError('split Segre requires invertible t')
    a, b = first
    c, d = second
    if not (a or b) or not (c or d):
        raise ValueError('nonzero projective coordinate pairs')
    return (2*t*a*c, 2*t*b*d, t*(a*d-b*c), a*d+b*c)


def deck(first, second):
    a, b = first
    c, d = second
    return ((c, -d), (a, -b))


def inverse_chart(t, coordinates):
    """A literal nonzero column and row of the rank-one inverse matrix."""
    if not t:
        raise ValueError('inverse chart requires invertible t')
    x0, x1, x2, x3 = coordinates
    matrix = ((x0, x2+t*x3), (t*x3-x2, x1))
    if x0*x1+x2*x2-t*t*x3*x3:
        raise ValueError('point on the named split quadric')
    for i in range(2):
        for j in range(2):
            if matrix[i][j]:
                return {'guard': f'M[{i},{j}] != 0',
                        'first': tuple(matrix[k][j] for k in range(2)),
                        'second': tuple(matrix[i][k] for k in range(2))}
    raise ValueError('nonzero projective quadric coordinate tuple')


def actual_split_graph():
    f = _segre_polys(9)
    x = [_variable(5+i, 9) for i in range(4)]
    equations = []
    for i in range(4):
        for j in range(i+1, 4):
            equation = _add(_multiply(x[i], f[j]), _scale(_multiply(x[j], f[i]), -1))
            equations.append({'expression': f'x{i}*F{j}-x{j}*F{i}',
                              'polynomial': _encoded_poly(equation)})
    return {'variables': list(GRAPH_VARIABLES),
            'ambient': 'P1_a,b x P1_c,d x P3_x over Q[t,t^-1]',
            'Segre_tuple': '[2tac:2tbd:t(ad-bc):ad+bc]',
            'coordinate_polynomials': [_encoded_poly(poly) for poly in f],
            'equations': equations,
            'projective_saturation': 'by (a,b), (c,d), (x0,x1,x2,x3), with t inverted',
            'no_basepoint_proof': 'M_t(F)=2t*[a:b] column times [c:d] row; nonzero factors and 2t invertible',
            'inverse_matrix': [['x0', 'x2+t*x3'], ['t*x3-x2', 'x1']],
            'inverse_charts': [{'pivot': [i, j], 'guard': f'M[{i},{j}] != 0',
                                'first_factor': f'column {j}', 'second_factor': f'row {i}'}
                               for i in range(2) for j in range(2)],
            'central_extension': False,
            'central_hostile': {'product_point': [1, 0, 1, 0], 't': 0,
                'F': [0, 0, 0, 0], 'all_wedge_equations_vanish_for_arbitrary_x': True,
                'guard': 'these equations do not supply a central Segre isomorphism or graph'}}


def symbolic_identities():
    f0, f1, f2, f3 = _segre_polys()
    t = _variable(4, 5)
    equation = _add(_multiply(f0, f1), _multiply(f2, f2),
                    _scale(_multiply(_multiply(t, t), _multiply(f3, f3)), -1))
    # Substitute (a,b,c,d,t)->(c,-d,a,-b,-t) monomial by monomial.
    permutation = (2, 3, 0, 1, 4)
    transformed = []
    for poly in (f0, f1, f2, f3):
        target = {}
        for exponent, coefficient in poly.items():
            changed = [0]*5
            for i, power in enumerate(exponent):
                changed[permutation[i]] += power
            sign = (-1)**(exponent[1]+exponent[3]+exponent[4])
            key = tuple(changed)
            target[key] = target.get(key, 0)+sign*coefficient
        transformed.append(target)
    differences = [_add(left, right) for left, right in zip(transformed, (f0, f1, f2, f3))]
    if equation or any(differences):
        raise AssertionError('exact universal split/deck identity failed')
    return {'Q_t2_after_S_t_residual': _encoded_poly(equation),
            'S_minus_t_after_deck_plus_S_t_residuals': [_encoded_poly(p) for p in differences],
            'projective_deck_identity': 'S_-t(tau(p))=-S_t(p), hence the same projective point',
            'deck_product_map': '([a:b],[c:d])->([c:-d],[a:-b])',
            'inverse_matrix_identity': 'M_-t(x)=J M_t(x)^T J; J=diag(1,-1)',
            'deck_squared': 'identity on both projective factors'}


def family():
    return {'base_field': 'Q embedded in C; characteristic zero',
            'base': 'Spec Q[s,s^-1]', 'smooth_base': True,
            'compactified_base': 'Spec Q[s]',
            'family_equation': 'x0*x1+x2^2-s*x3^2=0 in P3 x A1_s',
            'smooth_fiber_guard': 's != 0',
            'total_space_smooth': {'gradient': ['x1', 'x0', '2*x2', '-2*s*x3', '-x3^2'],
                'proof': 'a common zero forces x0=x1=x2=x3=0, forbidden in P3'},
            'flatness': 'degree-two hypersurface fibers have the same Hilbert polynomial; equivalently homogeneous division with leading x2^2 gives a Q[s]-free graded ring',
            'split_cover': {'equation': 't^2=s', 'base': 'Spec Q[t,t^-1]',
                'finite_etale_degree': 2, 'deck': 't->-t',
                'global_square_root_section': False,
                'obstruction': 'valuation at s=0 of a square is even; valuation of s is one'},
            'central_fiber': {'equation': 'x0*x1+x2^2=0', 'rank': 3,
                'vertex': [0, 0, 0, 1], 'smooth': False},
            'ramified_cover_total_space': {'equation': 'x0*x1+x2^2-t^2*x3^2=0',
                'node_at_vertex': True, 'vertex_chart': 'x3=1; x0*x1+x2^2-t^2=0',
                'gradient': ['x1', 'x0', '2*x2', '-2*t'],
                'guard': 'base A1_t is smooth; ramified base-changed total space is singular at the vertex'},
            'nonconstant_as_embedded_family': True,
            'nonconstant_as_ruling_local_system': True,
            'isotrivial_after_split_cover': True,
            'scope': 'named relative projective hypersurface, not nonisotrivial abstract smooth quadrics'}


def ruling_closures():
    return {'ambient': 'ramified pullback Y over A1_t',
            'Lplus': {'ideal': ['x1', 'x2+t*x3'],
                'map': '([u:v],t)->([u:0:-t*v:v],t)',
                'flat_family': 'P1 x A1_t', 'special_fiber_ideal': ['x1', 'x2'],
                'special_multiplicity': 1,
                'split_product_identification': 'd=0; [a:b]=[u:2t*v]'},
            'Lminus': {'ideal': ['x1', 'x2-t*x3'],
                'map': '([u:v],t)->([u:0:t*v:v],t)',
                'flat_family': 'P1 x A1_t', 'special_fiber_ideal': ['x1', 'x2'],
                'special_multiplicity': 1,
                'split_product_identification': 'b=0; [c:d]=[u:2t*v]'},
            'intersection': {'ideal': ['x1', 'x2', 't*x3'],
                'generic_fiber': 'P=[1:0:0:0]', 'special_support': 'whole central line',
                'transversality_guard': 'the generic intersection number one is not a transverse central intersection'},
            'descended_hyperplane': {'ideal': ['x1'],
                'split_factorization': '(x2+t*x3)*(x2-t*x3)=0',
                'generic_cycle': 'Lplus+Lminus', 'central_scheme': 'x1=x2^2=0',
                'central_cycle': '2*ell', 'reduced_support': 'ell={x1=x2=0}',
                'deck_invariant': True},
            'specialization_scope': 'flat named closures over A1_t and their scheme fibers; not a general specialization functor'}


def local_algebra(length):
    """Generic central quotient K[e]/e^length, with K=Q(x3/x0)."""
    if type(length) is not int or length not in (1, 2):
        raise ValueError('only the named reduced-line and double-line algebras')
    return {'coefficient_field': 'K=Q(x3/x0)', 'ring': f'K[e]/(e^{length})',
            'basis_exponents': list(range(length)), 'length': length,
            'multiplication_e': [[i+1, i, 1] for i in range(length-1)],
            'residue_field': 'K', 'local': True, 'reduced': length == 1,
            'nilpotency_index': length,
            'derivation': 'x0=1 chart: x1=-x2^2 at t=0; e=x2; x1=0 imposes e^2=0, an individual ruling imposes e=0'}


def monodromy(coefficients, winding):
    a, b = coefficients
    if type(winding) is not int:
        raise ValueError('integer winding')
    transported = (b, a) if winding % 2 else (a, b)
    return {'analytic_loop': 's(theta)=s0*exp(2*pi*i*winding*theta)',
            'lift': 't(theta)=t0*exp(pi*i*winding*theta)',
            'actual_transport': 'p fixed in P1 x P1 -> S_t(theta)(p)',
            'endpoint_comparison': 'odd winding compares S_-t0 with S_t0 through tau; even winding is identity',
            'winding': winding, 'H2_Z_basis': ['Lplus', 'Lminus'],
            'H2_Z_matrix': [[0, 1], [1, 0]] if winding % 2 else [[1, 0], [0, 1]],
            'input_cycle': list(coefficients), 'transported_cycle': list(transported),
            'invariant_generator': [1, 1], 'anti_invariant_generator': [1, -1],
            'single_ruling_descends': False,
            'named_hyperplane_descends': True}


def lattice(coefficients):
    a, b = coefficients
    sum_coordinate, difference_coordinate = Q(a+b, 2), Q(a-b, 2)
    return {'nearby_lattice': 'Z Lplus direct_sum Z Lminus',
            'intersection_matrix': [[0, 1], [1, 0]],
            'H': [1, 1], 'delta': [1, -1],
            'sum_difference_matrix_columns': [[1, 1], [1, -1]],
            'determinant': -2, 'index_in_nearby_lattice': 2,
            'invariant_lattice_saturated': True, 'anti_invariant_lattice_saturated': True,
            'their_sum_saturated': False,
            'integral_membership_criterion': 'a and b have the same parity',
            'cycle_coordinates': list(coefficients),
            'H_delta_coordinates': [str(sum_coordinate), str(difference_coordinate)],
            'in_sum_difference_sublattice': (a-b) % 2 == 0,
            'rational_projectors': {'plus': ['1/2', '1/2'], 'minus': ['1/2', '-1/2'],
                'integral_endomorphisms': False,
                'hostile': 'Lplus has half-integral H,delta coordinates; rational projectors cannot be cast to integral cycles'},
            'vanishing_self_intersection': -2,
            'Cartier_specialization_of_invariant_H': 2,
            'nonclaim': 'index two concerns the displayed lattice, not a nonsaturated invariant sublattice'}


def specialization(coefficients):
    degree = sum(coefficients)
    return {'input_relative_cycle': list(coefficients), 'central_Weil_coefficient': degree,
            'matrix_on_named_closure_cycles': [[1, 1]],
            'kernel_generator': [1, -1], 'image': 'Z ell',
            'central_Weil_cycle_Cartier_as_class': degree % 2 == 0,
            'Cartier_class_image_in_CH1': '2 Z ell',
            'local_saturation_index': 2,
            'individual_ruling_local_algebra': local_algebra(1),
            'hyperplane_local_algebra': local_algebra(2),
            'normal_local_model': {'chart': 'x3=1 at cone vertex',
                'ring': 'Q[u,v,z]/(u*v+z^2), localized at (u,v,z)',
                'invariant_model': 'Q[p,q]^(p,q)->(-p,-q); u=p^2,v=-q^2,z=p*q',
                'line_prime': '(v,z)', 'principal_divisor': 'div(v)=2 ell',
                'minimal_generators_of_line_prime': 2,
                'nonCartier_proof': 'v,z are linearly independent in I/mI by homogeneous degree one; a nonzero principal ideal has one generator'},
            'global_cycle_group_argument': {'cone_open': 'x1!=0 is A2 with coordinates x2/x1,x3/x1',
                'closed_complement_support': 'ell=P1={x1=x2=0}, with its reduced scheme structure',
                'localization_inputs': ['CH1(A2)=0', 'CH1(P1)=Z[P1]',
                                        'CH1(closed)->CH1(cone)->CH1(open)->0'],
                'injectivity': 'projective degree sends a line to one and kills rational equivalences',
                'conclusion': 'CH1(cone)=Cl(cone)=Z ell',
                'Cartier_class_image_proof': 'normal Cartier-to-Weil inclusion; odd multiples fail locally, every even multiple realized by O(k) hyperplane Cartier divisor'},
            'variance_guard': 'this is flat-closure algebraic specialization, not a topological cohomology pullback through the singular fiber',
            'effectivity': all(k >= 0 for k in coefficients)}


def sphere_point(t, point, chart='a=1'):
    """Exact complex coordinate pairs for the actual antiholomorphic graph."""
    if not t:
        raise ValueError('smooth vanishing sphere requires nonzero t')
    x, y = point
    r = x*x+y*y
    if chart == 'a=1':
        coordinates = ((2*t*x, -2*t*y), (2*t*x, 2*t*y), (t*(1-r), 0), (1+r, 0))
    elif chart == 'b=1':
        coordinates = ((2*t*x, 2*t*y), (2*t*x, -2*t*y), (t*(r-1), 0), (1+r, 0))
    else:
        raise ValueError('one of the two complete P1 sphere charts')
    return tuple(tuple(Q(k) for k in coordinate) for coordinate in coordinates)


def _complex_product(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def sphere(t, point):
    coordinates = sphere_point(t, point)
    first = _complex_product(coordinates[0], coordinates[1])
    second = _complex_product(coordinates[2], coordinates[2])
    third = _complex_product(coordinates[3], coordinates[3])
    residual = tuple(first[i]+second[i]-t*t*third[i] for i in range(2))
    if any(residual):
        raise AssertionError('actual sphere not on the named quadric')
    x, y = point
    radius = x*x+y*y
    return {'actual_domain': 'P1(C) positively oriented by first factor',
            'graph': '([a:b],[bar b:bar a]) in P1 x P1',
            'map': 'S_t([a:b],[bar b:bar a])',
            'first_chart': '[2t*bar z:2t*z:t*(1-|z|^2):1+|z|^2]',
            'second_chart': '[2t*xi:2t*bar xi:t*(|xi|^2-1):1+|xi|^2]',
            'overlap': 'xi=1/z; homogeneous tuples differ by |z|^-2',
            'sample_complex_projective_coordinates': [[str(k) for k in coordinate] for coordinate in coordinates],
            'sample_affine_x3_one': [[str(k/coordinates[3][0]) for k in coordinate] for coordinate in coordinates[:3]],
            'sample_quadric_complex_residual': [str(k) for k in residual],
            'real_sphere_for_positive_real_t': 'u=t(X+iY),v=t(X-iY),z=tZ; X^2+Y^2+Z^2=1',
            'orientation_guard': 'first P1 orientation; it is the negative of outward sphere orientation in these X,Y,Z coordinates',
            'uniform_shrink': 'absolute values of the first three affine coordinates are at most |t|; x3=1; limit is [0:0:0:1]',
            'fundamental_H2_Z_class': [1, -1],
            'class_proof': 'projections have degrees +1 and -1; product H2 basis is the two actual rulings',
            'normalized_transport_forms': {'eta1': '(S_t^-1)^*pr1^*eta', 'eta2': '(S_t^-1)^*pr2^*eta',
                'eta': 'dx wedge dy/(pi*(1+|z|^2)^2)',
                'periods_on_rulings': [[1, 0], [0, 1]], 'periods_on_sphere': [1, -1],
                'deck_pullback': 'tau^*eta1=eta2, tau^*eta2=eta1',
                'proof': 'J:z->-z preserves eta; r:z->1/bar z pulls eta back to -eta; integral_P1 eta=1'},
            'deck_on_sphere': 'z->-1/bar z, antipodal map of degree -1',
            'sample_antipodal_first_chart': None if not radius else [str(-x/radius), str(-y/radius)],
            'chain_boundary_nonclaim': 'continuous shrink of an embedded sphere is supplied; no integral singular-chain thimble or generic filler is emitted',
            'sphere_cycle_effectivity': False}


def kernel_chart(t, fiber, slope, chart='u=1'):
    """Actual affine A3 chart on the local kernel-line incidence resolution."""
    if chart == 'u=1':
        x1, alpha = fiber, slope
        coordinates = (-(2*t+x1*alpha)*alpha, x1, t+x1*alpha, t)
        kernel = (1, alpha)
    elif chart == 'v=1':
        x0, beta = fiber, slope
        coordinates = (x0, -(2*t+x0*beta)*beta, -t-x0*beta, t)
        kernel = (beta, 1)
    else:
        raise ValueError('one of the two local kernel charts')
    return coordinates, kernel


def local_resolution(t, point):
    slope, fiber = point
    samples = {}
    for chart in ('u=1', 'v=1'):
        (x0, x1, x2, parameter), (u, v) = kernel_chart(t, fiber, slope, chart)
        residuals = (x0*u+(x2+parameter)*v, (parameter-x2)*u+x1*v,
                     x0*x1+x2*x2-parameter*parameter)
        if any(residuals):
            raise AssertionError('actual incidence chart identity failed')
        samples[chart] = {'coordinates_x0_x1_x2_t': [str(k) for k in (x0, x1, x2, parameter)],
                          'kernel_u_v': [str(k) for k in (u, v)],
                          'incidence_and_quadric_residuals': [str(k) for k in residuals]}
    paths = []
    for k in (0, 1):
        paths.append({'k': k, 'source_chart': 'u=1,alpha=0,x1=k*t',
                      'source_limit_kernel': [1, 0],
                      'source_node_coordinates': '[0,k*t,t,t]',
                      'deck_image_base_coordinates': '[0,k*t,t,-t]',
                      'deck_kernel_for_t_nonzero': [k, 2],
                      'deck_limit_kernel': [k, 2]})
    return {'scope': 'affine vertex chart x3=1 only; no global resolved P3 family',
            'origin': 'root local matrix derivation after the observed ramified node',
            'incidence': {'ambient': '{x0*x1+x2^2-t^2=0} x P1_[u:v]',
                'equations': ['x0*u+(x2+t)*v=0', '(t-x2)*u+x1*v=0'],
                'projective_saturation': 'by (u,v)',
                'projection': 'forget [u:v]', 'proper': True,
                'proper_proof': 'closed incidence in node times projective P1',
                'isomorphism_off_node': 'nonzero determinant-zero matrix has rank one and a unique kernel line',
                'exceptional_fiber': 'P1 over x0=x1=x2=t=0',
                'exceptional_fiber_only_here': 'M_t=0 forces all four affine coordinates zero'},
            'charts': {'u=1': {'free_coordinates': ['t', 'x1', 'alpha=v/u'],
                    'x2': 't+x1*alpha', 'x0': '-(2*t+x1*alpha)*alpha'},
                'v=1': {'free_coordinates': ['t', 'x0', 'beta=u/v'],
                    'x2': '-t-x0*beta', 'x1': '-(2*t+x0*beta)*beta'}},
            'smooth_total_space': 'two genuine affine A3 charts, with polynomial inverse given by the three free coordinates',
            'smooth_morphism_to_A1_t': 't is a free coordinate in both charts',
            'transition': {'guard': 'alpha != 0', 'beta': '1/alpha',
                'x0': '-(2*t+x1*alpha)*alpha', 'inverse_x1': '-(2*t+x0*beta)*beta'},
            'central_fiber': {'transition': 'x0=-alpha^2*x1; beta=1/alpha',
                'line_bundle': 'O_P1(-2), fiber coordinates x1 and -x0',
                'exceptional_zero_section': 'x1=0 on u=1; x0=0 on v=1',
                'exceptional_normal_bundle': 'O_P1(-2)'},
            'strict_transform_line_closures': {
                'Lplus': {'v_chart_equation': 'beta=0', 'central_cycle': 'F',
                          'generic_multiplicity': 1},
                'Lminus': {'v_chart_equation': '2*t+x0*beta=0', 'central_equation': 'x0*beta=0',
                           'central_cycle': 'E+F', 'generic_multiplicities': [1, 1]},
                'hyperplane': {'v_chart_equation': 'beta*(2*t+x0*beta)=0',
                               'central_equation': 'x0*beta^2=0', 'central_cycle': 'E+2*F',
                               'generic_multiplicities_E_F': [1, 2]},
                'projection': 'E is contracted; F maps isomorphically to affine part of ell'},
            'sample_charts': samples,
            'deck_nonlift': {'target': 'same chosen kernel resolution',
                'paths': paths, 'common_source_exceptional_limit': [1, 0],
                'distinct_target_limits': [[0, 1], [1, 2]],
                'conclusion': 'no continuous extension of deck transport to this same chosen resolution',
                'guard': 'off-node lift is unique; two paths to one point have different projective limits'},
            'deck_changes_resolution': 'M_-t=J*M_t^T*J sends kernel-line incidence to left-kernel/cokernel-line incidence',
            'nonclaim': 'no deck-equivariant choice of this resolution and no global resolution gluing asserted'}


def fixture(mode=MODES[0], t=None, cycle_coefficients=None, winding=None, sphere_coordinates=None):
    if mode not in MODES:
        raise ValueError('reviewed relative quadric mode')
    return {'schema': SCHEMA, 'mode': mode, 'split_coordinate': '1' if t is None else t,
            'cycle_coefficients': [2, -1] if cycle_coefficients is None else cycle_coefficients,
            'winding': 1 if winding is None else winding,
            'sphere_coordinates': ['1/2', '1/3'] if sphere_coordinates is None else sphere_coordinates,
            'receiver': 'named relative quadric x0*x1+x2^2-s*x3^2=0',
            'base': 'smooth Gm_s with A1_s compactification; split cover t^2=s',
            'branch': 'supplied nonzero split-cover coordinate; no global square-root section',
            'coefficient': 'Z relative cycles and Betti lattice; Q exact local algebra',
            'grading': 'codimension-one algebraic cycles; H2 Betti classes and degree-two forms',
            'orientation': 'positive complex rulings; sphere oriented by first P1',
            'variance': 'actual deck transport and named flat-closure cycle specialization',
            'degeneration': 'central cone Weil cycles; Cartier-class image is twice the line lattice',
            'realization': 'actual projective split graph, flat line closures and embedded antiholomorphic sphere',
            'automatic_promotions': 0}


def construction_packet(mode, t, coefficients, winding, point):
    if mode not in MODES:
        raise ValueError('reviewed relative quadric construction mode')
    common = {'named_family': family(), 'actual_split_graph': actual_split_graph(),
              'universal_symbolic_checks': symbolic_identities(),
              'actual_relative_line_closures': ruling_closures(),
              'sample_cover_point': {'t': str(t), 's': str(t*t)},
              'native_budgets': {'rational_coordinate_bits': MAX_BITS,
                  'cycle_coefficient_bits': MAX_BITS, 'winding_absolute_max': MAX_WINDING,
                  'sphere_chart_coordinate_absolute_max': MAX_POINT_ABS,
                  'allocated_local_algebra_max_dimension': 2},
              'authority': 'advisory receiver-local proof and exact finite computations; root adjudication only',
              'formal_verification': False,
              'unchanged_obligations': ['general ruling triple five-filler', 'general ambient seven-filler',
                  'generic geometric or cochain producer', 'standing global Hodge/period adapter',
                  'original Work2 phase/radius benchmark']}
    if mode == MODES[0]:
        common['monodromy'] = monodromy(coefficients, winding)
        common['integral_lattice'] = lattice(coefficients)
    elif mode == MODES[1]:
        common['named_specialization'] = specialization(coefficients)
    elif mode == MODES[2]:
        common['actual_vanishing_sphere'] = sphere(t, point)
        common['monodromy'] = monodromy((1, -1), winding)
        common['integral_lattice'] = lattice(coefficients)
    else:
        common['actual_local_kernel_resolution'] = local_resolution(t, point)
    return {'output_sort': OUTPUT_SORT, 'mode': mode, 'construction': common,
            'automatic_promotions': 0}


def receive_packet(packet):
    if type(packet) is not dict or packet.get('mode') not in MODES:
        raise ValueError('reviewed relative quadric native packet')
    t = _rat(packet.get('split_coordinate'), True)
    coefficients = _integers(packet.get('cycle_coefficients'))
    point = _point(packet.get('sphere_coordinates'))
    winding = packet.get('winding')
    if type(winding) is not int or abs(winding) > MAX_WINDING:
        raise ValueError('exact winding integer within native bound')
    expected = fixture(packet['mode'], packet['split_coordinate'], packet['cycle_coefficients'],
                       winding, packet['sphere_coordinates'])
    if json.dumps(packet, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError('changed family, base, branch, coefficient, orientation, degeneration or realization guard')
    result = construction_packet(packet['mode'], t, coefficients, winding, point)
    return {'accepted': True, 'analysis': {'input': deepcopy(packet), 'result': result},
            'automatic_promotions': 0}


def evidence(validation=None):
    paths = ['apoly/theory355_geometry.py', 'tests/test_theory355_geometry.py',
             'theory355-geometry.md', 'next-campaign-after-theory354.md',
             'theory354-geometry_v2.md', 'theory353-geometry.md',
             'theory355-baseline.json', 'theory355-scope.md',
             'theory355-blind-halo.json', 'theory355-source-packet.json',
             'theory355-source-reading.md']
    payload = {'schema': 'Theory355RelativeQuadricMonodromyEvidence-v1',
               'baseline_commit': BASELINE, 'blind_halo_sha256': BLIND_SHA256,
               'baseline_versions': json.loads((ROOT/'theory355-baseline.json').read_text())['data'],
               'automatic_promotions': 0, 'formal_verification': False,
               'authority': 'advisory written receiver-local proof and exact finite computations',
               'first_origin': 'direct family/deck/closure/shrinking-sphere derivation before fresh corpus intake; local resolution from root matrix argument after node observation',
               'standard_source_dependencies': [
                   {'tag': '02RV', 'role': 'rational equivalence definition; explicit UFD principal divisors on A2'},
                   {'tag': '02RX', 'role': 'cycle localization with reduced complement ell=P1'},
                   {'tag': '02S2', 'role': 'proper closed-immersion push to P3 preserves rational equivalence'},
                   {'tag': '02TX', 'role': 'rank-four projective bundle over point gives CH1(P3)=Z'},
                   {'tag': '0BE8', 'role': 'normal integral Noetherian Pic-to-Cl injection; no automatic surjectivity'}],
               'native_execution': {mode: receive_packet(fixture(mode)) for mode in MODES},
               'exact_hostiles': {'odd_cycle': lattice((1, 0)),
                   'central_double_line': local_algebra(2),
                   'ramified_total_space': family()['ramified_cover_total_space'],
                   'failed_central_graph': actual_split_graph()['central_hostile'],
                   'resolution_deck_nonlift': local_resolution(Q(1), (Q(1, 2), Q(1, 3)))['deck_nonlift']},
               'nonclaims': ['no global square-root on Gm_s', 'no smooth central quadric',
                   'no smooth ramified base-change total space', 'no central Segre extension',
                   'no integral rational-projector cast', 'no arbitrary specialization API',
                   'no generic singular-chain thimble/filler', 'no generic filtered Hodge closure',
                   'no global resolved P3 family', 'no deck lift to the same chosen local kernel resolution',
                   'no Lean/kernel verification'],
               'pins': [{'path': path, 'sha256': sha256((ROOT/path).read_bytes()).hexdigest()} for path in paths]}
    if validation is not None:
        payload['executed_validation'] = validation
    return payload


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet')
    parser.add_argument('--fixture', choices=MODES)
    parser.add_argument('--evidence', action='store_true')
    parser.add_argument('--validation-json')
    args = parser.parse_args()
    if args.packet:
        print(json.dumps(receive_packet(json.loads(Path(args.packet).read_text())), indent=2, sort_keys=True))
    elif args.fixture:
        print(json.dumps(fixture(args.fixture), indent=2, sort_keys=True))
    elif args.evidence:
        validation = json.loads(Path(args.validation_json).read_text()) if args.validation_json else None
        (ROOT/'theory355-geometry-evidence.json').write_text(json.dumps(evidence(validation), indent=2, sort_keys=True)+'\n')
        print('PASS Theory355 relative quadric graph/deck, degeneration and actual vanishing sphere')
    else:
        parser.print_help()
