"""A native weak Dirichlet inverse, plus two exact finite mechanism kernels.

The PDE output is the uniquely defined H0^1 weak solution of the written
Lax--Milgram argument.  This module binds supplied forcing and exact estimates;
it does not emit a numerical or closed-form solution function.
"""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from math import factorial

from theory327_geometric import Laurent
from theory327_spectral import determinant
from theory329_metric import rational, symbolic_operator_certificate


def _polynomial(terms):
    if type(terms) is not list or not 0 <= len(terms) <= 32:
        raise ValueError('zero to32 explicit polynomial terms required')
    values, seen = {}, set()
    for term in terms:
        if type(term) is not dict or set(term) != {'exponents', 'coefficient'}:
            raise ValueError('literal polynomial monomial required')
        exponents = term['exponents']
        if (type(exponents) is not list or len(exponents) != 4 or
                any(type(e) is not int or not 0 <= e <= 8 for e in exponents) or
                sum(exponents) > 8):
            raise ValueError('nonnegative total degree at most8 required')
        key = tuple(exponents)
        coefficient = rational(term['coefficient'])
        if not coefficient or abs(coefficient) > 16 or key in seen:
            raise ValueError('distinct nonzero monomials with bounded coefficients required')
        seen.add(key)
        values[key] = coefficient
    if list(values) != sorted(values):
        raise ValueError('polynomial terms must have canonical exponent order')
    return Laurent(4, values)


def _disk_angular_factor(i, j):
    m, n = i//2, j//2
    return Q(factorial(2*m)*factorial(2*n),
             4**(m+n)*factorial(m)*factorial(n)*factorial(m+n))


def _radial_density_integral(beta):
    """J_beta = integral_0^1 r^beta*(1+r+r²)/(1+r)² dr.

    Returns exact rational constant and coefficient of log2.
    """
    constant, logarithm = Q(0), Q(1)  # integral 1/(1+r) = log2
    for m in range(1, beta+1):
        constant, logarithm = Q(1, m)-constant, -logarithm
    return Q(1, beta+1)+Q(1, 2)-(beta+1)*constant, -(beta+1)*logarithm


def polynomial_weighted_integral(polynomial, a):
    """Integral of a polynomial against the actual A1 density on Omega.

    The value is pi²*(constant+log2_coefficient*log2), never quadrature.
    """
    constant, logarithm = Q(0), Q(0)
    for exponents, coefficient in polynomial.terms.items():
        if any(e % 2 for e in exponents):
            continue
        i, j, k, ell = exponents
        alpha, beta = (i+j)//2, (k+ell)//2
        angular = _disk_angular_factor(i, j)*_disk_angular_factor(k, ell)
        polynomial_part = a**(alpha+2)/Q(alpha+2)*(
            Q(1, beta+1)+Q(4, beta+2)+Q(1, beta+3))
        radial_constant, radial_log = _radial_density_integral(beta)
        constant += coefficient*angular*(polynomial_part+
                                         a**(alpha+1)/Q(alpha+1)*radial_constant)
        logarithm += coefficient*angular*a**(alpha+1)/Q(alpha+1)*radial_log
    return {'factor': 'pi^2', 'constant': str(constant),
            'log2_coefficient': str(logarithm),
            'definition': 'pi^2*(constant+log2_coefficient*log(2))'}


