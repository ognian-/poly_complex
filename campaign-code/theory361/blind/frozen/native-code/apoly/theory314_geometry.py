"""A non-product integral derived-star Work2 receiver.

The carrier is a PL ball inside the literal Theory313 graph.  Reverse ordered
barycentric flags and the minimum-vertex map transport normal Thom cocycles.
No all-chain commuting-cap or algebraic Chow-return theorem is asserted.
"""
from collections import defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
import json

from theory313_geometry import (ZERO, INFINITY, boundary, clean, graph_chain,
                               product_chain, sphere, thom_value)

CORNER = (ZERO, ZERO)


def _parity(indices):
    return (-1) ** sum(a > b for i, a in enumerate(indices)
                      for b in indices[i + 1:])


def subdivide(chain, star_vertex=None):
    """Geometric barycentric subdivision, ordered by REVERSE inclusion.

If star_vertex is supplied, retain exactly the top flags containing that
original vertex as a singleton.  This is the closed derived star on a pure
oriented manifold chain; it is not a chain map on arbitrary chains.
"""
    result = defaultdict(int)
    for simplex, coefficient in chain.items():
        n = len(simplex) - 1
        if star_vertex is not None and star_vertex not in simplex:
            continue
        orders = (permutations(range(n + 1)) if star_vertex is None else
                  ((simplex.index(star_vertex),) + tail for tail in
                   permutations(i for i in range(n + 1)
                                if simplex[i] != star_vertex)))
        for order in orders:
            flag = tuple(tuple(simplex[i] for i in sorted(order[:j]))
                         for j in range(n + 1, 0, -1))
            result[flag] += coefficient * _parity(order) * (-1) ** (n*(n+1)//2)
    return clean(result)


@lru_cache(maxsize=1)
def _ball_items():
    return tuple(sorted(subdivide(graph_chain(), CORNER).items()))


def ball():
    """Return a fresh chain dictionary; cached construction is immutable."""
    return dict(_ball_items())


def all_faces(chain):
    return {tuple(s[i] for i in inds) for s in chain
            for size in range(1, len(s) + 1)
            for inds in combinations(range(len(s)), size)}


def in_face(vertex, factor, pole):
    return all(v[factor] == pole for v in vertex)


def minimum_vertex_push(chain):
    """Normalized simplicial chain map of the ordered minimum-vertex map."""
    result = defaultdict(int)
    for simplex, coefficient in chain.items():
        mapped = tuple(vertex[0] for vertex in simplex)
        if len(set(mapped)) == len(mapped):
            result[mapped] += coefficient
    return clean(result)


def transported_thom(simplex, factor, pole):
    if type(factor) is not int or factor not in (0, 1):
        raise ValueError('literal named coordinate 0 or 1 required')
    if type(pole) is not int or pole not in (ZERO, INFINITY):
        raise ValueError('literal named pole required')
    return thom_value(tuple(vertex[0] for vertex in simplex), factor, pole)


def cap(chain, factor, pole):
    result = defaultdict(int)
    # Validate the receiver even on an empty input.
    transported_thom((), factor, pole)
    for simplex, coefficient in chain.items():
        if len(simplex) >= 3:
            value = transported_thom(simplex[:3], factor, pole)
            if value:
                result[simplex[2:]] += coefficient * value
    return clean(result)


def _add(destination, source, scale=1):
    for simplex, coefficient in source.items():
        destination[simplex] += scale * coefficient


def admissibility(chain, degree, fixed=()):
    """Exact support dimensions on residual pole faces, including corners.

The derived-star carrier misses deleted support altogether, so no quotient
of support is necessary.  Empty intersection is denoted null, not dimension
-1 used in a potentially invalid negative-dimension comparison.
"""
    available = tuple(i for i in (0, 1) if i not in dict(fixed))
    rows = []
    for size in range(1, len(available) + 1):
        for axes in combinations(available, size):
            for poles in product((ZERO, INFINITY), repeat=size):
                equations = tuple(zip(axes, poles))
                sizes = [sum(all(in_face(v, f, p) for f, p in equations)
                             for v in s) for s in chain]
                nonempty = [number - 1 for number in sizes if number]
                dimension = max(nonempty) if nonempty else None
                bound = degree - 2 * size
                rows.append({'equations': [list(e) for e in equations],
                             'dimension': dimension, 'bound': bound,
                             'passes': dimension is None or dimension <= bound})
    return rows


def _state_clean(state):
    return {key: clean(chain) for key, chain in state.items() if clean(chain)}


def faces(state):
    """Cubical face with a separate carrier for every fixed-face address."""
    result = defaultdict(lambda: defaultdict(int))
    for (remaining, fixed), chain in state.items():
        for position, factor in enumerate(remaining):
            for pole, end_sign in ((ZERO, 1), (INFINITY, -1)):
                target = (tuple(f for f in remaining if f != factor),
                          tuple(sorted(fixed + ((factor, pole),))))
                _add(result[target], cap(chain, factor, pole),
                     (-1)**position * end_sign)
    return _state_clean(result)


def ordinary(state, signed=False):
    return _state_clean({key: {s: c * ((-1)**(2-len(key[0])) if signed else 1)
                              for s, c in boundary(chain).items()}
                         for key, chain in state.items()})


def total(state, correct_sign=True):
    result = defaultdict(lambda: defaultdict(int))
    for component in (faces(state), ordinary(state, signed=correct_sign)):
        for key, chain in component.items():
            _add(result[key], chain)
    return _state_clean(result)


def _encoded(chain, vertex_ids=None):
    if vertex_ids is None:
        return [[s, c] for s, c in sorted(chain.items())]
    return [[list(vertex_ids[v] for v in s), c] for s, c in sorted(chain.items())]


def digest(chain):
    return sha256(json.dumps(_encoded(chain), separators=(',', ':')).encode()).hexdigest()


def _state_receipt(state):
    return [{'remaining': list(key[0]), 'fixed': [list(e) for e in key[1]],
             'simplices': len(chain), 'sha256': digest(chain)}
            for key, chain in sorted(state.items())]


def edge_square_in_star(s, t):
    """Exact membership on [1,north]^2; s,t measure distance FROM north.

On either prism triangle the north-corner barycentric weight is 1-max(s,t),
and the other two are min(s,t), abs(s-t).  Its barycentric star selects the
largest corner weight.  Inputs use exact rational arithmetic in the tests.
"""
    if not (0 <= s <= 1 and 0 <= t <= 1):
        raise ValueError('unit edge-square coordinates required')
    return 1 - max(s, t) >= max(min(s, t), abs(s - t))


def _literal_json(value):
    if type(value) in (str, int, bool, type(None)):
        return True
    if type(value) is list:
        return all(_literal_json(v) for v in value)
    if type(value) is dict:
        return all(type(k) is str and _literal_json(v) for k, v in value.items())
    return False


@lru_cache(maxsize=32)
def _precursor_json(parameters):
    from theory312_geometric_work2 import witness
    from theory313_geometry import receive_graph_square
    out = receive_graph_square({'status': 'constructed', **witness(*parameters),
                                'output_kind': 'literal algebraic graph-square recipe',
                                'automatic_promotions': 0})
    receiver_status = out.pop('status')
    expected = {**out, 'status': 'constructed', 'receiver_status': receiver_status}
    return json.dumps(expected, sort_keys=True, separators=(',', ':'), allow_nan=False)


def receive_cap_packet(packet, include_tables=True):
    """Consume the EXACT derived Theory313 NativeThomCapGraphSquare packet.

    This is the thom service envelope, not a raw alleged cap/graph witness.
    Canonical JSON distinguishes bool/int aliases in nested coefficients;
    recursive validation also excludes tuples, floats and custom objects.
    """
    if type(packet) is not dict or not _literal_json(packet):
        raise ValueError('literal JSON derived NativeThomCapGraphSquare required')
    parameters = packet.get('parameters')
    if (type(parameters) is not list or len(parameters) != 4 or
            any(type(x) is not int or abs(x) > 100 for x in parameters) or
            parameters[0] == parameters[1] or parameters[2] == parameters[3]):
        raise ValueError('four bounded integer endpoints in distinct pairs required')
    canonical = json.dumps(packet, sort_keys=True, separators=(',', ':'), allow_nan=False)
    if canonical != _precursor_json(tuple(parameters)):
        raise ValueError('complete canonical Theory313 thom service output required')
    if type(include_tables) is not bool:
        raise ValueError('literal table-inclusion boolean required')
    out = certificate(include_tables=include_tables)
    out.update({'parameters': list(parameters), 'mobius_inverse': list(packet['mobius_inverse']),
                'precursor_sort': 'NativeThomCapGraphSquare',
                'precursor_sha256': sha256(canonical.encode()).hexdigest(),
                'constructor_chain': 'literal graph -> integral Thom cap -> non-product derived-star ball'})
    return out


def certificate(include_tables=True):
    B = ball()
    dB = boundary(B)
    complex_ = all_faces(B)
    vertices = sorted({v for s in B for v in s})
    vertex_ids = {v: i for i, v in enumerate(vertices)}
    north = {s: c for s, c in sphere().items() if ZERO in s}
    coarse = product_chain(north, north)
    assert minimum_vertex_push(B) == coarse
    assert minimum_vertex_push(dB) == boundary(coarse)
    assert dB and not boundary(dB)
    assert all(all(any(x[f] != 0 for x in v) for f in (0, 1))
               for v in vertices), 'ball must miss deleted support'

    cap_checks = cocycle_checks = support_checks = 0
    cocycles = []
    face_rows = []
    for factor, pole in product((0, 1), (ZERO, INFINITY)):
        values = []
        for s in complex_:
            if len(s) == 3:
                value = transported_thom(s, factor, pole)
                if value:
                    values.append([[vertex_ids[v] for v in s], value])
            if len(s) == 4:
                assert sum((-1)**i * transported_thom(s[:i]+s[i+1:], factor, pole)
                           for i in range(4)) == 0
                cocycle_checks += 1
            single = {s: 1}
            capped = cap(single, factor, pole)
            assert boundary(capped) == cap(boundary(single), factor, pole)
            cap_checks += 1
            assert all(in_face(v, factor, pole) for t in capped for v in t)
            support_checks += 1
        face = cap(B, factor, pole)
        dface = boundary(face)
        assert dface == cap(dB, factor, pole)
        point = {(pole,): 1}
        whole_face = (product_chain(point, sphere()) if factor == 0 else
                      product_chain(sphere(), point))
        geometric_intersection = subdivide(whole_face, CORNER)
        assert face == geometric_intersection, 'cap must equal the literal oriented face disk'
        checks = admissibility(face, 2, ((factor, pole),))
        boundary_checks = admissibility(dface, 1, ((factor, pole),))
        assert all(row['passes'] for row in checks + boundary_checks)
        if pole == ZERO:
            assert face and dface, 'mixed comparison must be genuinely nonzero'
        else:
            assert not face and not dface
        cocycles.append({'factor': factor, 'pole': pole,
                         'nonzero_entries': sorted(values)})
        face_rows.append({'factor': factor, 'pole': pole,
                          'simplices': len(face), 'boundary_simplices': len(dface),
                          'sha256': digest(face), 'boundary_sha256': digest(dface),
                          'equals_oriented_geometric_intersection': True,
                          'admissibility': checks,
                          'boundary_admissibility': boundary_checks,
                          **({'chain': _encoded(face, vertex_ids),
                              'boundary': _encoded(dface, vertex_ids)}
                             if include_tables else {})})

    expected_corner = {((CORNER,),): 1}
    corner_rows = []
    for p, q in product((ZERO, INFINITY), repeat=2):
        zw = cap(cap(B, 0, p), 1, q)
        wz = cap(cap(B, 1, q), 0, p)
        expected = expected_corner if p == q == ZERO else {}
        assert zw == wz == expected
        corner_rows.append({'poles': [p, q], 'multiplicity': int(bool(expected)),
                            'orders_equal': True})

    state = {((0, 1), ()): B}
    mixed = faces(ordinary(state))
    assert mixed and mixed == ordinary(faces(state))
    assert not faces(faces(state))
    assert not total(total(state))
    wrong = total(total(state, False), False)
    assert wrong, 'unsigned totalization must be rejected'
    for key, chain in mixed.items():
        assert wrong[key] == {s: 2*c for s, c in chain.items()}
    adm = admissibility(B, 4)
    dadm = admissibility(dB, 3)
    assert all(row['passes'] for row in adm + dadm)

    # Strict interchange is NOT claimed on the entire subdivided complex.
    hostile = None
    for s in sorted(B):
        zw = cap(cap({s: 1}, 0, ZERO), 1, ZERO)
        wz = cap(cap({s: 1}, 1, ZERO), 0, ZERO)
        if zw != wz:
            hostile = {'simplex': _encoded({s: 1}, vertex_ids),
                       'forward': _encoded(zw, vertex_ids),
                       'backward': _encoded(wz, vertex_ids),
                       'boundary_admissibility': admissibility(boundary({s: 1}), 3)}
            assert any(not row['passes'] for row in hostile['boundary_admissibility'])
            break
    assert hostile is not None

    result = {
        'schema': 'Theory314NonProductIntegralThomBall-v1',
        'baseline_commit': '1e1f4b9be4e50ef5af3a9d0f988155d41af599a4',
        'status': 'constructed', 'coefficients': 'Z',
        'authority': 'receiver-local geometric proof and exhaustive finite integer checks; no formal kernel claim',
        'output_sort': 'NativeNonProductAdmissibleThomBall',
        'automatic_promotions': 0,
        'carrier': 'closed derived star of (north,north) in sd of the literal313 graph',
        'ambient': 'barycentric subdivision of the actual ordered K^4 ambient triangulation',
        'order': 'reverse inclusion on barycentric flags',
        'transport': 'minimum original vertex; T314 = r^* T313',
        'chain_sha256': digest(B), 'boundary_sha256': digest(dB),
        'top_simplices': len(B), 'boundary_simplices': len(dB),
        'f_vector': [sum(len(s) == k+1 for s in complex_) for k in range(5)],
        'ordinary_boundary_nonzero': True,
        'deleted_support_disjoint': True,
        'coarse_pushforward': 'product of the two closed north hemispheres',
        'coarse_pushforward_sha256': digest(coarse),
        'admissibility': adm, 'boundary_admissibility': dadm,
        'faces': face_rows, 'corners': corner_rows,
        'cap_boundary_checks': cap_checks, 'cocycle_checks': cocycle_checks,
        'cap_support_checks': support_checks,
        'mixed_nonzero': _state_receipt(mixed),
        'wrong_unsigned_totalization': _state_receipt(wrong),
        'total_square_zero': True,
        'totalization': 'p=2-n; D=face+(-1)^p*ordinary_boundary',
        'nonproduct_separator': {
            'inside': [['3/5', '3/10'], ['3/10', '3/5']],
            'outside_recombined': ['3/5', '3/5'],
            'membership': '1-max(s,t) >= max(min(s,t),abs(s-t))'},
        'hostile_single_simplex': hostile,
        'commutation_scope': 'Z span of B, its ordinary boundary, cap faces, their boundaries and corner',
        'arbitrary_simplicial_caps_commute': False,
        'native_chow_return': False,
        'general_subdivision_choice_independence': False,
        'source_theorem_used_for_integral_interchange': False,
    }
    if include_tables:
        result['vertices'] = vertices
        result['chain'] = _encoded(B, vertex_ids)
        result['boundary'] = _encoded(dB, vertex_ids)
        result['transported_cocycle_tables'] = cocycles
    return result


if __name__ == '__main__':
    print(json.dumps(certificate(), sort_keys=True, indent=2))
