"""Exact pairing/retraction producer; geometry is a separately scoped proof."""
from fractions import Fraction as Q

from theory264_fisher import rational
from theory264_plane_cover import FAMILY
from theory265_hodge import mm, mv, zero


def ident(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def trans(a):
    return [list(row) for row in zip(*a)]


def sub(a, b):
    return [[x-y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def inverse(a):
    n = len(a)
    aug = [list(row) + unit for row, unit in zip(a, ident(n))]
    for j in range(n):
        pivot = next((i for i in range(j, n) if aug[i][j]), None)
        if pivot is None:
            raise ValueError('required pairing restriction is degenerate')
        aug[j], aug[pivot] = aug[pivot], aug[j]
        q = aug[j][j]
        aug[j] = [x/q for x in aug[j]]
        for i in range(n):
            if i != j:
                q = aug[i][j]
                aug[i] = [x-q*y for x, y in zip(aug[i], aug[j])]
    return [row[n:] for row in aug]


def matrix(a, rows, cols, name):
    if type(a) is not list or len(a) != rows or any(type(r) is not list or len(r) != cols for r in a):
        raise ValueError(name + ': matrix dimensions differ')
    return [[rational(x) for x in r] for r in a]


def encode(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, list):
        return [encode(x) for x in value]
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    return value


def polarized_retraction(*, injection, source_transport, target_transport, target_pairing):
    if type(injection) is not list or not 1 <= len(injection) <= 64:
        raise ValueError('target dimension must be1..64')
    if type(injection[0]) is not list or not 1 <= len(injection[0]) <= min(32, len(injection)):
        raise ValueError('source dimension must be1..32 and no larger than target')
    m, n = len(injection), len(injection[0])
    j = matrix(injection, m, n, 'injection')
    a = matrix(source_transport, n, n, 'source transport')
    b = matrix(target_transport, m, m, 'target transport')
    q = matrix(target_pairing, m, m, 'target pairing')
    if q != trans(q):
        raise ValueError('this receiver requires a symmetric pairing')
    inverse(q)
    if mm(trans(b), mm(q, b)) != q:
        raise ValueError('target transport does not preserve the supplied pairing')
    if mm(b, j) != mm(j, a):
        raise ValueError('injection does not intertwine the transports')
    g = mm(trans(j), mm(q, j))
    r = mm(inverse(g), mm(trans(j), q))
    assert mm(r, j) == ident(n)
    assert mm(r, b) == mm(a, r)
    assert mm(trans(a), mm(g, a)) == g
    e = mm(j, r)
    assert mm(e, e) == e and mm(e, b) == mm(b, e)
    return encode({'injection': j, 'source_transport': a, 'target_transport': b,
                   'target_pairing': q, 'restricted_pairing': g, 'retraction': r,
                   'image_projector': e, 'source_dimension': n, 'target_dimension': m,
                   'authority': 'exact supplied rational linear split-transport witness, not a constructed VHS',
                   'automatic_promotions': 0})


def transfer_detector(*, retraction_packet, source_detector, source_vector):
    # Recompute all guards from original data; do not trust an asserted inverse.
    keys = ('injection', 'source_transport', 'target_transport', 'target_pairing')
    if type(retraction_packet) is not dict or not all(k in retraction_packet for k in keys):
        raise ValueError('actual pairing/transport input packet required')
    rebuilt = polarized_retraction(**{k: retraction_packet[k] for k in keys})
    if retraction_packet != rebuilt:
        raise ValueError('retraction packet is stale or forged')
    n, m = rebuilt['source_dimension'], rebuilt['target_dimension']
    if type(source_detector) is not list or not 1 <= len(source_detector) <= 64:
        raise ValueError('nonempty bounded source detector required')
    p = matrix(source_detector, len(source_detector), n, 'source detector')
    if type(source_vector) is not list or len(source_vector) != n:
        raise ValueError('source vector dimensions differ')
    v = list(map(rational, source_vector))
    j = matrix(rebuilt['injection'], m, n, 'injection')
    r = matrix(rebuilt['retraction'], n, m, 'retraction')
    a = matrix(rebuilt['source_transport'], n, n, 'source transport')
    b = matrix(rebuilt['target_transport'], m, m, 'target transport')
    if any(any(row) for row in mm(p, sub(a, ident(n)))):
        raise ValueError('source detector fails to annihilate T-1')
    pt = mm(p, r)
    target = mv(j, v)
    observed = mv(pt, target)
    assert observed == mv(p, v)
    assert not any(any(row) for row in mm(pt, sub(b, ident(m))))
    return encode({'target_detector': pt, 'target_vector': target, 'detected': observed,
                   'nonzero_target_coinvariant': any(observed),
                   'source_fixed_by_transport': mv(a, v) == v,
                   'zero_means': 'inconclusive for this detector, not a vanishing theorem',
                   'authority': 'supplied rational coinvariant image test; no geometry or admissibility inferred',
                   'automatic_promotions': 0})


def pilot(shear=2, exponent=1):
    if type(shear) is not int or type(exponent) is not int:
        raise ValueError('integer pilot parameters required')
    q = zero(5)
    q[0][2] = q[2][0] = 1
    q[1][1] = -1
    q[3][3] = q[4][4] = 1
    b = ident(5)
    b[0][1] = b[1][2] = 1
    b[0][2] = Q(1, 2)
    a = [r[:4] for r in b[:4]]
    u = ident(5)
    for i, v in enumerate((1, 0, 1, shear)):
        u[i][4] = v
    ui = inverse(u)
    j = mm(u, [r[:4] for r in ident(5)])
    b = mm(u, mm(b, ui))
    q = mm(trans(ui), mm(q, ui))
    packet = polarized_retraction(injection=j, source_transport=a, target_transport=b, target_pairing=q)
    answer = transfer_detector(retraction_packet=packet, source_detector=[[0, 0, 1, 0], [0, 0, 0, 1]],
                               source_vector=[0, 0, 0, exponent])
    assert answer['detected'] == ['0', str(exponent)]
    return {'input': encode(dict(injection=j, source_transport=a, target_transport=b, target_pairing=q)),
            'retraction': packet, 'image_test': answer}


def isotropic_hostile():
    q = [[0, 0, 1], [0, -1, 0], [1, 0, 0]]
    b = [[1, 1, Q(1, 2)], [0, 1, 1], [0, 0, 1]]
    j = [[1], [0], [0]]
    # e1 is invariant but is (T-1)e2; ambient pairing is nondegenerate.
    assert mv(sub(b, ident(3)), [0, 1, 0]) == [1, 0, 0]
    try:
        polarized_retraction(injection=j, source_transport=[[1]], target_transport=b, target_pairing=q)
    except ValueError as exc:
        assert 'degenerate' in str(exc)
        return {'rejected': True, 'reason': str(exc), 'source_dimension': 1,
                'target_dimension': 3, 'source_coinvariant_nonzero': True,
                'target_image_coinvariant_zero': True, 'automatic_promotions': 0}
    raise AssertionError('isotropic restriction was accepted')


def join_packet(*, family=FAMILY, central_t=2, unit_exponent=1):
    if family != FAMILY or type(central_t) is not int or central_t not in (-2, 2) or type(unit_exponent) is not int:
        raise ValueError('only the named split family, two collisions and integral unit exponents are proved')
    return {'family': FAMILY, 'central_t': central_t, 'unit_exponent': unit_exponent,
            'resolved_object': 'P_S(L+Lprime), resolution of the relative join image, not the whole octic',
            'source_surface_dimension': 2, 'join_fibre_dimension': 3, 'target_fibre_dimension': 4,
            'source_higher_Chow': [2, 1], 'target_higher_Chow': [3, 1],
            'source_VHS_weight_after_twist': 4, 'target_VHS_weight': 4,
            'source_H1_tensor_dimension': 42*42,
            'ambient_primitive_H4_dimension': (7**6+7)//8,
            'native_nearby_coinvariant_nonzero': unit_exponent != 0,
            'admissibility': 'source-scoped general higher-cycle theorem plus direct decomposable Kummer identification',
            'Sasaki_residue_dimension_guard': False,
            'ambient_semistable_resolution_constructed': False,
            'central_support_cycle_class_comparison_constructed': False,
            'authority': 'named geometric proof in theory266-hodge.md plus cited foundations; not inferred from a finite matrix pilot',
            'automatic_promotions': 0}