def dirichlet_forcing(radius='1/16', scale='1', patch_id=0, forcing=None):
    R, s = map(rational, (radius, scale))
    if not 0 < R <= Q(1, 16) or not Q(1, 16) <= s <= 16:
        raise ValueError('positive inherited radius and scale bounds required')
    if type(patch_id) is not int or not 0 <= patch_id < 16:
        raise ValueError('one of16 integral marked patch IDs required')
    a = R**4/128
    M, Dmax = 4+5*a, 1+6*a
    C2 = 16*a*M*Dmax
    if forcing is None:
        forcing = {'kind': 'polynomial', 'terms': [
            {'exponents': [0, 0, 0, 0], 'coefficient': '1'}]}
    if type(forcing) is not dict or type(forcing.get('kind')) is not str:
        raise ValueError('literal supplied forcing encoding required')
    if forcing['kind'] == 'polynomial':
        if set(forcing) != {'kind', 'terms'}:
            raise ValueError('unknown polynomial forcing field')
        f = _polynomial(forcing['terms'])
        B = sum(abs(v) for v in f.terms.values())
        integral = polynomial_weighted_integral(f, a)
        norm_squared = polynomial_weighted_integral(f*f, a)
        normalized = {'kind': 'polynomial', 'terms': f.rows()}
        compact_range_separator = 'default f=1 has positive integral, hence cannot be Delta of a compactly supported potential'
    elif forcing['kind'] == 'harmonic-moment-bump':
        if set(forcing) != {'kind', 'amplitude'}:
            raise ValueError('unknown inherited bump forcing field')
        amplitude = rational(forcing['amplitude'])
        if not amplitude or abs(amplitude) > 16:
            raise ValueError('nonzero bounded bump amplitude required')
        B = abs(amplitude)
        normalized = {'kind': 'harmonic-moment-bump', 'amplitude': str(amplitude),
                      'formula': 'f=amplitude*x*b(2*e/a)*b(2*r)'}
        integral = {'exact': '0 by x parity of the actual density'}
        norm_squared = {'exact': 'integral_Omega amplitude^2*x^2*b(2*e/a)^2*b(2*r)^2*D dxdy dpdq'}
        compact_range_separator = 'integral x*f*dV_g is nonzero while every Delta_g(C_c^infinity(Omega)) has zero x moment'
    else:
        raise ValueError('unsupported supplied forcing kind')
    # The coordinate domain is contained in |x|,|y|,|p|,|q|<1.
    forcing_norm_upper_squared = 10*a*Dmax*B*B
    return {
        'schema': 'Theory330A1WeakDirichlet-v1',
        'carrier': 'unchanged marked Kummer resolution, one actual A1 chart',
        'radius': str(R), 'scale': str(s), 'patch_id': patch_id,
        'a': str(a), 'domain': 'Omega={x^2+y^2<a,p^2+q^2<1}',
        'domain_rho_fourth_upper_bound': str(4*a),
        'actual_A1_region_rho_fourth_bound': str((R/2)**4),
        'boundary': 'e=a or r=1; u=0 exceptional curve is interior, not a boundary',
        'solution_space': 'H0^1(Omega) with zero Dirichlet trace; no mean constraint',
        'supplied_forcing': deepcopy(normalized),
        'forcing_geometric_integral': integral, 'forcing_L2_norm_squared': norm_squared,
        'forcing_L2_norm_squared_upper_bound': str(forcing_norm_upper_squared),
        'forcing_constructed_as_Laplacian_of_potential': False,
        'forcing_need_not_have_mean_zero': True,
        'weak_equation': 'integral_Omega grad(u)^T W grad(v) dx=integral_Omega f*v*D dx for every v in H0^1(Omega)',
        'positive_Laplacian': 'd_g^*d=-D^-1 div(W grad)',
        'density_lower_bound': '1/4', 'density_upper_bound': str(Dmax),
        'metric_eigenvalue_upper_bound': str(M),
        'W_eigenvalue_lower_bound': str(1/(4*M)), 'W_eigenvalue_upper_bound': str(M),
        'poincare_squared': str(C2),
        'inverse_L2_operator_norm_upper_bound': str(C2),
        'gradient_energy_squared_upper_factor': str(C2),
        'solution_L2_norm_squared_upper_bound': str(C2*C2*forcing_norm_upper_squared),
        'solution_gradient_energy_upper_bound': str(C2*forcing_norm_upper_squared),
        'unique_weak_solution_defined': True,
        'solution_definition': 'Lax-Milgram/Riesz inverse of the coercive actual Dirichlet form',
        'equivalent_variational_definition': 'unique minimizer of one_half*E(v)-integral f*v*dV_g on H0^1(Omega)',
        'solution_function_emitted': False, 'numerical_PDE_solver_claimed': False,
        'theorem_scope': 'every actual f in L2(Omega,dV_g); runtime binds bounded rational polynomials or the inherited smooth bump',
        'old_compact_support_range_separator': compact_range_separator,
        'zero_extension_is_global_green_solution': False,
        'boundary_flux_debt': 'zero extension retains conormal boundary distribution; it does not solve the global equation with forcing alone',
        'harmonic_moment_flux_identity': 'integral_Omega x*f*dV_g=-<conormal_flux,trace(x)>',
        'global_gap_Ricci_flatness_or_Kahler_claimed': False,
        'local_operator_certificate': symbolic_operator_certificate(),
        'automatic_promotions': 0}


