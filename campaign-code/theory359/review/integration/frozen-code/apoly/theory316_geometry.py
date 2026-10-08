"""Three terminal-cochain faces on a relative simplex; separate graph product.

The simplex faces are nested full subcomplexes, not transverse divisors or
claimed Thom classes. This is a different receiver from Theory315's 4-ball.
"""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
import json

from theory313_geometry import ZERO, INFINITY, boundary, clean, sphere
from theory315_geometry import algebraic_local_comparison, cup_one

VERTICES = tuple(range(7))
EDGES = ((0, 3), (3, 4), (4, 5))
THRESHOLDS = (3, 4, 5)
ADDRESSES = tuple(s for n in range(4) for s in combinations(range(3), n))
FACES = frozenset(s for n in range(1, 8) for s in combinations(VERTICES, n))
HOSTILE = (0, 1, 3, 4, 5, 6)


def coboundary(cochain, simplex):
    return sum((-1)**i*cochain(simplex[:i]+simplex[i+1:])
               for i in range(len(simplex)))


def alpha(axis, simplex):
    return coboundary(lambda edge: int(edge == EDGES[axis]), simplex)


def pair_cochain(i, j, simplex):
    return cup_one(lambda s: alpha(i, s), lambda s: alpha(j, s), simplex)


def triple_defect(simplex):
    """R=a0 H12-a1 H02+a2 H01-H01 a2+H02 a1-H12 a0."""
    a, b = simplex[:3], simplex[2:]
    c, d = simplex[:4], simplex[3:]
    return (alpha(0, a)*pair_cochain(1, 2, b)
            - alpha(1, a)*pair_cochain(0, 2, b)
            + alpha(2, a)*pair_cochain(0, 1, b)
            - pair_cochain(0, 1, c)*alpha(2, d)
            + pair_cochain(0, 2, c)*alpha(1, d)
            - pair_cochain(1, 2, c)*alpha(0, d))


def triple_primitive(simplex):
    """Native cone primitive K=sR, so dK=R on the full ordered simplex."""
    return 0 if 0 in simplex else triple_defect((0,)+simplex)


def cap(chain, cochain, degree):
    out = defaultdict(int)
    for s, c in chain.items():
        if len(s) > degree:
            out[s[degree:]] += c*cochain(s[:degree+1])
    return clean(out)


def _literal(value):
    if type(value) in (str, int, type(None)):
        return True
    if type(value) is list:
        return all(_literal(x) for x in value)
    if type(value) is dict:
        return all(type(k) is str and _literal(v) for k, v in value.items())
    return False


class ThreeFaceComplex:
    def __init__(self, relative='lower-facet'):
        if type(relative) is not str or relative not in ('lower-facet', 'empty'):
            raise ValueError('literal lower-facet or empty subcomplex required')
        self.relative = relative
        self.strata = {fixed: frozenset(s for s in FACES
                         if all(v >= THRESHOLDS[i] for v in s for i in fixed))
                       for fixed in ADDRESSES}

    def in_relative(self, simplex):
        return self.relative == 'lower-facet' and 6 not in simplex

    def validate(self, state):
        if type(state) is not dict:
            raise ValueError('literal state dictionary required')
        for fixed, chain in state.items():
            if (type(fixed) is not tuple or any(type(i) is not int for i in fixed)
                    or fixed not in self.strata or type(chain) is not dict):
                raise ValueError('canonical three-face address required')
            for s, c in chain.items():
                if (type(s) is not tuple or any(type(v) is not int for v in s)
                        or s not in self.strata[fixed] or type(c) is not int or not c):
                    raise ValueError('integral chain on the actual ordered stratum required')

    def project(self, state):
        return {fixed: out for fixed, chain in state.items()
                if (out := {s: c for s, c in chain.items()
                            if c and not self.in_relative(s)})}

    def differential(self, state, order=3, validate=True):
        if type(order) is not int or order not in (1, 2, 3):
            raise ValueError('literal correction order 1, 2 or 3 required')
        if validate:
            self.validate(state)
        out = defaultdict(lambda: defaultdict(int))

        def accumulate(fixed, chain, sign):
            for s, c in chain.items():
                out[fixed][s] += sign*c

        for fixed, chain in self.project(state).items():
            p = len(fixed)
            remaining = tuple(i for i in range(3) if i not in fixed)
            accumulate(fixed, boundary(chain), (-1)**p)
            for r, i in enumerate(remaining):
                target = tuple(sorted(fixed+(i,)))
                accumulate(target, cap(chain, lambda s: alpha(i, s), 2), (-1)**r)
            if order >= 2:
                for r, s in combinations(range(len(remaining)), 2):
                    i, j = remaining[r], remaining[s]
                    target = tuple(sorted(fixed+(i, j)))
                    accumulate(target, cap(chain, lambda t: pair_cochain(i, j, t), 3),
                               (-1)**(p+r+s))
            if order == 3 and not fixed:
                accumulate((0, 1, 2), cap(chain, triple_primitive, 4), -1)
        return self.project(out)

    @staticmethod
    def encode(state):
        return [{'fixed': list(fixed), 'chain': [[list(s), c] for s, c in sorted(chain.items())]}
                for fixed, chain in sorted(state.items())]

    def decode(self, rows):
        if type(rows) is not list or len(rows) > 254:
            raise ValueError('bounded literal chain rows required')
        chain = {}
        for row in rows:
            if (type(row) is not list or len(row) != 2 or type(row[0]) is not list
                    or type(row[1]) is not int or abs(row[1]).bit_length() > 256):
                raise ValueError('literal [vertex-list, integer] row required')
            s = tuple(row[0])
            if any(type(v) is not int for v in s) or s in chain:
                raise ValueError('collected literal ordered simplex rows required')
            chain[s] = row[1]
        self.validate({(): chain})
        return chain


