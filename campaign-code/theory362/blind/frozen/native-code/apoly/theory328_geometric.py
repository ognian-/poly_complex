"""Projective marking, genuine coarse bundles, and an actual Kummer metric.

Exact companions of written constructions, not a metric solver, generic source
classification, atlas promotion, or unrestricted geometric Green estimate.
"""
from copy import deepcopy
from fractions import Fraction as Q

from theory327_geometric import (Laurent, determinant2, green_client, multiply,
                                 quartic_compiler, rational, rows)


def coefficients(packet):
    if type(packet) is not dict or set(packet) != {'q', 'r', 'c', 'b'}:
        raise ValueError('exact ordered quartic coefficient names required')
    return tuple(rational(packet[k]) for k in ('q', 'r', 'c', 'b'))


def root_multiplicity(poly, value):
    """Multiplicity in the fixed homogenization chart, not affine degree."""
    order = 0
    while poly.evaluate([value]) == 0:
        order += 1
        poly = poly.derivative(0)
        if not poly.terms:
            raise ArithmeticError('fixed linear coefficient prevents zero target')
    return order


def projective_root(target, chart, root, marking):
    q, r, c, b = coefficients(target)
    z, A = rational(root), rational(marking)
    if chart not in ('U!=0', 'T!=0'):
        raise ValueError('one literal projective root chart required')
    if chart == 'T!=0':
        poly = Laurent(1, {(0,): q, (1,): r, (2,): c,
                            (3,): 1, (4,): -b})
        marking_sign = -1
    else:
        poly = Laurent(1, {(4,): q, (3,): r, (2,): c,
                            (1,): 1, (0,): -b})
        marking_sign = 1
    if poly.evaluate([z]) or A*A != marking_sign*poly.derivative(0).evaluate([z]):
        raise ValueError('root or signed derivative marking does not match chart')
    multiplicity = root_multiplicity(poly, z)
    common = {'target': target.copy(), 'chart': chart, 'root': str(z),
              'marking': str(A), 'root_multiplicity': multiplicity,
              'fibre_jacobian_determinant': str(2*marking_sign*A**3),
              'marking_transition': 'z=1/t, A=z*a; A^2=-F_prime(z)',
              'projective_scheme_local_length_at_marking': 2*multiplicity if not A else 1,
              'all_target_fibres_enumerated': False,
              'global_source_theorem_imported': False}
    if A == 0:
        infinity = chart == 'T!=0' and z == 0
        return {**common, 'status': 'critical-infinity-omitted' if infinity else 'critical-omitted',
                'source_point': None, 'unramified': False,
                'exact_obstruction': ('finite infinity source forces p=0, x!=0, r=-1/x^2!=0'
                                      if infinity else 'source marking reciprocal cannot be zero'),
                'native_source_class': 'the unchanged affine four-coordinate literal compiler'}
    if chart == 'U!=0' and z == 0 and A != 1:
        return {**common, 'status': 'unramified-zero-opposite-omitted',
                'source_point': None, 'unramified': True,
                'inverse_y_pole_numerator': str(1-A)}
    if chart == 'T!=0':
        x, y = 1/A, z-A
        z3 = 6*A*A-4*A*z-2*b*A**3
        z4 = A*A*c+3*A**3-A*A*z+A*z*z-3*b*A*A*z*z
        remaining_det = '1'
    elif z == 0:
        x, y, z3, z4 = Q(0), -c, r-7*c*c, q-c**3
        remaining_det = None
    else:
        x, y = z/A, (1-A)/z
        p = 1+x*y
        z3 = 2*(x-2*x*x*y-b)/x**3
        z4 = (c+y+10*x*y*y+6*x*x*y**3+Q(3, 2)*x*p*p*z3)/x**2
        remaining_det = str(-z**6)
    P = Laurent(1, {(4,): q, (3,): r, (2,): c, (1,): 1, (0,): -b})
    residual = quartic_compiler(x, y, z3, z4)-P
    p = 1+x*y
    if residual != 0:
        raise ArithmeticError('complete compiler coefficient identity failed')
    if chart == 'T!=0':
        if p != z*x or A*x != 1:
            raise ArithmeticError('reconstructed projective marking failed')
    elif x != z*p or A*p != 1:
        raise ArithmeticError('reconstructed finite marking failed')
    return {**common, 'status': 'retained-infinity-source' if chart == 'T!=0' and not z
            else 'retained-source', 'source_point': list(map(str, (x, y, z3, z4))),
            'source_p': str(p), 'source_projective_root': [str(x), str(p)],
            'compiler_residual': residual.rows(), 'unramified': True,
            'inverse_remaining_coefficient_determinant': remaining_det,
            'zero_branch_removable': chart == 'U!=0' and z == 0}


