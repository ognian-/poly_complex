"""Cleared polynomial and divisor-degree checks for the named plane quotient.

The scheme construction and flatness argument live in theory264-plane-cover.md.
These finite calculations alone do not certify a geometric model or octic join.
"""
from fractions import Fraction as Q
from theory262_semistable import _v, _Polynomial, _VARIABLES

FAMILY = 'Theory248-C_t-to-D_t-over-R8=1-t2/4'


def reduce_quadratics(polynomial, v_squared, t_squared):
    out = _Polynomial()
    for powers, coefficient in polynomial.terms.items():
        powers = list(powers)
        vpower, tpower = powers[_VARIABLES.index('V')], powers[_VARIABLES.index('t')]
        powers[_VARIABLES.index('V')] %= 2; powers[_VARIABLES.index('t')] %= 2
        out += _Polynomial({tuple(powers): coefficient})*v_squared**(vpower//2)*t_squared**(tpower//2)
    return out


def reduce_node(polynomial):
    """Normal form using V²=1-a⁸, t²=4-4w⁸a⁸ (a uses slot s)."""
    w, a = _v('w'), _v('s')
    return reduce_quadratics(polynomial, 1-a**8, 4-4*w**8*a**8)


def charts(central_t=2, *, family=FAMILY):
    if type(central_t) is not int or central_t not in (-2, 2) or family != FAMILY:
        raise ValueError('only the named t=±2 plane quotient is constructed')
    w, a, V, t = [_v(v) for v in ('w', 's', 'V', 't')]
    y4 = w**4*V-t*Q(1, 2); d4 = 2*y4
    numerator = t*V+w**4*(2*a**8-1)
    residual = reduce_node(numerator**2-w**8+t*d4+d4**2*a**8)
    if residual.terms:
        raise AssertionError('quotient target equation failed')
    R0, q = _v('r'), _v('w')
    tail_d4 = 2*R0**4*V-t
    tail_N = t*V+R0**4*(2-q**8)
    tail_residual = reduce_quadratics(tail_N**2-R0**8*q**16+t*q**8*tail_d4+tail_d4**2,
                                     q**8-1, 4-4*R0**8)
    if tail_residual.terms:
        raise AssertionError('finite tail-chart equation failed')
    # d=c*y is a unit; k is the source blowup coordinate (slot X).
    d, di, k = _v('Y'), _v('Y', -1), _v('X')
    z, s, R = w**2*di, d*a**2, w*a
    identities = {
        'unresolved_zs=R2': z*s-R**2,
        'w_chart_target_R': (w**2*di)*(d*k)-w**2*k,
        'w_chart_target_s': (w**2*di)*(d*k)**2-d*w**2*k**2,
        'a_chart_target_R': (d*a**2)*(k*di)-a**2*k,
        'a_chart_target_z': (d*a**2)*(k*di)**2-a**2*k**2*di,
        'bridge_coordinate_overlap': (d*k)*(_v('X', -1)*di)-1,
    }
    if any(p.terms for p in identities.values()):
        raise AssertionError('blowup chart identity failed')
    return {'family': FAMILY, 'central_t': central_t,
        'equation_residual': residual.residual(),
        'tail_equation_residual': tail_residual.residual(),
        'chart_residuals': {key: p.residual() for key, p in identities.items()},
        'new_source_blowups': 8, 'new_exceptional_multiplicity': 2,
        'source_central_components': 14, 'source_central_reduced_nodes': 16,
        'target_bridge_count': 2, 'generic_degree': 8,
        'central_degree_checks': {'finite_elliptic': 2*1*4, 'tail_elliptic': 4*1*2,
                                  'each_rational_bridge': 4*2*1},
        'erased_multiplicity_bridge_degree': 4,
        'product_degree': 64, 'automatic_promotions': 0,
        'octic_join_nonvanishing_constructed': False}


def boundary_transport(unit_exponent=1, *, central_t=2, reduced_source=False, family=FAMILY):
    if type(unit_exponent) is not int or type(reduced_source) is not bool:
        raise ValueError('integer unit exponent and explicit scheme-fibre flag required')
    if reduced_source:
        raise ValueError('reduced source loses multiplicity two; finite-flat central pullback unavailable')
    data = charts(central_t, family=family)
    return {**data, 'R_exponent': unit_exponent, 'push_of_pulled_boundary': 64*unit_exponent,
            'nonzero_from_inherited_beta': unit_exponent != 0,
            'authority': 'chart receipt accompanying geometric proof, not an octic receiver'}
