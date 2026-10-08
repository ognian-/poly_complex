"""Exact local quartic certificates for the actual Theory306 ruler energy.

The mathematical receiver is fixed. Approximate Gram data are proposals;
exact coefficient repair and rational positivity checks decide acceptance.
"""
from copy import deepcopy
from fractions import Fraction as Q
import re


PARAMETERS = {'R': '1/2', 'rho': '1', 'a': '1/2', 'b': '-3/2'}
TARGET_GRAM = ((Q(3), Q(1)), (Q(1), Q(5)))


def rational(x):
    if type(x) is int:
        value = Q(x)
    elif type(x) is str and len(x) <= 320 and re.fullmatch(r'[+-]?\d+(?:/[1-9]\d*)?', x):
        value = Q(x)
    else:
        raise ValueError('literal integer or rational string required')
    if max(abs(value.numerator).bit_length(), value.denominator.bit_length()) > 512:
        raise ValueError('512-bit rational cap')
    return value


def serial(x):
    if isinstance(x, Q):
        return str(x)
    if isinstance(x, dict):
        return {k: serial(v) for k, v in x.items()}
    if isinstance(x, (tuple, list)):
        return [serial(v) for v in x]
    return x


def constraints(point):
    X, Y, s = point
    return ((s-Q(1, 2))**2+Q(3, 4)-(2*s-1)*X+Y,
            (s+Q(1, 2))**2-Q(5, 4)-X-(2*s+1)*Y,
            X*X+Y*Y-1)


def energy(point):
    return sum(f*f for f in constraints(point))/2


def coefficient_repair(gram, floor):
    """Repair the binary quadratic coefficients and prove a retained margin."""
    if (type(gram) is not list or len(gram) != 2
            or any(type(row) is not list or len(row) != 2 for row in gram)):
        raise ValueError('literal two by two approximate Gram required')
    G = tuple(tuple(rational(v) for v in row) for row in gram)
    floor = rational(floor)
    if G[0][1] != G[1][0] or floor <= 0:
        raise ValueError('symmetric proposal and positive claimed floor required')
    a, b, c = G[0][0]-floor, G[0][1], G[1][1]-floor
    if a <= 0 or a*c-b*b <= 0:
        raise ValueError('claimed strict Gram floor fails exact Sylvester check')
    coefficient_error = (3-G[0][0], 2-2*G[0][1], 5-G[1][1])
    correction = ((coefficient_error[0], coefficient_error[1]/2),
                  (coefficient_error[1]/2, coefficient_error[2]))
    size = max(sum(abs(x) for x in row) for row in correction)
    if size >= floor:
        raise ValueError('coefficient repair consumes the certified positivity margin')
    repaired = tuple(tuple(G[i][j]+correction[i][j] for j in range(2)) for i in range(2))
    assert repaired == TARGET_GRAM
    return {'proposed_Gram': G, 'coefficient_map': [G[0][0], 2*G[0][1], G[1][1]],
            'target_coefficients': [3, 2, 5], 'coefficient_error': coefficient_error,
            'right_inverse_correction': correction, 'correction_row_norm': size,
            'claimed_floor': floor, 'floor_Sylvester_minors': [a, a*c-b*b],
            'retained_floor': floor-size, 'repaired_Gram': repaired,
            'repaired_Gram_leading_minors': [Q(3), Q(14)],
            'exact_coefficient_match': True}


def local_modulus(radius):
    """Written all-points box theorem; every returned constant is rational."""
    d = radius
    low, high = 1-d, 1+d
    x0_bound = (high+1/low)/2
    y0_bound = d*(2+d)/(2*low)
    xsum, ysum = high+x0_bound, d+y0_bound
    c1 = ((2*high+1)*xsum+ysum)/(4*low*low)
    c2 = (xsum+(2*high-1)*ysum)/(4*low*low)
    norm_square = 1+c1*c1+c2*c2
    scalar_lower = (2+d)**2/(2*high*high)
    constant = scalar_lower**2/(2*norm_square)
    return {'box_radius': d, 's_interval': [low, high],
            'eliminated_coordinate_bounds': [x0_bound, y0_bound],
            'identity_coefficient_absolute_bounds': [c1, c2, Q(1)],
            'identity_coefficient_norm_square_bound': norm_square,
            'scalar_residual_over_t_square_lower_bound': scalar_lower,
            'quartic_lower_bound_constant': constant,
            'sharp_small_box_limit': Q(4, 7),
            'domain': 'all real X,Y,s with abs(X-1),abs(Y),abs(s-1) <= radius'}