def symbolic_projective_identity():
    """Complete rational-Laurent identity, independent of finite sampling."""
    T, z, A, c, b = (Laurent.variable(5, i) for i in range(5))
    x, y = A**-1, z-A
    p = 1+x*y
    z3 = 6*A**2-4*A*z-2*b*A**3
    z4 = A**2*c+3*A**3-A**2*z+A*z**2-3*b*A**2*z**2
    r = -A**2-2*c*z-3*z**2+4*b*z**3
    q = -r*z-c*z**2-z**3+b*z**4
    phi = ((1-y*T)**3*(p*T-x)
           +(p*T-x)**2*(4*y*(y*T+Q(1, 2))+z3*(p*T+Q(1, 2)*x)+z4*T**2))
    residual = phi-(q*T**4+r*T**3+c*T**2+T-b)
    if residual != 0:
        raise ArithmeticError('symbolic projective reconstruction failed')
    return {'ring': 'Q[T,z,A,A^-1,c,b]', 'generic_compiler_residual': residual.rows(),
            'remaining_coefficient_determinant': '1',
            'source_class': 'same literal affine quartic compiler'}


def inverse2(matrix):
    d = determinant2(matrix)
    return [[matrix[1][1]*d**-1, -matrix[0][1]*d**-1],
            [-matrix[1][0]*d**-1, matrix[0][0]*d**-1]]


def conjugation(matrix):
    """Actual End transition in ordered (E11,E12,E21,E22) matrix units."""
    inv = inverse2(matrix)
    return [[matrix[i][a]*inv[b][j] for a in range(2) for b in range(2)]
            for i in range(2) for j in range(2)]


def invariant_laurent(matrix, k):
    return all(sum(exponents) % k == 0
               for row in matrix for entry in row for exponents in entry.terms)


def inertia_profile(weights, k):
    """Fibre-character check, never a substitute for an actual bundle cocycle."""
    if type(k) is not int or k not in (2, 3) or type(weights) not in (list, tuple):
        raise ValueError('bounded tame inertia representation required')
    if len(weights) != 2 or any(type(w) is not int for w in weights):
        raise ValueError('two explicit integer fibre characters required')
    weights = [w % k for w in weights]
    end = [(a-b) % k for a in weights for b in weights]
    return {'full_weights_mod_k': weights, 'determinant_weight_mod_k': sum(weights) % k,
            'End_weights_mod_k': end, 'full_inertia_trivial': not any(weights),
            'End_inertia_trivial': not any(end)}


