"""Exact actual-cell metric and attachment response; ordinary finite trace only.

No dimension cap in the old Theory346 receiver is changed.  The constructor
uses the newly attached Theory348 integral boundary, with rational Green and
low-rank formulas rather than a large floating point diagonalization.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as F
from functools import lru_cache
from math import comb
import json

import theory345_overlap as cells
import theory348_integral as integral
from theory316_services import literal
from theory346_metric import eye, inverse, mul, transpose, strings

BASELINE = '4a6c622c89bf83ec4c8e1172121af56cefdd0141'
INPUT_SORT = 'Theory348ActualCellMetricInput-v1'
SCHEMA = INPUT_SORT
OUTPUT_SORT = 'Theory348ActualCellMetricResponse'
RETAINED, COMPLETED = integral.RETAINED, integral.COMPLETED
MODES = ('retained-3-skeleton', 'completed-4-torus')
ADDRESSES = (0, 1)
LOWER, UPPER = F(11, 16), F(21, 16)
FULL_COUNTS = (81, 324, 486, 324, 81)


def guard(mode):
    if type(mode) is not str or mode not in MODES:
        raise ValueError('actual retained or completed cellular receiver required')


def counts(mode):
    guard(mode)
    return FULL_COUNTS[:4] if mode == RETAINED else FULL_COUNTS


def parameter(t):
    if type(t) is not F or abs(t) > F(1, 4):
        raise ValueError('exact rational parameter in [-1/4,1/4] required')
    return t


@lru_cache(None)
def columns(degree):
    if type(degree) is not int or not 1 <= degree <= 4:
        raise ValueError('actual boundary degree1..4 required')
    return tuple(tuple(sorted(integral.boundary(degree, {a: 1}, COMPLETED).items()))
                 for a in range(FULL_COUNTS[degree]))


@lru_cache(None)
def rows(degree):
    out = [[] for _ in range(FULL_COUNTS[degree-1])]
    for j, col in enumerate(columns(degree)):
        for i, c in col:
            out[i].append((j, c))
    return tuple(tuple(row) for row in out)


def sparse_apply(cols, x, n):
    out = [F(0)]*n
    for j, value in enumerate(x):
        if value:
            for i, c in cols[j]:
                out[i] += c*value
    return out


def boundary_apply(degree, x):
    return sparse_apply(columns(degree), x, FULL_COUNTS[degree-1])


def differential_apply(degree, x):
    return [sum((c*x[i] for i, c in col), F(0)) for col in columns(degree+1)]


def vector(n, address):
    x = [F(0)]*n
    x[address] = F(1)
    return x


def gram(x, t, inverted=False):
    parameter(t)
    y = list(x)
    a, b = ADDRESSES
    if inverted:
        y[a], y[b] = x[a]-t*x[b], -t*x[a]+(1+t*t)*x[b]
    else:
        y[a], y[b] = (1+t*t)*x[a]+t*x[b], t*x[a]+x[b]
    return y


def metric_at(degree, x, t, inverted=False):
    return gram(x, t, inverted) if degree == 3 else list(x)


def laplacian_apply(degree, x, t, mode):
    dims = counts(mode)
    if type(degree) is not int or not 0 <= degree < len(dims) or len(x) != dims[degree]:
        raise ValueError('actual graded vector required')
    result = [F(0)]*len(x)
    if degree+1 < len(dims):
        result = metric_at(degree, boundary_apply(degree+1,
                 metric_at(degree+1, differential_apply(degree, x), t)), t, True)
    if degree:
        adjoint = metric_at(degree-1, boundary_apply(degree, metric_at(degree, x, t)), t, True)
        result = [a+b for a, b in zip(result, differential_apply(degree-1, adjoint))]
    return result


def polynomial_coefficients(equal_coordinates):
    coefficients = [1]
    for linear in [2]*equal_coordinates+[-1]*(4-equal_coordinates):
        out = [0]*(len(coefficients)+1)
        for j, c in enumerate(coefficients):
            out[j] += c
            out[j+1] += linear*c
        coefficients = out
    return coefficients


@lru_cache(None)
def green_entry(a, b):
    equal = sum(x == y for x, y in zip(cells.VERTICES[a], cells.VERTICES[b]))
    c = polynomial_coefficients(equal)
    return sum((F(c[j], j) for j in range(1, 5)), F(0))/243


def green_apply(x):
    nonzero = [(j, v) for j, v in enumerate(x) if v]
    return [sum((green_entry(i, j)*v for j, v in nonzero), F(0)) for i in range(81)]


def boundary_projector(x):
    return boundary_apply(4, green_apply(differential_apply(3, x)))


def constant_projector(degree, x):
    number = comb(4, degree)
    means = [sum(x[a::number], F(0))/81 for a in range(number)]
    return [means[a % number] for a in range(len(x))]


def unit_retained_projector(x):
    return [a+b for a, b in zip(boundary_projector(x), constant_projector(3, x))]


@lru_cache(None)
def unit_factors():
    p = tuple(tuple(unit_retained_projector(vector(324, a))) for a in ADDRESSES)
    q = tuple(tuple(F(i == a)-p[j][i] for i in range(324)) for j, a in enumerate(ADDRESSES))
    b = [[boundary_projector(vector(324, a))[i] for a in ADDRESSES] for i in ADDRESSES]
    aa = [[q[j][i] for j in range(2)] for i in ADDRESSES]
    return p, q, aa, b


def k_block(t):
    return [[t*t, t], [t, F(0)]]


def j_block(t):
    # I-G^-1 on the two selected coordinates, since det(G block)=1.
    return [[F(0), t], [t, -t*t]]


def plus_identity(a, sign=1):
    return [[F(i == j)+sign*a[i][j] for j in range(len(a))] for i in range(len(a))]


@lru_cache(None)
def metric_factors(t):
    parameter(t)
    p, q, a, b = unit_factors()
    c = mul(inverse(plus_identity(mul(k_block(t), a))), k_block(t))
    z = mul(inverse(plus_identity(mul(j_block(t), b), -1)), j_block(t))
    harmonic = []
    for axis in range(4):
        h = [F(i % 4 == axis) for i in range(324)]
        harmonic.append(tuple(h[i]-sum(q[j][i]*c[j][axis] for j in range(2))
                              if axis < 2 else h[i] for i in range(324)))
    g_h = [gram(h, t) for h in harmonic]
    hg = [[sum((x*y for x, y in zip(h, gh)), F(0)) for gh in g_h] for h in harmonic]
    return c, z, tuple(harmonic), tuple(tuple(h) for h in hg), tuple(tuple(h) for h in inverse(hg))


def retained_projector(x, t):
    p, q, _, _ = unit_factors()
    c = metric_factors(t)[0]
    # U^T P0 x is recovered from the two frozen P0 columns.
    coefficients = [sum((v*y for v, y in zip(col, x)), F(0)) for col in p]
    coefficients = [sum(c[i][j]*coefficients[j] for j in range(2)) for i in range(2)]
    px = unit_retained_projector(x)
    return [px[i]-sum(q[j][i]*coefficients[j] for j in range(2)) for i in range(324)]


def completed_projector(x, t):
    _, _, h, _, hi = metric_factors(t)
    gx = gram(x, t)
    rhs = [sum((a*b for a, b in zip(col, gx)), F(0)) for col in h]
    coefficients = [sum(hi[i][j]*rhs[j] for j in range(4)) for i in range(4)]
    return [sum(h[j][i]*coefficients[j] for j in range(4)) for i in range(324)]


def weighted_green_apply(x, t):
    y = green_apply(x)
    z = metric_factors(t)[1]
    # W=B4^T U, and W^T L0+ x=(B4 L0+ x)|U.
    rhs = [boundary_apply(4, y)[a] for a in ADDRESSES]
    coeff = [sum(z[i][j]*rhs[j] for j in range(2)) for i in range(2)]
    w = [F(0)]*81
    for j, address in enumerate(ADDRESSES):
        for i, c in rows(4)[address]:
            w[i] += c*coeff[j]
    correction = green_apply(w)
    return [a+b for a, b in zip(y, correction)]


def attachment_projector(x, t):
    return gram(boundary_apply(4, weighted_green_apply(differential_apply(3, x), t)), t, True)


def harmonic_projector(degree, x, t, mode):
    guard(mode)
    if degree != 3:
        return constant_projector(degree, x)
    return retained_projector(x, t) if mode == RETAINED else completed_projector(x, t)


def det2(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def determinant_multipliers(t):
    a, b = unit_factors()[2:]
    return det2(plus_identity(mul(k_block(t), a))), det2(plus_identity(mul(j_block(t), b), -1))


def unit_spectrum(degree, mode):
    guard(mode)
    if mode == RETAINED and degree == 3:
        return [[0, 84]]+[[3*j, 3*comb(4, j)*2**j] for j in range(1, 5)]
    return [[3*j, comb(4, degree)*comb(4, j)*2**j] for j in range(5)]


def unit_spectral_projector(degree, x, frequency_degree, mode):
    """Exact spectral idempotent, including the retained top truncation."""
    dims = counts(mode)
    if (type(degree) is not int or not 0 <= degree < len(dims) or len(x) != dims[degree]
            or type(frequency_degree) is not int or not 0 <= frequency_degree <= 4):
        raise ValueError('actual degree and frequency degree0..4 required')
    if degree == 3 and mode == RETAINED and frequency_degree == 0:
        return unit_retained_projector(x)
    number = comb(4, degree)
    out = [F(0)]*len(x)
    for a, v in enumerate(cells.VERTICES):
        for b, w in enumerate(cells.VERTICES):
            equal = sum(p == q for p, q in zip(v, w))
            weight = F(polynomial_coefficients(equal)[frequency_degree], 81)
            if weight:
                for axis in range(number):
                    out[number*a+axis] += weight*x[number*b+axis]
    if degree == 3 and mode == RETAINED:
        out = laplacian_apply(3, out, F(0), RETAINED)
        out = [v/(3*frequency_degree) for v in out]
    return out


def gap(degree):
    return F(3) if degree < 2 else F(33, 16) if degree < 4 else F(16, 7)


def _integer_apply(cols, x):
    out = {}
    for j, value in x.items():
        for i, c in cols[j]:
            out[i] = out.get(i, 0)+c*value
    return {i: c for i, c in out.items() if c}


@lru_cache(None)
def exact_unit_validation():
    square = 0
    for degree in range(2, 5):
        for col in columns(degree):
            if _integer_apply(columns(degree-1), dict(col)):
                raise ArithmeticError('actual boundary square')
            square += 1
    full = 0
    for degree, n in enumerate(FULL_COUNTS):
        for a in range(n):
            lhs = {}
            if degree:
                down = dict(columns(degree)[a])
                lhs = _integer_apply(rows(degree), down)
            if degree < 4:
                up = dict(rows(degree+1)[a])
                other = _integer_apply(columns(degree+1), up)
                for i, c in other.items():
                    lhs[i] = lhs.get(i, 0)+c
            lhs = {i: c for i, c in lhs.items() if c}
            vertex, axes = cells._decode(degree, a)
            expected = {a: 8}
            for axis in range(4):
                for step in (-1, 1):
                    v = list(vertex); v[axis] = (v[axis]+step) % 3
                    i = cells._address(tuple(v), axes)
                    expected[i] = expected.get(i, 0)-1
            if lhs != expected:
                raise ArithmeticError('actual full unit Laplacian differs from tensor graph')
            full += 1
    for a in range(81):
        g = green_apply(vector(81, a))
        lg = differential_apply(3, boundary_apply(4, g))
        if lg != [F(i == a)-F(1, 81) for i in range(81)] or sum(g):
            raise ArithmeticError('exact top Green inverse on mean-zero quotient')
    p, q, a, b = unit_factors()
    if a != [[F(20, 27), F(17, 162)], [F(17, 162), F(20, 27)]]:
        raise ArithmeticError('actual Q0 coordinate Gram')
    if b != [[F(20, 81), F(-17, 162)], [F(-17, 162), F(20, 81)]]:
        raise ArithmeticError('actual attachment coordinate Gram')
    for pp, qq in zip(p, q):
        if unit_retained_projector(pp) != list(pp) or unit_retained_projector(qq) != [F(0)]*324:
            raise ArithmeticError('unit P0,Q0 range identities')
    # Tensor idempotent reconstruction, including the truncation, with all
    # five frequency sectors on a nonconstant addressed input in each receiver.
    for mode in MODES:
        x = vector(324, 1)
        projections = [unit_spectral_projector(3, x, j, mode) for j in range(5)]
        if [sum(col[i] for col in projections) for i in range(324)] != x:
            raise ArithmeticError('complete actual unit spectral projector resolution')
        for j, col in enumerate(projections):
            if unit_spectral_projector(3, col, j, mode) != col:
                raise ArithmeticError('unit spectral projector idempotence')
            if laplacian_apply(3, col, F(0), mode) != [3*j*v for v in col]:
                raise ArithmeticError('actual unit spectral projector eigen-equation')
    return dict(actual_boundary_square_columns=square, actual_tensor_laplacian_columns=full,
                exact_green_inverse_columns=81, exact_lowrank_unit_columns=4,
                actual_unit_spectral_projector_sector_reconstructions=10)


@lru_cache(None)
def exact_metric_validation(t):
    parameter(t)
    exact_unit_validation()
    c, z, h, hg, hi = metric_factors(t)
    if c != transpose(c) or z != transpose(z) or mul(hg, hi) != eye(4):
        raise ArithmeticError('exact symmetric low-rank inverse identities')
    for col in h:
        if differential_apply(3, col) != [F(0)]*81 or boundary_apply(3, gram(col, t)) != [F(0)]*486:
            raise ArithmeticError('completed harmonic basis on actual differentials')
        if completed_projector(col, t) != list(col):
            raise ArithmeticError('actual harmonic projection fixes basis')
    # Every addressed source column is checked; no unit shadow is substituted.
    for a in range(324):
        x = vector(324, a)
        r, f, attached = retained_projector(x, t), completed_projector(x, t), attachment_projector(x, t)
        if boundary_apply(3, gram(r, t)) != [F(0)]*486:
            raise ArithmeticError('actual retained harmonic projector column')
        if [u-v for u, v in zip(r, f)] != attached:
            raise ArithmeticError('actual attachment/projector comparison column')
    for a in range(81):
        x = vector(81, a)
        g = weighted_green_apply(x, t)
        lg = differential_apply(3, gram(boundary_apply(4, g), t, True))
        if lg != [F(i == a)-F(1, 81) for i in range(81)] or sum(g):
            raise ArithmeticError('actual weighted top Green inverse')
    r, attached = determinant_multipliers(t)
    # Only the first two harmonic columns move, so the determinant is 2x2.
    if det2([list(row[:2]) for row in hg[:2]])/81**2 != attached/r:
        raise ArithmeticError('harmonic Gram versus attachment determinant law')
    return dict(actual_retained_harmonic_columns=324, actual_attachment_difference_columns=324,
                actual_completed_harmonic_basis_columns=4, exact_weighted_green_columns=81,
                harmonic_Gram_determinant_identity=True)


def metric_receipt(t, mode):
    guard(mode); parameter(t)
    c, z, h, hg, hi = metric_factors(t)
    p, q, a, b = unit_factors()
    r, attached = determinant_multipliers(t)
    betti = [1, 4, 6, 84] if mode == RETAINED else [1, 4, 6, 4, 1]
    degrees = [dict(degree=k, dimension=n, betti=betti[k], unit_spectrum=unit_spectrum(k, mode),
                    uniform_complement_gap=str(gap(k)),
                    finite_heat_upper=f'{betti[k]}+{n-betti[k]}*exp(-tau*{gap(k)})')
               for k, n in enumerate(counts(mode))]
    return dict(output_sort=OUTPUT_SORT, receiver=mode, t=str(t), actual_dimensions=list(counts(mode)),
        differentials='transpose of the retained actual signed integral boundary columns; degree3 differential exists only in completed receiver',
        degrees=degrees, metric_box=[str(LOWER), str(UPPER)],
        unit_spectral_projectors=dict(
            full_entry='same axis block: [z^j](1+2z)^e(1-z)^(4-e)/81; different blocks zero',
            retained_top_zero='P0', retained_top_positive='(B3^T B3)/(3j) times the completed E_j',
            coefficient_table=[polynomial_coefficients(e) for e in range(5)]),
        general346_ordered_positive_comparison=['11/21', '21/11'],
        sharper_d2_squared_singular_comparison=['11/16', '21/16'],
        sharper_d3_squared_singular_comparison=['16/21', '16/11'],
        gram_block=strings(plus_identity(k_block(t))), inverse_gram_block=strings(plus_identity(j_block(t), -1)),
        actual_projector_factors=dict(
            P0='B4 L0+ B4^T + four independent axis-constant J81/81 blocks',
            U_addresses=list(ADDRESSES), P0_U=strings(transpose(p)), Q0_U=strings(transpose(q)),
            U_transpose_Q0_U=strings(a), U_transpose_boundary_projector_U=strings(b),
            C=strings(c), retained='R_G=P0-Q0 U C U^T P0',
            completed_H_columns=strings(transpose(h)), completed_H_Gram=strings(hg),
            completed_H_Gram_inverse=strings(hi), completed='F_G=H (H^T G H)^-1 H^T G',
            weighted_Green_update=strings(z), weighted_Green='L_G+=L0+ + L0+ W Z W^T L0+; W=B4^T U',
            attachment='A_G=G^-1 B4 L_G+ B4^T=R_G-F_G'),
        exact_validation=exact_metric_validation(t),
        positive_pseudodeterminant_multiplier_retained3=str(r),
        positive_pseudodeterminant_multiplier_attachment4=str(attached),
        completed_harmonic_Gram_determinant_normalized=str(attached/r),
        transport=dict(formula='T(t<-s)=R_t on retained harmonic representatives; same restriction on completed harmonics',
                       exact_cocycle=True, preserves_d3_detector=True, squared_norm_ratio=['11/21', '21/11'],
                       euclidean_R_Lipschitz='384/121*abs(t-s)'),
        attachment_comparison=dict(harmonic_drop=80, independent_of_metric=True,
            orthogonal_split='R_G=F_G+A_G; images G-orthogonal',
            residual_squared_norm_upper='(7/16)*norm(d3 x)^2',
            finite_heat_identity='Tr exp(-tau L3_ret)-Tr exp(-tau L3_full)=81-Tr exp(-tau L4_full)',
            finite_heat_difference_bounds=['80*(1-exp(-16*tau/7))', '80*(1-exp(-192*tau/11))'],
            positive_pseudodeterminant_identity='det_positive L3_full = det_positive L3_ret * det_positive L4_full'),
        trace='ordinary-finite-dimensional', authority='receiver-local proof plus exact actual-cell rational reconstruction',
        geometric_Hodge_or_deRham_identification=False, positive_affine_concavity_claimed=False,
        Ricci_trajectory_produced=False, full_diffuse_Gamma_cast=False, automatic_promotions=0)


def fixture(mode=MODES[0]):
    guard(mode)
    return dict(schema=SCHEMA, input_sort=INPUT_SORT, mode=mode, baseline=BASELINE,
                coefficient='Q', parameter='1/4', periods=[3]*4,
                dimensions=list(counts(mode)), orientation='increasing-axis-wedge',
                metric_family='G3=I+U[[t^2,t],[t,0]]U^T; U=(e0,e1); other degrees identity',
                trace='ordinary-finite-dimensional', automatic_promotions=0)


def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:
        raise ValueError('literal actual-cell metric packet required')
    expected = fixture(packet.get('mode'))
    if set(packet) != set(expected):
        raise ValueError('exact actual-cell metric packet fields')
    if type(packet['parameter']) is not str or len(packet['parameter']) > 64:
        raise ValueError('bounded literal rational parameter required')
    try:
        t = F(packet['parameter'])
    except (ValueError, ZeroDivisionError):
        raise ValueError('literal rational parameter required') from None
    parameter(t)
    if abs(t.numerator) > 10**12 or t.denominator > 10**12:
        raise ValueError('bounded rational parameter')
    other = deepcopy(packet); other['parameter'] = expected['parameter']
    if other != expected or type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0:
        raise ValueError('changed differential, attachment, metric, trace, orientation or authority recipe')
    if any(type(n) is not int for n in packet['dimensions']) or any(type(n) is not int for n in packet['periods']):
        raise ValueError('literal integer dimensions and periods')
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=metric_receipt(t, packet['mode'])), automatic_promotions=0)


analyze = execute = receive_packet


def certificate():
    return dict(schema='Theory348ActualCellMetricEvidence-v1', baseline=BASELINE,
        exact_sparse_chain_differentials={str(k): [[list(v) for v in col] for col in columns(k)] for k in range(1, 5)},
        Green=dict(entry='(1/243)*sum_{j=1}^4 [z^j](1+2z)^e(1-z)^(4-e)/j; e=equal origin coordinates',
                   distance_entries=[str(sum((F(polynomial_coefficients(e)[j], j) for j in range(1, 5)), F(0))/243) for e in range(5)],
                   unit_validation=exact_unit_validation()),
        modes={mode: receive_packet(fixture(mode))['analysis']['result'] for mode in MODES},
        noncommuting_witness=dict(parameters=['1/4', '-1/4'], commutator_block=[['0', '-1/32'], ['1/32', '0']]),
        automatic_promotions=0)


if __name__ == '__main__':
    parser = ArgumentParser(); parser.add_argument('--mode', choices=MODES)
    args = parser.parse_args()
    print(json.dumps(receive_packet(fixture(args.mode)) if args.mode else certificate(), sort_keys=True, separators=(',', ':')))
