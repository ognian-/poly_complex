"""The actual marked cap map lifted before Fitting orders are taken.

Exact Laurent companions of the integral cover/Koszul argument in
theory330-work2.md.  No generic cap naturality, knot formula, or trace
triangulation is inferred from this finite coefficient construction.
"""
from copy import deepcopy

from theory327_geometric import Laurent, multiply, rows
from theory327_spectral import determinant
from theory329_work2 import TROPICAL


def _variables(n):
    return [Laurent.variable(n, i) for i in range(n)]


def _monomial(variables, exponents):
    out = Laurent.constant(len(variables), 1)
    for variable, exponent in zip(variables, exponents):
        out *= variable ** exponent
    return out


def cover_support():
    """The Laurent cellular complex of the pullback universal cover."""
    matrix = deepcopy(TROPICAL)
    expected = [[1, 0], [0, 1], [1, 2], [2, 1]]
    if matrix != expected:
        raise ValueError('inherited actual cap map changed; review required')
    basis = [matrix[i] + [int(i == 2), int(i == 3)] for i in range(4)]
    if determinant(basis) != 1:
        raise ArithmeticError('actual deck image is not the certified primitive summand')
    t = _variables(4)
    u = [_monomial(t, [row[j] for row in matrix]) for j in range(2)]
    new_coordinates = u + t[2:]
    z = _variables(4)
    inverse_coordinates = [z[0]*z[2]**-1*z[3]**-2,
                           z[1]*z[2]**-2*z[3]**-1, z[2], z[3]]
    forward_residual = [value.substitute(inverse_coordinates)-z[i]
                        for i, value in enumerate(new_coordinates)]
    inverse_residual = [value.substitute(new_coordinates)-t[i]
                        for i, value in enumerate(inverse_coordinates)]
    if any(value != 0 for value in forward_residual + inverse_residual):
        raise ArithmeticError('integral monomial coordinate change is not inverse')
    f, g = u[0]-1, u[1]-1
    d1, d2 = [[f, g]], [[-g], [f]]
    dd = multiply(d1, d2)
    if dd[0][0] != 0:
        raise ArithmeticError('lifted cellular boundary does not square to zero')
    # Augmentation is an exact witness that the Fitting ideal is proper.
    if f.evaluate([1]*4) or g.evaluate([1]*4):
        raise ArithmeticError('support augmentation does not annihilate the relations')
    return {
        'schema': 'Theory330MarkedCoverSupport-v1',
        'actual_cap_map': matrix, 'cap_chain_degree': 2,
        'coefficient_ring': 'Z[t1^+-1,t2^+-1,t3^+-1,t4^+-1]',
        'cover': 'pullback of the actual target four-torus universal cover',
        'cover_need_not_be_connected': True,
        'deck_image_basis_extension': basis, 'basis_extension_determinant': 1,
        'deck_monomials': [value.rows() for value in u],
        'coordinate_inverse': [value.rows() for value in inverse_coordinates],
        'coordinate_inverse_residual': [value.rows() for value in inverse_residual],
        'coordinate_forward_residual': [value.rows() for value in forward_residual],
        'cellular_complex': {'ranks_by_degree': [1, 2, 1],
                             'd1': rows(d1), 'd2': rows(d2), 'd1_d2': rows(dd)},
        'regular_sequence': '(u1-1,u2-1) in the integral Laurent coordinates (u1,u2,t3,t4)',
        'full_syzygy_argument': 'coprimality forces every (a,b) with a*f+b*g=0 to equal c*(-g,f)',
        'homology': {'H0': 'R/(t1*t3*t4^2-1,t2*t3^2*t4-1)',
                     'H0_coordinate_ring': 'Z[t3^+-1,t4^+-1]', 'H1': '0', 'H2': '0'},
        'H0_module_nonzero': True, 'H0_rank_over_R': 0,
        'H0_nonzero_witness': 'augmentation kills both relations but sends 1 to 1 in Z',
        'zeroth_Fitting_ideal_generators': [f.rows(), g.rows()],
        'zeroth_Fitting_ideal_is_proper': True,
        'higher_Fitting_ideals': 'E_k=R for every k>=1',
        'all_Fitting_gcd_orders': '1',
        'order_one_does_not_mean_module_zero': True,
        'integer_coefficients_retained': True,
        'generic_AW_cap_or_transverse_cap_naturality_claimed': False,
        'new_five_chain_or_enumerated_trace_triangulation': False,
        'authority': 'exact Laurent identities plus written full regular-sequence/cover proof',
        'automatic_promotions': 0}