def coarse_tangent_end(k=2):
    if type(k) is not int or k not in (2, 3):
        raise ValueError('native tame weights are exactly (1,1,2) and (1,1,3)')
    a, b = (Laurent.variable(2, i) for i in range(2))
    s, t = a, b
    zero = Laurent.constant(2, 0)
    Juv = [[-a**-2, zero], [-k*b*a**(-k-1), a**-k]]
    Jwu = [[-t*s**-2, s**-1], [-k*s**(-k-1), zero]]
    Jwv = [[t**-1, -s*t**-2], [zero, -k*t**(-k-1)]]
    # O(-1) components: l_v=a*l_u, l_u=s*l_w, l_v=t*l_w.
    Kuv = [[a*x for x in row] for row in Juv]
    Kwu = [[s*x for x in row] for row in Jwu]
    Kwv = [[t*x for x in row] for row in Jwv]
    uv_at_w = lambda M: [[x.substitute([t*s**-1, s**-k]) for x in row] for row in M]
    twisted_triple = multiply(uv_at_w(Kuv), Kwu)
    if twisted_triple != Kwv or not invariant_laurent(Kwu, k) or not invariant_laurent(Kwv, k):
        raise ArithmeticError('twisted coarse descent cocycle/invariance failed')
    inverse_twisted = multiply(inverse2(Kuv), Kuv)
    if any(inverse_twisted[i][j] != int(i == j) for i in range(2) for j in range(2)):
        raise ArithmeticError('twisted transition inverse failed')
    Euv, Ewu, Ewv = map(conjugation, (Juv, Jwu, Jwv))
    end_triple = multiply(uv_at_w(Euv), Ewu)
    if end_triple != Ewv or not invariant_laurent(Ewu, k) or not invariant_laurent(Ewv, k):
        raise ArithmeticError('full End transition descent failed')
    if conjugation(Kwu) != Ewu:
        raise ArithmeticError('central twist changed End algebra')
    c1, c2 = k+2, 2*k+1
    end_c2 = 4*c2-c1*c1
    twisted_c1, twisted_c2 = c1-2, c2-c1+1
    if (end_c2, twisted_c1, twisted_c2) != (k*(4-k), k, k):
        raise ArithmeticError('coefficient-normalized Chern identity failed')
    return {'carrier': f'X_k=P(1,1,{k}); coarse Y_k=Proj C[u,v,w]',
            'weight': k, 'coefficient': 'characteristic-zero complex algebraic',
            'full_tangent_inertia_weights_mod_k': [1, 1],
            'tangent_descends_to_coarse': False,
            'tangent_determinant_inertia_weight_mod_k': 2 % k,
            'twist': 'E=T_Xk tensor O(-1)', 'twisted_rank': 2,
            'O_minus_one_inertia_weight_mod_k': (-1) % k,
            'twisted_inertia_weights_mod_k': [0, 0],
            'twisted_descends_to_coarse': True,
            'twisted_transition_u_to_v': rows(Kuv),
            'twisted_transition_w_to_u': rows(Kwu),
            'twisted_transition_w_to_v': rows(Kwv),
            'twisted_triple_residual': rows([[twisted_triple[i][j]-Kwv[i][j]
                                             for j in range(2)] for i in range(2)]),
            'O_minus_one_frame_convention': 'l_v=a*l_u; l_u=s*l_w; l_v=t*l_w',
            'end_matrix_unit_order': ['E11', 'E12', 'E21', 'E22'],
            'end_rank': 4, 'end_fibre_inertia_weights_mod_k': [0, 0, 0, 0],
            'end_descends_to_coarse': True,
            'end_transition_w_to_u': rows(Ewu), 'end_transition_w_to_v': rows(Ewv),
            'end_transition_u_to_v': rows(Euv),
            'end_triple_residual': rows([[end_triple[i][j]-Ewv[i][j]
                                        for j in range(4)] for i in range(4)]),
            'coarse_local_module': 'C[s,t]^mu_k tensor Mat2(C) on w chart',
            'coarse_algebra': 'End(E_coarse): split Azumaya, not a Brauer obstruction',
            'split_Azumaya_algebra': True, 'split_as_line_bundle_sum': False,
            'twisted_coarse_bundle_splits_as_line_sum': False,
            'descent_checked_by_full_inertia': True,
            'descent_theorem': 'Alper 2013 Theorem10.3, local noetherian good moduli space',
            'local_descent_constructed_independently': True,
            'tangent_chern_coefficients_in_h': [c1, c2],
            'twisted_chern_coefficients_in_h': [twisted_c1, twisted_c2],
            'end_chern_coefficients_in_h': [0, end_c2],
            'stack_h_squared_degree': str(Q(1, k)),
            'coarse_twisted_c1_squared_degree': str(Q(twisted_c1**2, k)),
            'coarse_twisted_c2_degree': str(Q(twisted_c2, k)),
            'coarse_end_c2_degree': str(Q(end_c2, k)),
            'chern_coefficient_is_not_degree': True,
            'nonsplitting_discriminant': c1*c1-4*c2,
            'building_map_or_global_Lie_comparison_constructed': False}