def elimination_identity(point):
    X, Y, s = point
    x0, y0 = (s*s+1)/(2*s), (s*s-1)/(2*s)
    c1 = (-(2*s+1)*(X+x0)+(Y+y0))/(4*s*s)
    c2 = (-(X+x0)-(2*s-1)*(Y+y0))/(4*s*s)
    F = constraints(point)
    g = (s*s-1)**2/(2*s*s)
    assert F[2]-c1*F[0]-c2*F[1] == g
    return {'coefficients': [-c1, -c2, Q(1)], 'scalar_residual': g,
            'eliminated_coordinates': [x0, y0], 'identity_exact': True}


def example_packet():
    return {'schema': 'Theory318RulerInput-v1', 'coefficient': 'Q',
            'receiver': 'native-singular-ruler-quartic', 'radius': '1/4',
            'point': ['1397/1400', '27/280', '11/10'],
            'approximate_Gram': [['3001/1000', '999/1000'], ['999/1000', '5001/1000']],
            'certified_floor': '2'}


def receive_packet(packet):
    fields = {'schema', 'coefficient', 'receiver', 'radius', 'point',
              'approximate_Gram', 'certified_floor'}
    if type(packet) is not dict or set(packet) != fields:
        raise ValueError('exact literal native ruler fields required')
    if (packet['schema'] != 'Theory318RulerInput-v1' or packet['coefficient'] != 'Q'
            or packet['receiver'] != 'native-singular-ruler-quartic'):
        raise ValueError('fixed rational native singular ruler receiver required')
    d = rational(packet['radius'])
    if not 0 < d <= Q(1, 4):
        raise ValueError('local radius must lie in (0,1/4]')
    if type(packet['point']) is not list or len(packet['point']) != 3:
        raise ValueError('three literal point coordinates required')
    point = tuple(rational(x) for x in packet['point'])
    if any(abs(x-c) > d for x, c in zip(point, (1, 0, 1))):
        raise ValueError('point outside the certified local box')
    repair = coefficient_repair(packet['approximate_Gram'], packet['certified_floor'])
    modulus = local_modulus(d)
    identity = elimination_identity(point)
    E = energy(point)
    slack = E-modulus['quartic_lower_bound_constant']*(point[2]-1)**4
    assert slack >= 0
    exact_stop = point == (1, 0, 1)
    assert (E == 0) == exact_stop
    return serial({'schema': 'NativeRulerQuarticCertificate-v1', 'input': deepcopy(packet),
                   'fixed_native_parameters': PARAMETERS, 'energy_convention': 'F transpose F / 2',
                   'constraints': constraints(point), 'exact_energy': E,
                   'coefficient_repair': repair, 'universal_local_modulus': modulus,
                   'elimination_identity': identity, 'pointwise_bound_slack': slack,
                   'jet': {'Jacobian': [[-1, 1, -1], [-1, -3, 3], [2, 0, 0]],
                           'tangent': [0, 1, 1], 'quadratic_residual': [1, -1, 1],
                           'cokernel_covector': [3, 1, 2],
                           'orthogonal_obstruction': [Q(6, 7), Q(2, 7), Q(4, 7)],
                           'sharp_quartic_coefficient': Q(4, 7),
                           'fixed_s_equality_correction': [Q(-3, 14), Q(-5, 14), Q(0)],
                           'constraint_elimination_quartic_coefficient': Q(2)},
                   'zero_energy_equality': {'holds_at_input': exact_stop,
                                            'unique_point_in_box': [1, 0, 1],
                                            'reconstructed_marks': [[Q(1, 2), Q(1, 2)],
                                                                    [Q(3, 2), Q(1, 2)]],
                                            'circle_squared_radii': [Q(1, 2), Q(5, 2)]},
                   'scope': 'universal local box bound and sharp asymptotic quartic jet',
                   'global_positive_quartic_bound_claimed': False,
                   'actual_nonconstant_zero_energy_motion_claimed': False,
                   'sphere_three_point_kernel_transferred': False,
                   'automatic_promotions': 0})


def certificate():
    p = example_packet()
    cases = [receive_packet(p)]
    for d in ('1/8', '1/16'):
        cases.append(receive_packet({**p, 'radius': d, 'point': [1, 0, 1]}))
    return {'schema': 'Theory318RulerChecks-v1', 'examples': cases,
            'authority': 'receiver-local written proof plus exact rational companions',
            'automatic_promotions': 0}