def specialization_hostile():
    """Full ideals base-change; gcd orders and chain homology do not commute."""
    t = _variables(4)
    z = Laurent.variable(1, 0)
    one = Laurent.constant(1, 1)
    values = [z, z, one, one]
    f = (t[0]*t[2]*t[3]**2-1).substitute(values)
    g = (t[1]*t[2]**2*t[3]-1).substitute(values)
    if f != z-1 or g != z-1:
        raise ArithmeticError('specialized actual deck relations did not collapse')
    d1, d2 = [[f, g]], [[-g], [f]]
    cycle = [[one], [-one]]
    residual = multiply(d1, cycle)
    if residual[0][0] != 0 or multiply(d1, d2)[0][0] != 0:
        raise ArithmeticError('specialized cellular identities failed')
    return {'schema': 'Theory330FittingSpecializationHostile-v1',
            'source_ring': 'R=Z[t1^+-1,t2^+-1,t3^+-1,t4^+-1]',
            'target_ring': 'S=Z[z^+-1]',
            'coefficient_map': ['t1->z', 't2->z', 't3->1', 't4->1'],
            'specialized_ideal_generators': [f.rows(), g.rows()],
            'full_ideal_base_change': '(z-1)',
            'substituted_old_gcd_order': '1', 'gcd_order_after_base_change': 'z-1',
            'old_order_specialization_is_wrong': True,
            'specialized_complex': {'d1': rows(d1), 'd2': rows(d2)},
            'specialized_H0': 'S/(z-1)', 'specialized_H1': 'S/(z-1)',
            'specialized_H2': '0', 'new_H1_cycle': rows(cycle),
            'new_H1_cycle_boundary_residual': rows(residual),
            'new_H1_nonboundary_witness': 'cycle (1,-1) is not a multiple of (-(z-1),z-1); augment z=1',
            'nonflat_base_change': True,
            'H1_of_base_changed_complex_is_not_base_change_of_old_H1': True,
            'generic_geometric_specialization_map_claimed': False,
            'automatic_promotions': 0}


def fixture(mode='cover-support'):
    if mode not in ('cover-support', 'specialization-hostile'):
        raise ValueError('named cover/support or specialization mode required')
    return {'mode': mode, 'receiver': 'actual-marked-gamma-cap-torus-map',
            'coefficient': 'Z-Laurent-deck-modules',
            'cap_map': deepcopy(TROPICAL),
            'orientation': 'inherited-positive-gamma-transverse-cap',
            'cover': 'pullback-target-universal-cover',
            'retained_observer': 'full-Fitting-ideal-before-gcd-order'}


def receive_packet(packet):
    if type(packet) is not dict or type(packet.get('mode')) is not str:
        raise ValueError('literal packet with a named mode required')
    expected = fixture(packet['mode'])
    matrix = packet.get('cap_map')
    if (type(matrix) is not list or len(matrix) != 4 or
            any(type(row) is not list or len(row) != 2 or
                any(type(value) is not int for value in row) for row in matrix)):
        raise ValueError('literal integral actual cap matrix required')
    if set(packet) != set(expected) or any(
            type(packet[k]) is not type(expected[k]) or packet[k] != expected[k]
            for k in expected):
        raise ValueError('changed coefficient, cap, orientation, cover, or observer guard')
    result = cover_support() if packet['mode'] == 'cover-support' else specialization_hostile()
    return {'input': deepcopy(packet), 'result': deepcopy(result), 'automatic_promotions': 0}


def certificate():
    return {'schema': 'Theory330Work2Evidence-v1',
            'cover': receive_packet(fixture()),
            'specialization': receive_packet(fixture('specialization-hostile')),
            'automatic_promotions': 0}