def overlap_observability(vectors, weights):
    """Exact finite observation coercivity, not graph-only descent."""
    if type(vectors) is not list or not 1 <= len(vectors) <= 16:
        raise ValueError('one to16 literal observation vectors required')
    if type(vectors[0]) is not list or not 1 <= len(vectors[0]) <= 4:
        raise ValueError('ambient observation dimension one to4 required')
    n = len(vectors[0])
    if (any(type(v) is not list or len(v) != n for v in vectors) or
            type(weights) is not list or len(weights) != len(vectors)):
        raise ValueError('matching literal observation vectors and weights required')
    values = [[rational(v) for v in row] for row in vectors]
    ws = [rational(v) for v in weights]
    if any(v <= 0 for v in ws) or any(abs(v) > 16 for row in values for v in row):
        raise ValueError('positive weights and bounded vector coordinates required')
    gram = [[sum(w*v[i]*v[j] for w, v in zip(ws, values))
             for j in range(n)] for i in range(n)]
    minors = [determinant([row[:k] for row in gram[:k]]) for k in range(1, n+1)]
    if any(v <= 0 for v in minors):
        raise ValueError('overlap observations do not detect the whole ambient gauge')
    trace = sum(gram[i][i] for i in range(n))
    lower = minors[-1]/trace**(n-1)
    return {'schema': 'Theory330FiniteOverlapObservability-v1',
            'observation_Gram': [[str(v) for v in row] for row in gram],
            'leading_principal_minors': [str(v) for v in minors],
            'coercivity_squared_lower_bound': str(lower),
            'inequality': 'sum_i w_i*|A*v_i|^2 >= lower_bound*|A|_F^2 for every rectangular A',
            'overlap_geometry_is_an_input': True,
            'source_open_sphere_overlap_not_inferred_from_finite_probes': True,
            'connected_graph_alone_certifies_gluing': False,
            'global_higher_comparison_or_PDE_gluing_claimed': False,
            'automatic_promotions': 0}


def flip_witness(matrix, shifts, signs=None):
    """Bounded symmetric signed quadratic kernel; no basis optimization cast."""
    if type(matrix) is not list or not 1 <= len(matrix) <= 8:
        raise ValueError('one to8 literal symmetric rows required')
    n = len(matrix)
    if any(type(row) is not list or len(row) != n for row in matrix):
        raise ValueError('square literal matrix required')
    a = [[rational(v) for v in row] for row in matrix]
    if any(a[i][j] != a[j][i] for i in range(n) for j in range(n)):
        raise ValueError('variational symmetrization premise is missing')
    if any(a[i][i] <= 0 for i in range(n)) or any(abs(v) > 16 for row in a for v in row):
        raise ValueError('positive diagonal and bounded matrix required')
    if type(shifts) is not list or len(shifts) != n:
        raise ValueError('matching literal shift vector required')
    d = [rational(v) for v in shifts]
    if any(abs(v) > 16 for v in d):
        raise ValueError('bounded shifts required')
    def potential(eps):
        return sum(eps[i]*a[i][j]*eps[j] for i in range(n) for j in range(n))-2*sum(eps[i]*d[i] for i in range(n))
    enumerated = signs is None
    if enumerated:
        signs = list(max(product((-1, 1), repeat=n), key=potential))
    if (type(signs) is not list or len(signs) != n or
            any(type(v) is not int or v not in (-1, 1) for v in signs)):
        raise ValueError('literal signs, not booleans, required')
    margins = [signs[j]*(sum(a[j][i]*signs[i] for i in range(n))-d[j])-a[j][j]
               for j in range(n)]
    differences = []
    for j in range(n):
        flipped = signs.copy()
        flipped[j] *= -1
        difference = potential(signs)-potential(flipped)
        if difference != 4*margins[j]:
            raise ArithmeticError('signed quadratic flip identity failed')
        differences.append(difference)
    if any(v < 0 for v in margins):
        raise ValueError('supplied sign point is not flip-local-maximal')
    return {'schema': 'Theory330SymmetricFlipWitness-v1', 'signs': signs.copy(),
            'flip_differences': [str(v) for v in differences],
            'signed_threshold_margins': [str(v) for v in margins],
            'simultaneous_normalized_slab_avoidance': True,
            'slab_scope': 'OPEN slabs |ell_j(z)-c_j|<1; witness meets weak >=1 thresholds',
            'strict_threshold_or_closed_slab_avoidance_claimed': False,
            'normalized_functionals': 'ell_j(z)=sum_i A_ji*z_i/A_jj; c_j=d_j/A_jj',
            'witness_Euclidean_norm_squared': n,
            'bounded_sign_enumeration': enumerated, 'sign_search_space_size': 2**n if enumerated else None,
            'arbitrary_functionals_basis_minimization_constructed': False,
            'native_metric_forcing_cast_claimed': False, 'automatic_promotions': 0}


