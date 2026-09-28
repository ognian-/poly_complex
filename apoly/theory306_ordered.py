"""A native Heisenberg swap and the second ordered integral Massey class."""
import sympy as s
from theory305_massey import mul, A, B, C, T, U, R, d1, d2, bar_period


def swap(g):
    x, y, z, t = g
    return (y, x, x*y-z, t)


def D(g):
    return g[2]-g[0]*g[1]


def V(g):
    return -g[1]*(g[1]-1)/s.Integer(2)


def S(g, h):
    return B(g)*D(h)+V(g)*A(h)


def dilation(g, p, q, r):
    return (p*g[0], q*g[1], p*q*g[2], r*g[3])


def symbolic_checks():
    g, h, k = [s.symbols(f'x{i} y{i} z{i} t{i}') for i in (1, 2, 3)]
    p, q, r = s.symbols('p q r')
    assert all(s.expand(a-b) == 0 for a, b in zip(swap(mul(g, h)), mul(swap(g), swap(h))))
    assert all(s.expand(a-b) == 0 for a, b in zip(swap(swap(g)), g))
    assert s.expand(C(swap(g))-D(g)) == 0
    assert s.expand(U(swap(g))-V(g)) == 0
    assert s.expand(d1(D, g, h)-B(g)*A(h)) == 0
    assert s.expand(d1(V, g, h)-B(g)*B(h)) == 0
    assert s.expand(S(g, h)-R(swap(g), swap(h))) == 0
    assert s.expand(d2(S, g, h, k)) == 0
    wrong = lambda a, b: -B(a)*C(b)
    defect = s.expand(d2(wrong, g, h, k))
    assert defect != 0
    assert all(s.expand(a-b) == 0 for a, b in zip(swap(dilation(g, p, q, r)),
                                                         dilation(swap(g), q, p, r)))
    correction = p*(q-q*q)/2
    scaling = S(dilation(g, p, q, r), dilation(h, p, q, r))-q*q*p*S(g, h)
    assert s.expand(scaling-correction*d1(D, g, h)) == 0
    return {'swap_is_group_involution': True, 'swapped_defining_system_exact': True,
            'dD_equals_BA': True, 'dV_equals_BB': True, 'dS_equals_zero': True,
            'pullback_R_equals_S_as_ordered_cochains': True,
            'swap_dilation_square_commutes': True,
            'swapped_scaling_coboundary_coefficient': str(correction),
            'naive_minus_BC_cocycle_defect': str(defect)}


def integer(value):
    if type(value) is not int or abs(value) > 10**6:
        raise ValueError('literal integers of absolute value at most 10^6 required')
    return value


def element(value):
    if type(value) is not list or len(value) != 4:
        raise ValueError('four ordered integer coordinates required')
    return tuple(map(integer, value))


def construct(packet):
    if type(packet) is not dict or set(packet) != {'elements', 'scales'}:
        raise ValueError('exact elements/scales packet required')
    elements = packet['elements']
    scales = packet['scales']
    if type(elements) is not list or len(elements) != 3:
        raise ValueError('three group elements required')
    if type(scales) is not list or len(scales) != 3:
        raise ValueError('three integer dilation scales required')
    g, h, k = map(element, elements)
    p, q, r = map(integer, scales)
    assert swap(mul(g, h)) == mul(swap(g), swap(h))
    assert S(g, h) == R(swap(g), swap(h)) and d2(S, g, h, k) == 0
    correction = s.Integer(p)*(q-q*q)/2
    residual = S(dilation(g, p, q, r), dilation(h, p, q, r))-p*q*q*S(g, h)
    assert residual == correction*d1(D, g, h)
    return {'schema': 'Theory306OrderedSwapCertificate-v1',
            'swapped_elements': [list(swap(v)) for v in (g, h, k)],
            'R_value': int(R(g, h)), 'S_value': int(S(g, h)),
            'pullback_R_value': int(R(swap(g), swap(h))),
            'S_cocycle_defect': int(d2(S, g, h, k)),
            'scaling_difference': int(residual), 'coboundary_coefficient': int(correction),
            'native_receiver': 'normalized ordered group nerve of Gamma times Z',
            'strict_CE_to_ordered_DGA_map_constructed': False,
            'holomorphic_swap_claimed': False, 'automatic_promotions': 0}


def receipt():
    x, y, z, t = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    pairs = [(x, z), (y, z), (x, t), (y, t)]
    period = lambda f: [int(bar_period(f, *pair)) for pair in pairs]
    periods = [period(R), period(S)]
    ambiguity = [period(lambda g, h: A(g)*T(h)), period(lambda g, h: B(g)*T(h))]
    assert periods == [[-1, 0, 0, 0], [0, 1, 0, 0]]
    assert s.Matrix(ambiguity).rank() == 2
    assert s.Matrix(ambiguity+periods).rank() == 4
    return {'schema': 'Theory306OrderedHeisenbergSwap-v1',
            'baseline': '7167b0488ef73250facf822c724368dd04055ffe',
            'checks': symbolic_checks(), 'torus_order': ['XZ', 'YZ', 'XT', 'YT'],
            'representative_period_rows_R_S': periods, 'full_common_ambiguity_rows': ambiguity,
            'independent_quotient_classes': 2, 'integral_period_quotient_is_unimodular': True,
            'zero_in_either_Massey_affine_set': False,
            'literal_example': construct({'elements': [[3, -2, 1, 4], [-1, 2, 5, 0], [2, 1, -3, 1]],
                                          'scales': [-2, 3, 1]}),
            'authority': 'symbolic integral cochain identities plus inherited native Gysin/Kunneth period comparison',
            'strict_CE_to_ordered_DGA_map_constructed': False, 'automatic_promotions': 0}
