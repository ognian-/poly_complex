"""An actual patch-supported scalar Green range on the marked Kummer metric.

Exact finite companions of the written support/Poincare/divergence argument.
The emitted forcing is manufactured as Delta_g psi; this is not a solver for
arbitrary input forcing or an unrestricted global spectral-gap certificate.
"""
from copy import deepcopy
from fractions import Fraction as Q

from theory327_geometric import Laurent, multiply, rows


def rational(value):
    if type(value) is not str or len(value) > 80:
        raise ValueError('canonical bounded rational string required')
    try:
        out = Q(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError('invalid rational string') from None
    if str(out) != value or max(abs(out.numerator).bit_length(),
                                out.denominator.bit_length()) > 128:
        raise ValueError('canonical rational with at most128 bits required')
    return out


def local_metric(point):
    """Real matrix, density and density-times-inverse in (x,y,p,q).

    u=x+iy, v=p+iq; the Hermitian coefficient of du*dbar(v) is
    bar(u)*v*(1+2|v|^2). All returned entries are exact rationals.
    """
    if type(point) not in (list, tuple) or len(point) != 4:
        raise ValueError('four marked real coordinates required')
    x, y, p, q = map(rational, point)
    e, r = x*x+y*y, p*p+q*q
    A = 1+r+r*r
    d = e*(1+4*r)+1/(1+r)**2
    c = (x*p+y*q)*(1+2*r)
    t = (x*q-y*p)*(1+2*r)
    D = e*(1+4*r+r*r)+A/(1+r)**2
    G = [[A, 0, c, t], [0, A, -t, c],
         [c, -t, d, 0], [t, c, 0, d]]
    W = [[d, 0, -c, -t], [0, d, t, -c],
         [-c, t, A, 0], [-t, -c, 0, A]]
    if multiply(G, W) != [[D*int(i == j) for j in range(4)] for i in range(4)]:
        raise ArithmeticError('actual real metric inverse identity failed')
    return {'G': G, 'W': W, 'D': D, 'e': e, 'r': r,
            'coordinates': [x, y, p, q]}


def symbolic_operator_certificate():
    """Polynomial identities after clearing only the positive denominator.

    W=D G^-1. Its column divergence is identically zero on the A1 metric;
    this cancellation is checked here, not assumed for the glued metric.
    """
    x, y, p, q = (Laurent.variable(4, i) for i in range(4))
    zero = Laurent.constant(4, 0)
    e, r = x*x+y*y, p*p+q*q
    L, A = 1+r, 1+r+r*r
    d = e*(1+4*r)*L**2+1
    c = (x*p+y*q)*(1+2*r)*L**2
    t = (x*q-y*p)*(1+2*r)*L**2
    a = A*L**2
    Dt = e*(1+4*r+r*r)*L**2+A
    Gt = [[a, zero, c, t], [zero, a, -t, c],
          [c, -t, d, zero], [t, c, zero, d]]
    Wt = [[d, zero, -c, -t], [zero, d, t, -c],
          [-c, t, a, zero], [-t, -c, zero, a]]
    product = multiply(Gt, Wt)
    residual = [[product[i][j]-Dt*L**2*int(i == j)
                 for j in range(4)] for i in range(4)]
    divergence = [sum((L*Wt[i][j].derivative(i)-2*Wt[i][j]*L.derivative(i)
                       for i in range(4)), zero) for j in range(4)]
    if any(entry != 0 for row in residual for entry in row) or any(v != 0 for v in divergence):
        raise ArithmeticError('native A1 divergence/cofactor identity failed')
    return {'polynomial_ring': 'Q[x,y,p,q]',
            'positive_cleared_denominator': '(1+p^2+q^2)^3',
            'metric_cofactor_residual': rows(residual),
            'column_divergence_residual': [v.rows() for v in divergence],
            'operator': '-D^-1 sum_ij W_ij partial_i partial_j',
            'global_operator_without_local_cancellation':
                '-(sqrt(det G))^-1 partial_i(sqrt(det G)*G^ij*partial_j)',
            'local_cancellation_not_asserted_for_global_cutoff_shell': True}


def supported_green(radius='1/16', scale='1', amplitude='1', patch_id=0,
                    probe_point=('0', '0', '0', '0')):
    R, s, coefficient = map(rational, (radius, scale, amplitude))
    if not 0 < R <= Q(1, 16) or not Q(1, 16) <= s <= 16:
        raise ValueError('supported positive radius and scale required')
    if abs(coefficient) > 16:
        raise ValueError('bounded emitted amplitude required')
    if type(patch_id) is not int or not 0 <= patch_id < 16:
        raise ValueError('one of16 marked exceptional patches required')
    native = local_metric(probe_point)
    a = R**4/128
    if native['e'] > a/8 or native['r'] > Q(1, 8):
        raise ValueError('exact finite probe must lie in both cutoff plateaus')
    # psi=coefficient*|v|^2 on this plateau, so Hess(pp)=Hess(qq)=2c.
    H = [[Q(0) for _ in range(4)] for _ in range(4)]
    H[2][2] = H[3][3] = 2*coefficient
    forcing = -sum(native['W'][i][j]*H[i][j] for i in range(4)
                   for j in range(4))/native['D']
    h11 = 1+native['r']+native['r']**2
    if forcing != -4*coefficient*h11/native['D']:
        raise ArithmeticError('native plateau Laplacian contraction failed')
    M, Dmax = 4+5*a, 1+6*a
    poincare_squared = 16*a*M*Dmax
    return {
        'carrier': 'same irrational marked Kummer resolution X',
        'patch_id': patch_id, 'chart': '(X,Y,Z,[xi:eta])=(u,u*v^2,u*v,[1:v])',
        'radius': str(R), 'scale': str(s), 'amplitude': str(coefficient),
        'support_u_squared_radius': str(a/2), 'support_v_squared_radius': '1/2',
        'range_container_u_squared_radius': str(a), 'range_container_v_squared_radius': '1',
        'support_rho_fourth_upper_bound': str(4*a),
        'inner_patch_rho_fourth_bound': str((R/2)**4),
        'support_is_strictly_inside_actual_A1_region': True,
        'cutoff': 'b(t)=eta(1-t)/(eta(1-t)+eta(t-1/4)); eta(t)=exp(-1/t) for t>0 else0',
        'potential': 'psi=amplitude*|v|^2*b(2*|u|^2/a)*b(2*|v|^2), zero extended',
        'forcing': 'f=Delta_g psi with actual A1 divergence; zero outside support',
        'forcing_origin_per_unit_amplitude': '-4',
        'forcing_exceptional_v_one_quarter_per_unit_amplitude': '-289/64',
        'nonconstant_patch_forcing': coefficient != 0,
        'forcing_not_old_zero_patch_torus_family': True,
        'manufactured_forcing_certificate': True,
        'general_forcing_inversion_claimed': False,
        'supported_range': 'Delta_g(C_c^infinity(Omega)), Omega={|u|^2<a, |v|^2<1}',
        'executable_family': 'one canonical bump potential times rational amplitude',
        'Green_solution': 'psi-(Vol_g X)^-1 integral_X psi*dV_g',
        'mean_numerator': 'amplitude*pi^2*integral_e=0^a integral_r=0^1 r*b(2*e/a)*b(2*r)*D(e,r) dr de',
        'mean_denominator': 'actual volume of the inherited globally patched metric g(s,R)',
        'mean_is_geometric_not_circle_Haar': True,
        'mean_computation': 'specified exact positive integrals, not an entered mean or numerical quadrature theorem',
        'domain': 'smooth global functions; Green output in H^2(X,g) intersect L2_0(X,dV_g)',
        'positive_Laplacian': 'd_g^*d',
        'formal_adjoint': 'd_g^* alpha=-(sqrt(det G))^-1 partial_i(sqrt(det G)*G^ij*alpha_j)',
        'forcing_geometric_integral': '0 by global divergence/integration by parts',
        'energy_identity': 'integral_X |d psi|_g^2 dV_g=integral_X psi*f dV_g=integral_X Green(f)*f dV_g',
        'geometric_Green_uniqueness': 'difference has zero Dirichlet energy, hence constant; geometric mean fixes it',
        'local_density_lower_bound': '1/4',
        'local_density_upper_bound': str(Dmax),
        'local_metric_eigenvalue_upper_bound': str(M),
        'support_poincare_squared_constant': str(poincare_squared),
        'supported_inverse_L2_norm_upper_bound': str(poincare_squared),
        'supported_inverse_gradient_norm_squared_upper_factor': str(poincare_squared),
        'potential_mean_zero_sup_upper_bound': str(abs(coefficient)),
        'potential_mean_zero_L2_squared_upper_bound': str(10*a*Dmax*coefficient**2),
        'Poincare_scope': 'compactly supported potentials, not all global mean-zero functions',
        'global_spectral_gap_lower_bound_claimed': False,
        'unrestricted_geometric_Green_operator_bound': False,
        'Ricci_flat_or_Kahler_global_claimed': False,
        'local_A1_metric_is_induced_Kahler': True,
        'no_artificial_boundary_at_exceptional_curve': True,
        'hostile_supported_mean_zero_forcing_not_in_supported_range':
            'h=x*b(2*e/a)*b(2*r): integral h=0, but integral h*x>0 while Delta_g x=0 locally',
        'local_operator_certificate': symbolic_operator_certificate(),
        'probe': {'point': list(probe_point), 'density': str(native['D']),
                  'G': [[str(v) for v in row] for row in native['G']],
                  'density_times_inverse': [[str(v) for v in row] for row in native['W']],
                  'potential_Hessian': [[str(v) for v in row] for row in H],
                  'native_forcing': str(forcing)},
        'automatic_promotions': 0}


def fixture(mode='patch-supported-green'):
    if mode != 'patch-supported-green':
        raise ValueError('only the named patch-supported range is executable')
    return {'mode': mode, 'coefficient': 'real-smooth-with-exact-rational-parameters',
            'receiver': 'marked-Kummer-patched-Hermitian-metric', 'theta': 'sqrt(2)',
            'metric_patch': 'A1-Euclidean-plus-Fubini-Study-flat-cutoff',
            'radius': '1/16', 'scale': '1', 'amplitude': '1', 'patch_id': 0,
            'probe_point': ['0', '0', '0', '0'],
            'forcing_family': 'actual-A1-Delta-of-canonical-supported-bump',
            'inverse_scope': 'emitted-supported-range-only',
            'mean_normalization': 'geometric-volume',
            'Laplacian_convention': 'd_g^*d-nonnegative',
            'global_metric_authority': 'smooth-positive-Hermitian-only'}


def receive_packet(packet):
    if type(packet) is not dict or type(packet.get('mode')) is not str:
        raise ValueError('literal dictionary with named mode required')
    expected = fixture(packet['mode'])
    if set(packet) != set(expected):
        raise ValueError('unknown or missing native metric field')
    variable = {'radius', 'scale', 'amplitude', 'patch_id', 'probe_point'}
    for key in set(expected)-variable:
        if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
            raise ValueError('changed native metric/forcing guard: '+key)
    if type(packet['probe_point']) is not list:
        raise ValueError('marked probe coordinates must be a literal list')
    result = supported_green(packet['radius'], packet['scale'], packet['amplitude'],
                             packet['patch_id'], packet['probe_point'])
    return {'schema': 'Theory329PatchSupportedGreenCertificate-v1',
            'input': deepcopy(packet), 'result': deepcopy(result),
            'authority': 'exact algebraic companion plus referenced written support/analytic argument',
            'automatic_promotions': 0}


def certificate():
    return receive_packet(fixture())
