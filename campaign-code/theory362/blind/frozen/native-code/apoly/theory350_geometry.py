"""Actual finite Segre maps and integral singular-chain degree corrections.

Every simplex is an actual map: interpolate u, exponent and phase in each
factor, form [(1-u)^exponent:u^exponent exp(2*pi*i*phase)], then apply Segre.
Equal-map cancellation uses constant factors and integer phase shifts only.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from math import gcd
from pathlib import Path
import json

import theory349_geometry as old

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = 'Theory350ComposableQuadricInput-v1'
INPUT_SORT = 'Theory350ComposableQuadricInput'
OUTPUT_SORT = 'Theory350ComposableQuadricConstruction'
MODES = ('finite-power-map', 'integral-class-transport',
         'literal-image-relation', 'composition-coherence')
MAX_INPUT_POWER = 8


def _powers(powers, maximum=MAX_INPUT_POWER):
    if (type(powers) is not list or len(powers) != 2 or
            any(type(k) is not int or not 1 <= k <= maximum for k in powers)):
        raise ValueError('two positive exact integer powers within the receiver bound')
    return tuple(powers)


def matrix(x):
    return ((x[0], x[2]+x[3]), (x[3]-x[2], x[1]))


def power_point(x, powers, chart=None):
    m, n = _powers(list(powers), MAX_INPUT_POWER**2)
    if len(x) != 4 or not any(x) or old.fixed_quadric(x):
        raise ValueError('nonzero actual point on the fixed quadric')
    mat = matrix(x)
    if chart is None:
        chart = next((i, j) for i in range(2) for j in range(2) if mat[i][j])
    if chart not in ((0, 0), (0, 1), (1, 0), (1, 1)) or not mat[chart[0]][chart[1]]:
        raise ValueError('the chosen inverse-Segre matrix entry must be nonzero')
    i, j = chart
    a, b = mat[0][j], mat[1][j]
    c, d = mat[i][0], mat[i][1]
    return old.segre(a**m, b**m, c**n, d**n)


def normalization_point(a, b, reduced_powers):
    r, s = _powers(list(reduced_powers), MAX_INPUT_POWER**2)
    if not (a or b): raise ValueError('actual nonzero projective parameter')
    return old.segre(a**r, b**r, b**s, a**s)


def actual_map(powers):
    m, n = _powers(list(powers), MAX_INPUT_POWER**2)
    names = (('x0', 'x2+x3'), ('x3-x2', 'x1'))
    charts = []
    for i in range(2):
        for j in range(2):
            a, b = names[0][j], names[1][j]
            c, d = names[i]
            charts.append({'guard': names[i][j]+' != 0', 'matrix_entry': [i, j],
                           'first_factor': [f'({a})^{m}', f'({b})^{m}'],
                           'second_factor': [f'({c})^{n}', f'({d})^{n}'],
                           'target_coordinates': [f'2*({a})^{m}*({c})^{n}',
                               f'2*({b})^{m}*({d})^{n}',
                               f'({a})^{m}*({d})^{n}-({b})^{m}*({c})^{n}',
                               f'({a})^{m}*({d})^{n}+({b})^{m}*({c})^{n}'],
                           'coordinate_degree_on_chart': m+n})
    return {'receiver': 'Q: x0*x1+x2^2-x3^2=0 over Q embedded in C',
            'map_in_product': f'([a:b],[c:d]) -> ([a^{m}:b^{m}],[c^{n}:d^{n}])',
            'projective_charts': charts,
            'chart_gluing': 'changing inverse chart rescales each nonzero projective factor separately',
            'global_homogeneous_tuple_guard': 'unequal powers have polarization O(m,n); the four local tuples are not one basepoint-free ambient tuple',
            'proper': True, 'finite_flat_degree': m*n,
            'finite_flat_basis': [f'z^{i}*w^{j}' for i in range(m) for j in range(n)],
            'affine_ring_map': f'Z -> z^{m}, W -> w^{n}; reciprocal charts give the same free-basis proof',
            'ramification_divisor': {'first_zero_and_infinity_coefficient': m-1,
                                     'second_zero_and_infinity_coefficient': n-1,
                                     'class_L1_L2': [2*(n-1), 2*(m-1)]},
            'discriminant_pushforward_divisor': {'first_zero_and_infinity_coefficient': n*(m-1),
                                                'second_zero_and_infinity_coefficient': m*(n-1),
                                                'class_L1_L2': [2*m*(n-1), 2*n*(m-1)]},
            'branch_guard': 'reduced branch support is not the ramification or discriminant divisor; characteristic zero is retained'}


def class_transport(powers, coordinates):
    m, n = _powers(list(powers), MAX_INPUT_POWER**2)
    if type(coordinates) is not list or len(coordinates) != 2 or any(type(v) is not str for v in coordinates):
        raise ValueError('two exact rational strings in the complete ruling basis')
    try: a, b = (Q(v) for v in coordinates)
    except (ValueError, ZeroDivisionError): raise ValueError('exact rational coordinates')
    if any(max(abs(v.numerator).bit_length(), v.denominator.bit_length()) > 128 for v in (a, b)):
        raise ValueError('bounded exact supplied coefficients')
    return {'full_integral_basis': ['L1: first factor varies', 'L2: second factor varies'],
            'intersection_Gram': [[0, 1], [1, 0]],
            'pushforward_matrix': [[m, 0], [0, n]],
            'flat_pullback_divisor_matrix': [[n, 0], [0, m]],
            'pushforward_target': [str(m*a), str(n*b)],
            'pullback_target': [str(n*a), str(m*b)],
            'degree': m*n,
            'projection_formula_matrix': [[0, m], [n, 0]],
            'pullback_Gram': [[0, m*n], [m*n, 0]],
            'variance_guard': 'homological pushforward and flat pullback of divisors are different matrices',
            'integral': a.denominator == b.denominator == 1,
            'native_realization': 'actual proper map, complete integral Segre cellular comparison and actual flat pullback divisors'}


def image_curve(powers):
    m, n = _powers(list(powers), MAX_INPUT_POWER**2)
    g = gcd(m, n); r, s = m//g, n//g
    names = (('x0', 'x2+x3'), ('x3-x2', 'x1'))
    equations = []
    for i in range(2):
        for j in range(2):
            a, b = names[0][j], names[1][j]
            c, d = names[i]
            equations.append(f'({b})^{s}*({d})^{r}-({a})^{s}*({c})^{r}')
    return {'gcd_cover_multiplicity': g, 'reduced_powers': [r, s],
            'normalization': f'[a:b] -> S([a^{r}:b^{r}],[b^{s}:a^{s}])',
            'normalization_coordinates': [f'2*a^{r}*b^{s}', f'2*b^{r}*a^{s}',
                                          f'a^{r+s}-b^{r+s}', f'a^{r+s}+b^{r+s}'],
            'product_image_equation': f'b^{s}*d^{r}-a^{s}*c^{r}=0',
            'product_bidegree': [s, r],
            'homogeneous_quadric_ideal_generators': ['x0*x1+x2^2-x3^2']+equations,
            'projective_ideal_convention': 'saturate by (x0,x1,x2,x3); on each nonzero matrix-entry chart the corresponding equation is a unit times the irreducible product equation',
            'irreducibility': 'coprime torus exponents give a prime binomial; closure contains no boundary component',
            'normalization_proof': 'finite birational proper map from smooth P1; Bezout recovers the torus parameter from z^r and z^-s',
            'endpoint_local_parameterizations': [f'(z,v)=(t^{r},t^{s})',
                                                 f'(z_inverse,w)=(t^{r},t^{s})'],
            'endpoint_singularities': ('two cuspidal branches; normalization is not an embedding'
                                       if min(r, s) > 1 else 'both endpoints are smooth'),
            'torus_smooth': True,
            'curve_class': [r, s], 'parameterized_pushforward_class': [m, n],
            'cycle_pushforward': f'f_*[C] = {g}*[D_{{{r},{s}}}]',
            'multiplicity_guard': 'the reduced image class differs from the parameterized pushforward when gcd(m,n)>1'}


def principal_image_relation(powers):
    """Actual degree-zero homogeneous rational functions and exact divisors."""
    m, n = _powers(list(powers), MAX_INPUT_POWER**2)
    g = gcd(m, n); r, s = m//g, n//g
    names = (('x0', 'x2+x3'), ('x3-x2', 'x1'))
    charts = []
    for i in range(2):
        for j in range(2):
            a, b = names[0][j], names[1][j]
            c, d = names[i]
            charts.append({'inverse_chart_guard': names[i][j]+' != 0',
                           'numerator': f'({b})^{s}*({d})^{r}-({a})^{s}*({c})^{r}',
                           'denominator': f'({b})^{s}*({d})^{r}',
                           'homogeneous_numerator_denominator_degree': r+s,
                           'regular_open_guard': f'({b})*({d}) != 0'})
    return {'product_rational_function': f'(b^{s}*d^{r}-a^{s}*c^{r})/(b^{s}*d^{r})',
            'homogeneous_quadric_ratio_charts': charts,
            'nonzero_function': True,
            'reduced_divisor': [{'cycle': 'D', 'coefficient': 1},
                                {'cycle': 'L1:d=0', 'coefficient': -r},
                                {'cycle': 'L2:b=0', 'coefficient': -s}],
            'multiplicity_retaining_function_power': g,
            'powered_divisor': [{'cycle': 'D', 'coefficient': g},
                                {'cycle': 'L1:d=0', 'coefficient': -m},
                                {'cycle': 'L2:b=0', 'coefficient': -n}],
            'actual_Chow_relation': 'principal divisor of the emitted nonzero rational function',
            'separate_receivers': 'the rational function proves rational equivalence; the singular 3-chain proves its topological cycle relation'}


def rational_relation_value(x, powers, chart=None):
    m, n = _powers(list(powers), MAX_INPUT_POWER**2)
    divisor = gcd(m, n); r, s = m//divisor, n//divisor
    if len(x) != 4 or not any(x) or old.fixed_quadric(x):
        raise ValueError('actual nonzero point of Q')
    mat = matrix(x)
    if chart is None:
        chart = next((i, j) for i in range(2) for j in range(2) if mat[i][j])
    if chart not in ((0, 0), (0, 1), (1, 0), (1, 1)) or not mat[chart[0]][chart[1]]:
        raise ValueError('nonzero inverse matrix-entry chart')
    i, j = chart
    a, b = mat[0][j], mat[1][j]; c, d = mat[i]
    denominator = b**s*d**r
    if not denominator: raise ValueError('rational function is not regular at its named pole divisor')
    return Q(denominator-a**s*c**r, denominator)


# A simplex carries the actual two factor maps, specified by affine functions
# u(lambda), e(lambda), phase(lambda). Each e is strictly positive and every
# u lies in [0,1]. Projective pairs are [(1-u)^e:u^e exp(2*pi*i*phase)].
def _simplex(coefficient, first, second):
    return (coefficient, (tuple(tuple(Q(x) for x in v) for v in first),
                          tuple(tuple(Q(x) for x in v) for v in second)))


def _factor_key(vertices):
    if all(v[0] == 0 for v in vertices): return ('constant', 0)
    if all(v[0] == 1 for v in vertices): return ('constant', 1)
    shift = vertices[0][2].numerator // vertices[0][2].denominator
    return ('radial', tuple(v[0] for v in vertices), tuple(v[1] for v in vertices),
            tuple(v[2]-shift for v in vertices))


def map_key(simplex):
    return (len(simplex[0])-1, _factor_key(simplex[0]), _factor_key(simplex[1]))


def boundary(chain):
    out = defaultdict(int)
    for c, factors in chain:
        for k in range(len(factors[0])):
            face = tuple(vs[:k]+vs[k+1:] for vs in factors)
            out[map_key(face)] += c*(-1)**k
    return {key: c for key, c in out.items() if c}


def chain_dictionary(chain):
    out = defaultdict(int)
    for c, simplex in chain: out[map_key(simplex)] += c
    return {key: c for key, c in out.items() if c}


def _sphere_map(vertices, winding, exponent, axis=None, reduced=None):
    """For line axes use old orientations; for a conic use its normalization."""
    first, second = [], []
    for vertex in vertices:
        u, theta = vertex[:2]
        e = exponent(vertex)
        if reduced is not None:
            r, s = reduced
            first.append((1-u, r*e, r*winding*theta))
            second.append((u, s*e, -s*winding*theta))
        elif axis == 0:
            first.append((u, e, winding*theta)); second.append((0, 1, 0))
        elif axis == 1:
            first.append((0, 1, 0)); second.append((u, e, -winding*theta))
        else: raise ValueError('actual line axis or conic normalization')
    return first, second


SQUARE = ((-1, ((Q(0), Q(0)), (Q(0), Q(1)), (Q(1), Q(1)))),
          (1, ((Q(0), Q(0)), (Q(1), Q(0)), (Q(1), Q(1)))))


def _canonical_domain_cycle():
    return SQUARE+((1, ((Q(0), Q(0)),)*3), (-1, ((Q(1), Q(0)),)*3))


def canonical_cycle(axis=None, reduced=None, winding=1, radial_power=1):
    sign = 1 if axis == 0 else -1
    return tuple(_simplex(sign*c, *_sphere_map(vs, winding, lambda _: radial_power, axis, reduced))
                 for c, vs in _canonical_domain_cycle())


def _domain_boundary(chain):
    out = defaultdict(int)
    for c, vs in chain:
        for i in range(len(vs)): out[vs[:i]+vs[i+1:]] += c*(-1)**i
    return {vs: c for vs, c in out.items() if c}


def _cone(apex, chain):
    return tuple((c, (apex,)+vs) for c, vs in chain)


def angular_subdivision_domain(k):
    strips = []
    for j in range(k):
        a, b = Q(j, k), Q(j+1, k)
        strips.extend(((-1, ((Q(0), a), (Q(0), b), (Q(1), b))),
                       (1, ((Q(0), a), (Q(1), a), (Q(1), b)))))
    difference = list(SQUARE)+[(-c, vs) for c, vs in strips]
    for u, sign in ((Q(0), 1), (Q(1), -1)):
        edge_difference = [(1, ((u, Q(0)), (u, Q(1))))]
        edge_difference.extend((-1, ((u, Q(j, k)), (u, Q(j+1, k)))) for j in range(k))
        assert not _domain_boundary(edge_difference)
        difference.extend((sign*c, vs) for c, vs in _cone((u, Q(0)), edge_difference))
    assert not _domain_boundary(difference)
    filler = _cone((Q(0), Q(0)), difference)
    assert _domain_boundary(filler) == {vs: c for vs, c in _domain_collect(difference).items()}
    return filler


def _domain_collect(chain):
    out = defaultdict(int)
    for c, vs in chain: out[vs] += c
    return {vs: c for vs, c in out.items() if c}


def degree_correction(k, axis=None, reduced=None):
    """Literal boundary p_k(K)-k*K, followed by a line or normalization map."""
    if type(k) is not int or not 1 <= k <= MAX_INPUT_POWER**2:
        raise ValueError('positive bounded cover degree')
    if k == 1: return ()
    sign = 1 if axis == 0 else -1
    chain = []
    # Standard prism homotopy: sum_i (-1)^i of the bottom/top staircase.
    for c, vs in _canonical_domain_cycle():
        for i in range(3):
            prism = tuple(v+(Q(0),) for v in vs[:i+1])+tuple(v+(Q(1),) for v in vs[i:])
            first, second = _sphere_map(prism, k, lambda v: 1+(k-1)*v[2], axis, reduced)
            chain.append(_simplex(sign*c*(-1)**i, first, second))
    for c, vs in angular_subdivision_domain(k):
        chain.append(_simplex(sign*c, *_sphere_map(vs, k, lambda _: 1, axis, reduced)))
    expected = chain_dictionary(canonical_cycle(axis, reduced, k, k)+
                                tuple((-k*c, vs) for c, vs in canonical_cycle(axis, reduced)))
    assert boundary(chain) == expected
    return tuple(chain)


def _power_chain(chain, powers):
    m, n = powers
    out = []
    for c, factors in chain:
        mapped = tuple(tuple((u, k*e, k*phase) for u, e, phase in factor)
                       for factor, k in zip(factors, (m, n)))
        out.append((c, mapped))
    return tuple(out)


def pushed_quadric_prism(powers):
    m, n = powers
    out = []
    for c, vs in old.PRISM:
        first, second = [], []
        for vertex, theta in vs:
            r, s = old.TRIANGLE[vertex]
            first.append((r, m, m*theta)); second.append((s, n, -n*theta))
        out.append(_simplex(c, first, second))
    expected = chain_dictionary(canonical_cycle(reduced=(1, 1), winding=1, radial_power=1))
    # The conic uses unequal powers after postcomposition.
    conic = _power_chain(canonical_cycle(reduced=(1, 1)), powers)
    lines = _power_chain(canonical_cycle(axis=0)+canonical_cycle(axis=1), powers)
    expected = chain_dictionary(conic+tuple((-c, vs) for c, vs in lines))
    assert boundary(out) == expected
    return tuple(out)


def literal_image_relation(powers):
    m, n = _powers(list(powers), MAX_INPUT_POWER**2)
    g = gcd(m, n); r, s = m//g, n//g
    prism = pushed_quadric_prism((m, n))
    bm, bn, bg = degree_correction(m, axis=0), degree_correction(n, axis=1), degree_correction(g, reduced=(r, s))
    chain = prism+bm+bn+tuple((-c, vs) for c, vs in bg)
    target = (tuple((g*c, vs) for c, vs in canonical_cycle(reduced=(r, s)))+
              tuple((-m*c, vs) for c, vs in canonical_cycle(axis=0))+
              tuple((-n*c, vs) for c, vs in canonical_cycle(axis=1)))
    assert not boundary(target)
    assert boundary(chain) == chain_dictionary(target)
    reduced_chain = pushed_quadric_prism((r, s))+degree_correction(r, axis=0)+degree_correction(s, axis=1)
    reduced_target = (canonical_cycle(reduced=(r, s))+
                      tuple((-r*c, vs) for c, vs in canonical_cycle(axis=0))+
                      tuple((-s*c, vs) for c, vs in canonical_cycle(axis=1)))
    assert boundary(reduced_chain) == chain_dictionary(reduced_target)
    return {'map': actual_map((m, n)), 'image': image_curve((m, n)),
            'principal_Chow_relation': principal_image_relation((m, n)),
            'literal_integral_boundary': f'{g}*D - {m}*L1 - {n}*L2',
            'reduced_literal_integral_boundary': f'D - {r}*L1 - {s}*L2',
            'chain': encode_chain(chain), 'reduced_chain': encode_chain(reduced_chain),
            'component_simplex_counts': {'pushed_349_prism': len(prism), 'first_degree_correction': len(bm),
                                        'second_degree_correction': len(bn), 'normalization_cover_correction': len(bg)},
            'boundary_verified_by_actual_map_keys': True,
            'orientation': '349 capped cycles; L1 positive, L2 negative angular, conic negative radial',
            'cap_guard': 'constant triangles are retained in unnormalized singular chains',
            'authority': 'explicit continuous maps and literal exact face cancellation, with written degree and normalization proof'}


def composition_coherence(powers, after):
    m, n = _powers(list(powers)); p, q = _powers(list(after))
    composed = (m*p, n*q)
    base = pushed_quadric_prism((1, 1))
    assert chain_dictionary(_power_chain(_power_chain(base, (m, n)), (p, q))) == chain_dictionary(pushed_quadric_prism(composed))
    cycles = []
    for axis, k, l in ((0, p, m), (1, q, n)):
        outer = (k, 1) if axis == 0 else (1, k)
        cycle = (degree_correction(k*l, axis=axis)+
                 tuple((-c, vs) for c, vs in _power_chain(degree_correction(l, axis=axis), outer))+
                 tuple((-l*c, vs) for c, vs in degree_correction(k, axis=axis)))
        assert not boundary(cycle)
        cycles.append({'axis': axis, 'formula': f'B_{k*l} - p_{k}#B_{l} - {l}*B_{k}',
                       'actual_closed_3_chain': encode_chain(cycle),
                       'boundary_zero_exact': True,
                       '4_chain_status': 'exists by H3(Q,Z)=0; no explicit fourth-dimensional filler emitted'})
    return {'composed_powers': list(composed),
            'strict_map_composition': 'f_(p,q) o f_(m,n) = f_(mp,nq)',
            'strict_literal_chain_composition': 'postcomposition of each simplex, before any canonical-cycle replacement',
            'class_push_composition': [[m*p, 0], [0, n*q]],
            'class_pull_composition': [[n*q, 0], [0, m*p]],
            'degree_correction_choice_residuals': cycles,
            'choice_guard': 'chosen correction chains are not asserted to compose strictly; the closed residual is preserved'}


def encode_chain(chain):
    return [{'coefficient': c, 'dimension': len(factors[0])-1,
             'factor_affine_vertex_values': [[{'u': str(u), 'exponent': str(e), 'phase': str(phase)}
                                              for u, e, phase in factor] for factor in factors]}
            for c, factors in chain]


def decode_chain(rows):
    return tuple(_simplex(row['coefficient'],
                         [[Q(v['u']), Q(v['exponent']), Q(v['phase'])] for v in row['factor_affine_vertex_values'][0]],
                         [[Q(v['u']), Q(v['exponent']), Q(v['phase'])] for v in row['factor_affine_vertex_values'][1]])
                 for row in rows)


def fixture(mode=MODES[0], powers=None, after_powers=None, target_class=None):
    if mode not in MODES: raise ValueError('reviewed finite-map mode')
    return {'schema': SCHEMA, 'mode': mode, 'powers': [2, 3] if powers is None else powers,
            'after_powers': [3, 2] if after_powers is None else after_powers,
            'target_class': ['1', '-1'] if target_class is None else target_class,
            'coefficient': 'Z singular chains and Q algebraic maps embedded in C',
            'receiver': 'fixed smooth Segre quadric', 'orientation': 'inherited 349 capped cycles',
            'chain_convention': 'unnormalized singular chains with actual map interpolation',
            'automatic_promotions': 0}


def receive_packet(packet):
    if type(packet) is not dict or packet.get('mode') not in MODES:
        raise ValueError('literal finite-map packet')
    m, n = _powers(packet.get('powers')); _powers(packet.get('after_powers'))
    transport = class_transport((m, n), packet.get('target_class'))
    expected = fixture(packet['mode'], packet['powers'], packet['after_powers'], packet['target_class'])
    if json.dumps(packet, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError('changed receiver, coefficient, orientation, chain convention or promotion flag')
    mode = packet['mode']
    construction = (actual_map((m, n)) if mode == MODES[0] else transport if mode == MODES[1]
                    else literal_image_relation((m, n)) if mode == MODES[2]
                    else composition_coherence((m, n), tuple(packet['after_powers'])))
    return {'accepted': True, 'analysis': {'input': deepcopy(packet),
            'result': {'output_sort': OUTPUT_SORT, 'mode': mode, 'construction': construction,
                       'automatic_promotions': 0}}, 'automatic_promotions': 0}


def evidence():
    checks = []
    for m in range(1, MAX_INPUT_POWER+1):
        for n in range(1, MAX_INPUT_POWER+1):
            result = literal_image_relation((m, n))
            checks.append({'powers': [m, n], 'gcd': gcd(m, n),
                           'literal_boundary': result['literal_integral_boundary'],
                           'tetrahedra': len(result['chain']), 'exact_boundary': True})
    return {'schema': 'Theory350ComposableGeometryEvidence-v1',
            'code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
            'inherited_geometry_sha256': sha256((ROOT/'apoly/theory349_geometry.py').read_bytes()).hexdigest(),
            'automatic_promotions': 0,
            'first_origin': 'receiver-local radial prism and angular-subdivision cone construction before mirrored source consumption',
            'all_bounded_power_pairs': checks,
            'modes': {mode: receive_packet(fixture(mode))['analysis']['result'] for mode in MODES},
            'hostile_nonclaims': ['no division of integral chains by gcd', 'no equality of covering chains with coefficient multiples',
                                  'no strict composition of chosen correction chains', 'no finite-characteristic cast',
                                  'no standing octic or filtered Chow-period square', 'no formal verification']}


if __name__ == '__main__':
    (ROOT/'theory350-geometry-evidence.json').write_text(json.dumps(evidence(), indent=2, sort_keys=True)+'\n')
    print('PASS finite Segre maps and literal integral degree-correction chains')
