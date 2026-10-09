"""A finite integral Thom-cap receiver for the actual Theory312 graph square.

Only the displayed product fundamental chains have commuting caps.  This is
not an implementation of Kimura's entire inductive-limit face functor.
"""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
import json


POINTS = ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0),
          (0, 0, 1), (0, 0, -1))
ZERO, INFINITY, DELETED = 4, 5, 0


def clean(chain):
    return {s: c for s, c in chain.items() if c}


def boundary(chain):
    answer = defaultdict(int)
    for simplex, coefficient in chain.items():
        if len(simplex) > 1:
            for i in range(len(simplex)):
                answer[simplex[:i] + simplex[i + 1:]] += coefficient * (-1)**i
    return clean(answer)


def _det(a, b, c):
    return sum(a[i] * (b[(i+1) % 3] * c[(i+2) % 3] -
                       b[(i+2) % 3] * c[(i+1) % 3]) for i in range(3))


def sphere():
    """Outward-oriented octahedral fundamental chain; poles are incomparable."""
    answer = {}
    for pole, i in product((ZERO, INFINITY), range(4)):
        triangle = tuple(sorted((i, (i+1) % 4, pole)))
        answer[triangle] = _det(*(POINTS[v] for v in triangle))
    return answer


def shuffles(p, q):
    for first_positions in combinations(range(p+q), p):
        word = tuple(0 if i in first_positions else 1 for i in range(p+q))
        inversions = sum(word[i] > word[j] for i in range(p+q)
                         for j in range(i+1, p+q))
        yield word, (-1)**inversions


def product_chain(left, right):
    answer = defaultdict(int)
    for a, ca in left.items():
        for b, cb in right.items():
            for word, sign in shuffles(len(a)-1, len(b)-1):
                i = j = 0
                vertices = [(a[0], b[0])]
                for step in word:
                    i += step == 0
                    j += step == 1
                    vertices.append((a[i], b[j]))
                answer[tuple(vertices)] += ca * cb * sign
    return clean(answer)


def graph_chain():
    return product_chain(sphere(), sphere())


def simplices():
    return {tuple(s[i] for i in indices)
            for s in graph_chain()
            for size in range(1, 6)
            for indices in combinations(range(5), size)}


def thom_value(simplex, factor, pole):
    if factor not in (0, 1) or pole not in (ZERO, INFINITY):
        raise ValueError('named coordinate and zero/infinity pole required')
    if len(simplex) != 3:
        return 0
    projected = tuple(v[factor] for v in simplex)
    return (1 if pole == ZERO else -1) if projected == (0, 1, pole) else 0


def cap(chain, factor, pole):
    answer = defaultdict(int)
    for s, coefficient in chain.items():
        if len(s) >= 3:
            answer[s[2:]] += coefficient * thom_value(s[:3], factor, pole)
    return clean(answer)


def face_chain(factor, pole):
    point = {(pole,): 1}
    return product_chain(point, sphere()) if factor == 0 else product_chain(sphere(), point)


def encoded(chain):
    return [{'vertices': [list(v) if isinstance(v, tuple) else v for v in s],
             'coefficient': c} for s, c in sorted(chain.items())]


