"""Exact negative-axis samples -> native rational response -> addressed geometry.

No pole data are an input.  The complete matrix response is checked, including
its constant energy block.  Acceptance constructs the unique compatible native
response; it does not authenticate an unrestricted external black box.
"""
from fractions import Fraction
import re

import sympy as s

from theory301_metric import (ONE, L, codes_checked, forward, inverse,
                              matrix_checked, positive, rational)

Z = s.Symbol('z')
MAX_APICES = 8
MAX_RATIONAL_BITS = 512


def evaluate(packet, z):
    """Evaluate a complete response packet; used only by checks/experiments."""
    z = rational(z)
    return (z*s.eye(2)-packet['constant_block']
            -sum((S/(z-q) for q, S in packet['poles']), s.zeros(2)))


def samples_from_native(apices, codes, epsilon, points=None):
    """Synthetic measurement fixture, not an argument to the inverse."""
    m = len(codes)
    points = tuple(-i for i in range(1, 2*m+1)) if points is None else points
    packet = forward(apices, codes, epsilon)
    return [{'z': rational(z), 'response': evaluate(packet, z)} for z in points]


def checked_samples(m, samples):
    if type(m) is not int or m < 1:
        raise ValueError('positive exact apex count required')
    if not isinstance(samples, (list, tuple)) or len(samples) != 2*m:
        raise ValueError('exactly 2m negative-axis matrix samples required')
    rows = []
    for item in samples:
        if type(item) is not dict or set(item) != {'z', 'response'}:
            raise ValueError('sample requires exactly z and response')
        z = rational(item['z'])
        if z >= 0:
            raise ValueError('strictly negative sampling point required')
        R = matrix_checked(item['response'])
        if R != R.T:
            raise ValueError('symmetric native response samples required')
        rows.append((z, R))
    if len({z for z, _ in rows}) != len(rows):
        raise ValueError('distinct sampling points required')
    return rows


def _scalar_denominator(m, rows):
    """Minimal uniquely interpolating strictly proper scalar, exact over Q."""
    values = [(z, s.cancel(((ONE.T*R*ONE)[0]-2*z)/z)) for z, R in rows]
    for k in range(1, m+1):
        A = s.Matrix([[z**i for i in range(k)]
                      + [-y*z**i for i in range(k)] for z, y in values])
        b = s.Matrix([y*z**k for z, y in values])
        try:
            solution, parameters = A.gauss_jordan_solve(b)
        except ValueError:
            continue
        if parameters.rows:
            continue
        P = s.Poly(sum(solution[i]*Z**i for i in range(k)), Z, domain=s.QQ)
        Q = s.Poly(Z**k+sum(solution[k+i]*Z**i for i in range(k)), Z, domain=s.QQ)
        if P.gcd(Q).degree() != 0 or any(Q.eval(z) == 0 for z, _ in values):
            continue
        if not all(P.eval(z) == y*Q.eval(z) for z, y in values):
            raise AssertionError('exact interpolation check failed')
        return k, P, Q
    raise ValueError('no unique strictly proper scalar response within degree bound')