def fixture(mode='dirichlet-forcing'):
    if mode == 'dirichlet-forcing':
        return {'mode': mode, 'receiver': 'actual-A1-patch-Dirichlet-weak',
                'coefficient': 'real-L2-with-exact-rational-forcing-encoding',
                'metric': 'inherited-A1-Euclidean-plus-Fubini-Study',
                'radius': '1/16', 'scale': '1', 'patch_id': 0,
                'boundary_condition': 'H0^1-zero-trace', 'mean_condition': 'none',
                'forcing': {'kind': 'polynomial', 'terms': [
                    {'exponents': [0, 0, 0, 0], 'coefficient': '1'}]}}
    if mode == 'overlap-observability':
        return {'mode': mode, 'receiver': 'finite-real-overlap-observability',
                'vectors': [['1', '0'], ['0', '1']], 'weights': ['1', '1']}
    if mode == 'flip-witness':
        return {'mode': mode, 'receiver': 'finite-real-symmetric-flip-kernel',
                'matrix': [['1', '1/2'], ['1/2', '1']], 'shifts': ['0', '0'],
                'signs': None}
    raise ValueError('unsupported native metric/mechanism mode')


def receive_packet(packet):
    if type(packet) is not dict or type(packet.get('mode')) is not str:
        raise ValueError('literal named metric packet required')
    mode = packet['mode']
    expected = fixture(mode)
    variable = {'dirichlet-forcing': {'radius', 'scale', 'patch_id', 'forcing'},
                'overlap-observability': {'vectors', 'weights'},
                'flip-witness': {'matrix', 'shifts', 'signs'}}[mode]
    if set(packet) != set(expected) or any(
            type(packet[k]) is not type(expected[k]) or packet[k] != expected[k]
            for k in set(expected)-variable):
        raise ValueError('changed metric, coefficient, domain, mean, or boundary guard')
    if mode == 'dirichlet-forcing':
        result = dirichlet_forcing(packet['radius'], packet['scale'], packet['patch_id'], packet['forcing'])
    elif mode == 'overlap-observability':
        result = overlap_observability(packet['vectors'], packet['weights'])
    else:
        result = flip_witness(packet['matrix'], packet['shifts'], packet['signs'])
    return {'input': deepcopy(packet), 'result': deepcopy(result), 'automatic_promotions': 0}


def certificate():
    bump = fixture()
    bump['forcing'] = {'kind': 'harmonic-moment-bump', 'amplitude': '1'}
    return {'schema': 'Theory330MetricEvidence-v1',
            'constant_forcing': receive_packet(fixture()),
            'old_harmonic_moment_hostile_now_Dirichlet': receive_packet(bump),
            'overlap': receive_packet(fixture('overlap-observability')),
            'flip': receive_packet(fixture('flip-witness')), 'automatic_promotions': 0}