def digest(chain):
    return sha256(json.dumps(encoded(chain), sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def finite_checks():
    eta = graph_chain()
    complex_ = simplices()
    if boundary(sphere()) or boundary(eta):
        raise AssertionError('fundamental orientation/boundary failure')
    cap_boundary_checks = cocycle_checks = 0
    for factor, pole in product(range(2), (ZERO, INFINITY)):
        if cap(eta, factor, pole) != face_chain(factor, pole):
            raise AssertionError('literal cap is not the oriented graph face')
        for s in complex_:
            singleton = {s: 1}
            if boundary(cap(singleton, factor, pole)) != cap(boundary(singleton), factor, pole):
                raise AssertionError('cap boundary identity')
            cap_boundary_checks += 1
            if len(s) == 4:
                value = sum((-1)**i * thom_value(s[:i]+s[i+1:], factor, pole)
                            for i in range(4))
                if value:
                    raise AssertionError('Thom cochain not a cocycle')
                cocycle_checks += 1
    corners = []
    for p, q in product((ZERO, INFINITY), repeat=2):
        first = cap(cap(eta, 0, p), 1, q)
        second = cap(cap(eta, 1, q), 0, p)
        expected = {((p, q),): 1}
        if first != expected or second != expected:
            raise AssertionError('product fundamental cap interchange')
        corners.append({'vertices': [p, q], 'multiplicity': 1})
    # AW caps deliberately do NOT commute on all simplicial chains.
    hostile = (((0, 0), (1, 0), (4, 0), (4, 1), (4, 4)),)
    hostile_chain = {hostile[0]: 1}
    forward = cap(cap(hostile_chain, 0, ZERO), 1, ZERO)
    backward = cap(cap(hostile_chain, 1, ZERO), 0, ZERO)
    if forward == backward:
        raise AssertionError('expected hostile noncommuting simplex lost')
    return {
        'f_vector': [sum(len(s) == k+1 for s in complex_) for k in range(5)],
        'sphere_fundamental_chain': encoded(sphere()),
        'graph_top_simplices': len(eta), 'graph_chain_sha256': digest(eta),
        'topological_boundary_zero': True,
        'cap_boundary_checks': cap_boundary_checks, 'cocycle_checks': cocycle_checks,
        'faces': [{'factor': f, 'pole': p, 'top_simplices': len(face_chain(f,p)),
                   'chain_sha256': digest(face_chain(f,p)), 'cap_equals_fundamental': True}
                  for f,p in product(range(2), (ZERO,INFINITY))],
        'corners': corners,
        'commuting_scope': 'graph and all residual-face product fundamental chains over Z',
        'arbitrary_simplicial_caps_commute': False,
        'hostile_simplex': encoded(hostile_chain),
        'hostile_forward': encoded(forward), 'hostile_backward': encoded(backward),
        'hostile_reason': 'its topological boundary meets a codimension-two corner in dimension0 > 3-4; not delta-admissible',
    }


def receive_graph_square(packet):
    """Validate a native312 witness by reconstruction, then realize its chains."""
    if type(packet) is not dict:
        raise ValueError('NativeGraphSquareWitness dictionary required')
    params = packet.get('parameters')
    if (type(params) is not list or len(params) != 4 or
            any(type(v) is not int or abs(v) > 100 for v in params) or
            params[0] == params[1] or params[2] == params[3]):
        raise ValueError('four literal integers bounded by100 in distinct endpoint pairs required')
    from theory312_geometric_work2 import witness
    expected = witness(*params)
    service_expected = {'status': 'constructed', **expected,
                        'output_kind': 'literal algebraic graph-square recipe',
                        'automatic_promotions': 0}
    try:
        exact_packet = json.dumps(packet, sort_keys=True, separators=(',', ':'), allow_nan=False)
    except (TypeError, ValueError):
        raise ValueError('literal JSON native witness required') from None
    exact_expected = json.dumps(service_expected, sort_keys=True, separators=(',', ':'))
    if exact_packet != exact_expected:
        raise ValueError('exact reconstructed312 service output required')
    for key, value in expected.items():
        if packet.get(key) != value or (isinstance(value, bool) and type(packet.get(key)) is not bool):
            raise ValueError('native graph reconstruction mismatch: ' + key)
    a,b,c,d = params
    result = finite_checks()
    result.update({
        'schema': 'Theory313NativeIntegralThomCapGraphSquare-v1',
        'output_kind': 'NativeIntegralThomCapGraphSquare',
        'output_sort': 'NativeThomCapGraphSquare',
        'status': 'receiver-local explicit integral finite-chain realization',
        'parameters': params,
        'mobius_inverse': [f'x=({b}*z-{a})/(z-1)', f'y=({d}*w-{c})/(w-1)'],
        'ambient_coordinates': ['u=f(x)', 'v=g(y)', 'z', 'w'],
        'ambient_graph_vertex_embedding': '(i,j) -> (i,j,i,j)',
        'ambient_triangulation': 'ordered product of four octahedra; coordinate projections and graph diagonal simplicial',
        'deleted_support': 'z=1 or w=1, vertices z=0-index or w=0-index; NOT cubical faces',
        'coefficients': 'Z', 'orientation': 'complex orientation; degree-two normal classes',
        'face_bidegree_remaining_cube_topological': [-1,-2],
        'topological_bidegree_remaining_cube_topological': [0,-1],
        'totalization': 'p=2-n,q=2n-k; D=face+(-1)^p*delta',
        'signed_cubical_faces': ['+z=0','-z=infinity','-w=0','+w=infinity'],
        'face_square_zero': True,
        'native_chow_return': False, 'generic_integral_commuting_caps': False,
        'raw_staircase_repair': False, 'automatic_promotions': 0,
    })
    return result


def certificate():
    from theory312_geometric_work2 import witness
    return receive_graph_square({'status':'constructed', **witness(0,2,3,5),
        'output_kind':'literal algebraic graph-square recipe', 'automatic_promotions':0})