def reconstruct_response(m, samples):
    """Extract a simple positive rational-pole response from sample data alone.

    This stage is a rational interpolation certificate, not native realization.
    For a native packet all poles are visible in the scalar contraction, even
    when several addressed apices share a pole.  Collisions therefore remain
    detectable as degree < m rather than being padded with fictitious poles.
    """
    rows = checked_samples(m, samples)
    k, scalar_numerator, Q = _scalar_denominator(m, rows)
    roots = Q.ground_roots()
    if len(roots) != k or any(q <= 0 or multiplicity != 1
                              for q, multiplicity in roots.items()):
        raise ValueError('positive simple rational poles required by this exact receiver')
    P = s.zeros(2)
    for i in range(2):
        for j in range(2):
            values = [(z, (R[i, j]-(z if i == j else 0))*Q.eval(z))
                      for z, R in rows]
            p = s.Poly(s.interpolate(values[:k+1], Z), Z, domain=s.QQ)
            if p.degree() > k or any(p.eval(z) != y for z, y in values):
                raise ValueError('matrix samples fail the extracted common-denominator check')
            P[i, j] = p.as_expr()
    D = -P.applyfunc(lambda p: s.Poly(p, Z).nth(k))
    poles = tuple((q, -P.subs(Z, q)/Q.diff().eval(q)) for q in sorted(roots))
    result = {'constant_block': D, 'poles': poles, 'degree': k,
              'denominator': Q.as_expr(), 'scalar_numerator': scalar_numerator.as_expr(),
              'matrix_numerator': P, 'sample_count': len(rows),
              'pole_extraction_certified': True, 'native_realization_certified': False}
    if any(evaluate(result, z) != R for z, R in rows):
        raise AssertionError('complete extracted response misses an input sample')
    return result


def recover(epsilon, codes, samples):
    """Construct the unique compatible separated native rational response."""
    epsilon = positive(epsilon)
    codes = codes_checked(codes)
    packet = reconstruct_response(len(codes), samples)
    if packet['degree'] != len(codes):
        raise ValueError('visible pole count below apex count: collision or non-native data; change probe')
    answer = inverse(epsilon, codes, packet['constant_block'], packet['poles'])
    packet['native_realization_certified'] = True
    return {'apices': answer['apices'], 'response_packet': packet,
            'sample_count': len(samples), 'native_realization_certified': True,
            'pole_extraction_certified': True, 'unique_compatible_native_response': True,
            'unique_in_known_addressed_model': True,
            'external_black_box_authenticated': False,
            'noisy_extraction_certified': False, 'automatic_promotions': 0}