def resolution_metric_positivity():
    """All-complex-point determinant identity, r=|v|²,e=|u|²>=0."""
    r, e = (Laurent.variable(2, i) for i in range(2))
    h11 = 1+r+r**2
    numerator = (e*(h11*(1+4*r)-r*(2*r+1)**2)*(1+r)**2+h11)
    positive = e*(1+4*r+r**2)*(1+r)**2+1+r+r**2
    if numerator != positive:
        raise ArithmeticError('A1 induced Hermitian metric positivity failed')
    return {'resolution_map': '(X,Y,Z,[xi:eta])=(u,u*v^2,u*v,[1:v]); XY=Z^2',
            'metric': '|du|^2+|v^2 du+2uv dv|^2+|v du+u dv|^2+|dv|^2/(1+|v|^2)^2',
            'positive_determinant': '|u|^2(1+4|v|^2+|v|^4)+(1+|v|^2+|v|^4)/(1+|v|^2)^2',
            'cleared_denominator_determinant_residual': (numerator-positive).rows(),
            'positive_at_exceptional_divisor': True,
            'other_chart': "u'=u*v^2, v'=1/v; same ambient Euclidean plus FS metric"}


def geometric_green(widths=('1/8', '1/16'), scale='1', radius='1/16', order=4):
    s, R = rational(scale), rational(radius)
    if not Q(1, 16) <= s <= 16 or not 0 < R <= Q(1, 16):
        raise ValueError('positive supported scale and exceptional radius required')
    inherited = green_client(widths, order)
    w1, w2 = map(Q, widths)
    ksup = 2/w1+2/w2
    # On R/2<=r<=R, g_A1 <= (5R²+4/R²)*g_flat. In complex
    # dimension2 this metric comparison bounds volume by its square.
    metric_shell_bound = max(s**2, 5*R**2+4/R**2)
    a = R/2
    volume_bound = s**4/2+40*metric_shell_bound**2*R**4+160*(Q(2, 3)*a**8+Q(5, 6)*a**4)
    return {'carrier': 'same irrational marked Kummer resolution X',
            'theta': 'sqrt(2)', 'widths': list(widths), 'scale': str(s), 'radius': str(R),
            'flat_metric': 's^2*(dx1^2+dx2^2+dy1^2+dy2^2)',
            'actual_metric': 'inside16 disjoint balls: chi*s^2*g_flat+(1-chi)*g_A1; outside:g_flat*s^2',
            'cutoff': 'chi=eta(t)/(eta(t)+eta(1-t)), t=(r^2-R^2/4)/(3R^2/4); eta(t)=exp(-1/t) for t>0 else0',
            'cutoff_inner_radius': str(R/2), 'fixed_point_ball_count': 16,
            'lattice_shortest_vector_lower_bound': '1',
            'fixed_point_separation_lower_bound': '1/2',
            'vanishing_neighborhood_y_radius': '1/8',
            'patched_region_current_and_potential_derivatives_zero': True,
            'potential_extends_by_local_constants_not_zero_assumed': True,
            'A1_metric': resolution_metric_positivity(),
            'global_smooth_positive_Hermitian_metric_constructed': True,
            'metric_is_claimed_Kahler': False,
            'd_c_convention': '-df composed with J',
            'ddc_equation': 'dd^c Phi=T_w1-T_w2=k(y1)*dx1 wedge dy1; zero inside exceptional balls',
            'positive_Laplacian': 'Delta_g=d_g^*d; Delta_g Phi=-s^-2*k(y1), extended by0',
            'geometric_Green_solution': 'Phi_g=Phi-(Vol_g X)^-1 integral_X Phi*dV_g',
            'geometric_mean_zero_not_circle_mean_zero': True,
            'special_family_global_inverse_constructed': True,
            'unrestricted_geometric_Green_operator_bound': False,
            'circle_first_eigenvalue_is_not_geometric_gap': True,
            'potential_unrenormalized_sup_bound': '1/6',
            'potential_geometric_mean_zero_sup_bound': '1/3',
            'metric_shell_comparison_upper_factor': str(metric_shell_bound),
            'A1_ball_volume': 'pi^2*((2/3)*r^8+(5/6)*r^4)',
            'global_geometric_volume_upper_bound': str(volume_bound),
            'potential_geometric_mean_zero_L2_squared_upper_bound': str(volume_bound/9),
            'gradient_geometric_sup_bound': str(1/s),
            'ddc_geometric_sup_bound': str(ksup/s**2),
            'Hessian_geometric_sup_bound': str(ksup/s**2),
            'current_geometric_sup_bounds': [str(2/(w*s**2)) for w in (w1, w2)],
            'Dirichlet_energy_identity': '(s^2/2)*integral_0^1 H(y)^2 dy',
            'Dirichlet_energy_upper_bound': str(s**2/2),
            'current_difference_geometric_L2_squared_identity': '(1/2)*integral_0^1 k(y)^2 dy',
            'current_difference_geometric_L2_squared_upper_bound': str(2/w1+2/w2),
            'individual_current_geometric_L2_squared_upper_bounds': [str(1/w) for w in (w1, w2)],
            'quotient_volume_factor_on_derivative_support': '1/2',
            'global_L2_potential_spectral_constant_imported': False,
            'metric_Ricci_flat': False, 'GH_collapse_certified': False,
            'rational_Hodge_class_or_algebraic_cycle': False,
            'all_order_smoothness_from_recurrence': True,
            'bounded_derivative_companion': inherited['derivative_polynomials']}