def algebraic_boundary(word):
    out = {}
    remaining = [i for i in range(3) if word[i] == 'W']
    for r, i in enumerate(remaining):
        for point, sign in (('A', 1), ('B', -1)):
            target = word[:i]+(point,)+word[i+1:]
            out[target] = (-1)**r*sign
    return out


def graph_image(word):
    """Tensor cellular carrier, not an identification with the simplex chart."""
    factors = [sphere() if w == 'W' else {((ZERO if w == 'A' else INFINITY),): 1}
               for w in word]
    sign = (-1)**sum(i for i, w in enumerate(word) if w != 'W')
    return {(word, tuple(s for s, c in terms)): sign*_product(c for s, c in terms)
            for terms in product(*(tuple(f.items()) for f in factors))}


def _product(numbers):
    result = 1
    for number in numbers:
        result *= number
    return result


def tensor_betti_differential(chain):
    out = defaultdict(int)
    for (word, cells), coefficient in chain.items():
        prefix_degree = 0
        for i, (w, simplex) in enumerate(zip(word, cells)):
            fixed = int(w != 'W')
            for s, c in boundary({simplex: 1}).items():
                target = cells[:i]+(s,)+cells[i+1:]
                out[word, target] += coefficient*c*(-1)**(prefix_degree+fixed)
            if w == 'W' and len(simplex) == 3:
                for pole, point, sign in ((ZERO, 'A', 1), (INFINITY, 'B', -1)):
                    if simplex == (0, 1, pole):
                        # T_infinity=-1 and cubical face difference=-1 cancel.
                        thom = 1 if pole == ZERO else -1
                        target_word = word[:i]+(point,)+word[i+1:]
                        target_cells = cells[:i]+((pole,),)+cells[i+1:]
                        out[target_word, target_cells] += coefficient*sign*thom*(-1)**prefix_degree
            prefix_degree += len(simplex)-1+fixed
    return clean(out)


def graph_product_comparison(parameters):
    if type(parameters) is not list or len(parameters) != 6:
        raise ValueError('six literal endpoints required')
    graphs = [algebraic_local_comparison(*parameters[2*i:2*i+2]) for i in range(3)]
    checks = 0
    for word in product(('W', 'A', 'B'), repeat=3):
        expected = defaultdict(int)
        for target, c in algebraic_boundary(word).items():
            for key, value in graph_image(target).items():
                expected[key] += c*value
        actual = tensor_betti_differential(graph_image(word))
        assert actual == clean(expected)
        assert not tensor_betti_differential(actual)
        checks += 1
    top = ('W',)*3
    return {'schema': 'Theory316GraphProductComparison-v1',
            'graphs': graphs, 'base': '(P1_x)^3 over C',
            'algebraic_domain': '27 actual external-product graph/point generators',
            'target': 'tensor cellular relative Betti/face complexes of three octahedral graph spheres',
            'relative_subset': 'union of factor deleted z=1 points times the other factors',
            'source_total_degree': '6 minus number of point factors; explicit unsigned regrading',
            'image_sign': '(-1)^(sum of fixed axis indices), axes numbered 0,1,2',
            'top_boundary': [[list(w), c] for w, c in sorted(algebraic_boundary(top).items())],
            'top_cell_count': len(graph_image(top)), 'chain_map_generator_checks': checks,
            'same_receiver_as_simplex_chart': False, 'arbitrary_PL_to_Chow_return': False}


def fixture():
    return {'schema': 'Theory316ThreeFaceInput-v1', 'model': 'ordered-simplex6-terminal-cochains',
            'coefficient': 'Z', 'relative_subcomplex': 'lower-facet',
            'graph_parameters': [0, 2, 3, 5, 7, 11], 'chain': {'kind': 'hostile-simplex'}}