def _literal(value):
    if type(value) is int:
        if value.bit_length() > MAX_RATIONAL_BITS:
            raise ValueError('literal rational exceeds 512-bit service cap')
        result = Fraction(value)
    elif (type(value) is str and len(value) <= 320
          and re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?', value)):
        result = Fraction(value)
    else:
        raise ValueError('exact integer or rational-string literal required')
    if max(abs(result.numerator).bit_length(), result.denominator.bit_length()) > MAX_RATIONAL_BITS:
        raise ValueError('literal rational exceeds 512-bit service cap')
    return s.Rational(result.numerator, result.denominator)


def construct(request):
    """Bounded callable receiver: epsilon, codes, exactly 2m matrix samples.

    Only integer/rational-string literals, m <= 8, <= 512-bit rationals.
    Failing a guard is not a proof of impossibility for unrestricted geometry.
    """
    if type(request) is not dict or set(request) != {'epsilon', 'codes', 'samples'}:
        raise ValueError('request requires exactly epsilon, codes, samples')
    codes = request['codes']
    if type(codes) is not list or not 1 <= len(codes) <= MAX_APICES:
        raise ValueError('one to eight addressed codes required')
    source = request['samples']
    if type(source) is not list or len(source) != 2*len(codes):
        raise ValueError('exactly 2m samples required')
    samples = []
    for item in source:
        if type(item) is not dict or set(item) != {'z', 'response'}:
            raise ValueError('sample requires exactly z and response')
        matrix = item['response']
        if (type(matrix) is not list or len(matrix) != 2
                or any(type(row) is not list or len(row) != 2 for row in matrix)):
            raise ValueError('literal 2x2 sample matrix required')
        samples.append({'z': _literal(item['z']),
                        'response': [[_literal(x) for x in row] for row in matrix]})
    from theory299_transport import serial
    result = recover(_literal(request['epsilon']), [_literal(c) for c in codes], samples)
    return {'schema': 'Theory304ExactSampleMetric-v1', 'result': serial(result),
            'authority': 'exact native sample reconstruction; no unrestricted black-box provenance claim',
            'automatic_promotions': 0}


def gap_certificate(stiffnesses, codes, lo, hi, steps):
    """A certified global gap enclosure on a prescribed compact probe interval.

    Unequal stiffnesses and interior collisions are allowed.  Exact grid values
    are lower bounds, and a proved Lipschitz margin supplies an upper bound.
    No algebraic optimizer or unbounded-interval optimum is claimed.
    """
    codes = codes_checked(codes)
    stiffnesses = tuple(positive(a) for a in stiffnesses)
    if len(stiffnesses) != len(codes) or len(codes) < 2:
        raise ValueError('at least two addressed positive stiffnesses required')
    lo, hi = positive(lo), positive(hi)
    if lo >= hi or type(steps) is not int or not 1 <= steps <= 4096:
        raise ValueError('ordered positive compact interval and one to 4096 steps required')
    pairs = [(i, j) for i in range(len(codes)) for j in range(i+1, len(codes))]
    derivative_bounds = [a*c/(1+c*lo)**2 for a, c in zip(stiffnesses, codes)]
    lipschitz = max(derivative_bounds[i]+derivative_bounds[j] for i, j in pairs)
    mesh = (hi-lo)/steps
    rows = []
    for n in range(steps+1):
        e = lo+n*mesh
        poles = [a/(1+c*e) for a, c in zip(stiffnesses, codes)]
        rows.append((min(abs(poles[i]-poles[j]) for i, j in pairs), e))
    lower, probe = max(rows, key=lambda row: (row[0], -row[1]))
    return {'epsilon': probe, 'attained_gap': lower,
            'optimum_interval': (lower, lower+lipschitz*mesh/2),
            'lipschitz_bound': lipschitz, 'mesh': mesh,
            'domain': (lo, hi), 'evaluated_probes': steps+1,
            'criterion': 'largest smallest pole gap on the stated compact interval',
            'exact_optimizer_claimed': False, 'automatic_promotions': 0}


def receipt():
    from theory299_transport import serial
    geometry = ((-2, s.Rational(1,4)), (s.Rational(1,3), s.Rational(1,6)),
                (s.Rational(7,5), s.Rational(2,9)))
    codes = [1, 2, 5]
    epsilon = s.Rational(2,3)
    data = samples_from_native(geometry, codes, epsilon)
    answer = recover(epsilon, codes, data)
    assert answer['apices'] == geometry
    collision_geometry = [(0, s.Rational(1,4)), (1, s.Rational(1,6))]
    collided = reconstruct_response(2, samples_from_native(collision_geometry, [1,2], 1))
    assert collided['degree'] == 1
    separated = recover(2, [1,2], samples_from_native(collision_geometry, [1,2], 2))
    assert separated['apices'] == tuple(collision_geometry)
    design = gap_certificate([2,3], [1,2], s.Rational(1,10), 4, 128)
    return serial({'schema': 'Theory304MetricSamplesAndDesign-v1',
        'baseline_commit': '1e4646c5e02f3f5e6da64ddc0c2181cb1a5788e3', 'automatic_promotions': 0,
        'sample_theorem': '2m distinct strictly negative exact matrix samples suffice at a separated probe',
        'finite_active_schedule_bound': '2m*(binomial(m,2)+1) matrix samples in the worst case',
        'sample_to_native_example': {'input': {'epsilon': epsilon, 'codes': codes, 'samples': data},
                                    'reconstruction': answer},
        'collision_control': {'epsilon_1_degree': collided['degree'], 'epsilon_2_recovered': separated['apices']},
        'unequal_stiffness_design': design,
        'authority': 'written all-size rational reconstruction theorem; exact bounded companions',
        'non_claims': ['noisy samples to pole enclosures', 'uniform conditioning',
                       'optimal sample count', 'unknown incidence', 'unrestricted external response authentication',
                       'global unequal-stiffness optimum over all positive probes']})


if __name__ == '__main__':
    from theory257_adjudication import install, json_data
    install('theory304-metric.json', json_data(receipt()))
    print('PASS exact negative-axis response reconstruction and unequal-stiffness design enclosure')