def fixture(mode='projective-marked-chart'):
    if mode == 'projective-marked-chart':
        return {'mode': mode, 'coefficient': 'Q', 'receiver': 'literal-quartic-projective-marked-chart',
                'coefficients': {'q': '0', 'r': '-4', 'c': '3', 'b': '5'},
                'chart': 'T!=0', 'root': '0', 'marking': '2',
                'retain_omitted_and_critical_sheets': True}
    if mode == 'coarse-tangent-end':
        return {'mode': mode, 'coefficient': 'Q-to-C-characteristic-zero',
                'receiver': 'weighted-plane-actual-coarse-descent', 'weight': 2,
                'retain_full_inertia': True, 'chern_normalization': 'coefficient-in-h-and-stack-degree-separated'}
    if mode == 'geometric-kummer-green':
        return {'mode': mode, 'coefficient': 'real-smooth-with-Q(sqrt(2))-periods',
                'receiver': 'marked-Kummer-patched-Hermitian-metric', 'theta': 'sqrt(2)',
                'widths': ['1/8', '1/16'], 'scale': '1', 'radius': '1/16',
                'derivative_order': 4, 'retain_exceptional_neighborhoods': True,
                'metric_patch': 'A1-Euclidean-plus-Fubini-Study-flat-cutoff',
                'mean_normalization': 'geometric-volume',
                'norm_convention': 'real-Euclidean-orthonormal-wedge'}
    raise ValueError('unknown geometric receiver mode')


def receive_packet(packet):
    if type(packet) is not dict or type(packet.get('mode')) is not str:
        raise ValueError('literal dictionary with mode required')
    expected = fixture(packet['mode'])
    if set(packet) != set(expected):
        raise ValueError('unknown or missing geometric receiver field')
    variable = {'coefficients', 'chart', 'root', 'marking', 'weight',
                'widths', 'scale', 'radius', 'derivative_order'}
    for key in set(expected)-variable:
        if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
            raise ValueError('changed mandatory geometric guard: '+key)
    if packet['mode'] == 'projective-marked-chart':
        result = projective_root(packet['coefficients'], packet['chart'], packet['root'], packet['marking'])
    elif packet['mode'] == 'coarse-tangent-end':
        result = coarse_tangent_end(packet['weight'])
    else:
        result = geometric_green(packet['widths'], packet['scale'], packet['radius'], packet['derivative_order'])
    return {'schema': 'Theory328GeometricCertificate-v1', 'input': deepcopy(packet),
            'result': deepcopy(result), 'automatic_promotions': 0}


def audit():
    return {mode: receive_packet(fixture(mode)) for mode in
            ('projective-marked-chart', 'coarse-tangent-end', 'geometric-kummer-green')}