def receive_packet(packet):
    if (type(packet) is not dict or not _literal(packet) or set(packet) != {
            'schema', 'model', 'coefficient', 'relative_subcomplex', 'graph_parameters', 'chain'}
            or packet['schema'] != 'Theory316ThreeFaceInput-v1'
            or packet['model'] != 'ordered-simplex6-terminal-cochains' or packet['coefficient'] != 'Z'):
        raise ValueError('exact literal three-face native input required')
    module = ThreeFaceComplex(packet['relative_subcomplex'])
    graphs = graph_product_comparison(packet['graph_parameters'])
    spec = packet['chain']
    if type(spec) is not dict:
        raise ValueError('literal chain specification required')
    if set(spec) == {'kind'} and spec['kind'] in ('hostile-simplex', 'top-simplex'):
        chain = {HOSTILE if spec['kind'] == 'hostile-simplex' else VERTICES: 1}
    elif set(spec) == {'kind', 'terms'} and spec['kind'] == 'explicit':
        chain = module.decode(spec['terms'])
    else:
        raise ValueError('named or explicit chain required')
    state = {(): chain}
    d = module.differential(state)
    pair_square = module.differential(module.differential(state, order=2), order=2)
    assert not module.differential(d)
    return {'schema': 'Theory316ThreeFaceCertificate-v1', 'status': 'constructed',
            'input_sort': 'NativeThreeFaceChainInput', 'output_sort': 'NativeThreeFaceCoherentComplex',
            'model': packet['model'], 'coefficient': 'Z', 'relative_subcomplex': module.relative,
            'input_sha256': sha256(json.dumps(packet, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
            'chain': module.encode(module.project(state)), 'differential': module.encode(d),
            'two_homotopy_only_square': module.encode(pair_square), 'corrected_square': [],
            'triple_cap': module.encode(module.project({(0, 1, 2): cap(chain, triple_primitive, 4)})),
            'triple_cap_of_boundary': module.encode(module.project({(0, 1, 2): cap(boundary(chain), triple_primitive, 4)})),
            'graph_product': graphs, 'old_four_ball_identified': False,
            'geometric_Thom_class_claimed': False, 'automatic_promotions': 0}


def certificate():
    counts = {'closed_cochain_checks': 0, 'pair_coboundary_checks': 0,
              'triple_closedness_checks': 0, 'primitive_coboundary_checks': 0,
              'terminal_support_checks': 0, 'absolute_total_square_checks': 0,
              'relative_total_square_checks': 0, 'relative_preservation_checks': 0}
    for i in range(3):
        for s in combinations(VERTICES, 4):
            assert coboundary(lambda t: alpha(i, t), s) == 0
            counts['closed_cochain_checks'] += 1
    for i, j in combinations(range(3), 2):
        for s in combinations(VERTICES, 5):
            assert coboundary(lambda t: pair_cochain(i, j, t), s) == (
                alpha(i, s[:3])*alpha(j, s[2:])-alpha(j, s[:3])*alpha(i, s[2:]))
            counts['pair_coboundary_checks'] += 1
    assert coboundary(triple_defect, VERTICES) == 0
    counts['triple_closedness_checks'] += 1
    for s in combinations(VERTICES, 6):
        assert coboundary(triple_primitive, s) == triple_defect(s)
        counts['primitive_coboundary_checks'] += 1
    absolute, relative = ThreeFaceComplex('empty'), ThreeFaceComplex()
    for fixed, simplices in absolute.strata.items():
        for s in sorted(simplices):
            state = {fixed: {s: 1}}
            d = absolute.differential(state)
            absolute.validate(d)
            assert not absolute.differential(d)
            counts['absolute_total_square_checks'] += 1
            counts['terminal_support_checks'] += 1
            if relative.in_relative(s):
                for order in (1, 2, 3):
                    assert all(relative.in_relative(t) for ch in absolute.differential(state, order).values() for t in ch)
                    counts['relative_preservation_checks'] += 1
            else:
                assert not relative.differential(relative.differential(state))
                counts['relative_total_square_checks'] += 1
    receipt = receive_packet(fixture())
    assert receipt['two_homotopy_only_square'] == [{'fixed': [0, 1, 2], 'chain': [[[6], -1]]}]
    return {'schema': 'Theory316Geometry-v1', 'baseline_commit': '09d57415f6b1b75cc084197b85fd40bf785db37b',
            'vertices': list(VERTICES), 'edge_cochains': [list(e) for e in EDGES],
            'terminal_thresholds': list(THRESHOLDS), 'relative_facet': list(range(6)),
            'checks': counts, 'fixture': fixture(), 'hostile_receipt': receipt,
            'nonzero_triple_defect': [[list(s), triple_defect(s)] for s in combinations(VERTICES, 6) if triple_defect(s)],
            'nonzero_triple_primitive': [[list(s), triple_primitive(s)] for s in combinations(VERTICES, 5) if triple_primitive(s)],
            'differential': 'delta+f+g-k; delta=(-1)^p boundary; g_pair=(-1)^(p+r+s) H; k=K cap',
            'scope': 'full relative integral chains on a named terminal-cochain simplex chart; separate external-product graph comparison',
            'residuals': ['same-object transverse Thom realization', 'functorial subdivision comparison', 'global cohomology identification', 'four-and-higher-face coherence', 'arbitrary algebraic return'],
            'automatic_promotions': 0}


if __name__ == '__main__':
    print(json.dumps(certificate(), indent=2, sort_keys=True))
