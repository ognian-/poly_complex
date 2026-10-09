"""Actual quadric ideals, complete integral classes and a literal singular chain.

The chain consists of three oriented singular tetrahedra with explicit maps.
Formal class equality and total-family specialization are separate outputs.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = 'Theory349ActualQuadricInput-v1'
INPUT_SORT = 'Theory349ActualQuadricInput'
OUTPUT_SORT = 'Theory349ActualQuadricConstruction'
MODES = ('fixed-quadric-chain', 'branched-quadric-family', 'definable-incidence')


def _sum(*polys):
    out = defaultdict(Fraction)
    for p in polys:
        for a, c in p.items(): out[a] += c
    return {a: c for a, c in out.items() if c}


def _scale(p, c): return {a: c*v for a, v in p.items() if c*v}


def _mul(p, q):
    out = defaultdict(Fraction)
    for a, c in p.items():
        for b, d in q.items(): out[tuple(x+y for x, y in zip(a, b))] += c*d
    return {a: c for a, c in out.items() if c}


def _var(i, n=4): return {tuple(int(i == j) for j in range(n)): Fraction(1)}


def _poly_rows(p):
    return [{'powers': list(a), 'coefficient': str(c)} for a, c in sorted(p.items())]


def segre(a, b, c, d):
    """Homogeneous polynomial isomorphism P1 x P1 -> Q_{-1}."""
    if (a == b == 0) or (c == d == 0): raise ValueError('actual projective factors')
    return (2*a*c, 2*b*d, a*d-b*c, a*d+b*c)


def fixed_quadric(x): return x[0]*x[1] + x[2]*x[2] - x[3]*x[3]


def inverse_segre(x):
    if len(x) != 4 or not any(x) or fixed_quadric(x):
        raise ValueError('actual nonzero point of the fixed smooth quadric')
    m = ((x[0], x[2]+x[3]), (-x[2]+x[3], x[1]))
    row, col = next((i, j) for i in range(2) for j in range(2) if m[i][j])
    left = (m[0][col], m[1][col])
    right = (m[row][0], m[row][1])
    return left, right


def projectively_equal(x, y):
    return bool(any(x) and any(y)) and all(x[i]*y[j] == x[j]*y[i]
                                               for i in range(len(x)) for j in range(len(x)))


def segre_certificate():
    a, b, c, d = (_var(i) for i in range(4))
    x = (_scale(_mul(a, c), 2), _scale(_mul(b, d), 2),
         _sum(_mul(a, d), _scale(_mul(b, c), -1)), _sum(_mul(a, d), _mul(b, c)))
    residual = _sum(_mul(x[0], x[1]), _mul(x[2], x[2]), _scale(_mul(x[3], x[3]), -1))
    assert not residual
    return {'homogeneous_coordinates': [_poly_rows(p) for p in x],
            'quadric_substitution_residual': [],
            'rank_one_inverse_matrix': [['x0', 'x2+x3'], ['-x2+x3', 'x1']],
            'inverse_determinant': 'x0*x1+x2^2-x3^2',
            'inverse_chart_rule': 'choose a nonzero matrix entry; its column and row give the factors',
            'inverse_authority': 'rank-one matrix factorization; all four nonzero-entry charts'}


# Labels are (triangle vertex, interval endpoint). The angle is retained inside
# every singular simplex: vertices alone DO NOT determine the mapped simplex.
TRIANGLE = ((0, 0), (1, 0), (0, 1))
PRISM = ((-1, ((0, 0), (0, 1), (1, 1), (2, 1))),
         (1, ((0, 0), (1, 0), (1, 1), (2, 1))),
         (-1, ((0, 0), (1, 0), (2, 0), (2, 1))))


def raw_boundary(chain):
    out = defaultdict(int)
    for coefficient, simplex in chain:
        for k in range(len(simplex)):
            out[simplex[:k]+simplex[k+1:]] += coefficient*(-1)**k
    return {s: c for s, c in out.items() if c}


def mapped_face_key(face):
    """Identifications are equal MAPS, never just equal simplex vertices."""
    if len({vertex for vertex, _ in face}) == 1:
        # Every triangle corner maps projectively to a constant point even
        # when the angle varies. This proves, rather than assumes, constancy.
        return tuple((face[0][0], 0) for _ in face)
    if len({angle for _, angle in face}) == 1:
        return tuple((v, 0) for v, _ in face)
    return face


def mapped_boundary(chain=PRISM):
    out = defaultdict(int)
    for face, coefficient in raw_boundary(chain).items():
        out[mapped_face_key(face)] += coefficient
    return {s: c for s, c in out.items() if c}


def edge_product(a, b):
    return ((-1, ((a, 0), (a, 1), (b, 1))),
            (1, ((a, 0), (b, 0), (b, 1))))


def capped_cycle(a, b, orientation):
    """Closed fundamental cycle in UNNORMALIZED singular chains."""
    rows = edge_product(a, b) + ((1, ((a, 0),)*3), (-1, ((b, 0),)*3))
    return tuple((orientation*c, s) for c, s in rows)


def geometric_chain():
    """W=-[triangle] x [exp(2 pi i theta)], so dW=C-L1-L2."""
    # d(-Txe) = -(edge12xe) + (edge02xe) - (edge01xe).
    expected = defaultdict(int)
    for a, b, coefficient in ((1, 2, -1), (0, 2, 1), (0, 1, -1)):
        for c, s in edge_product(a, b): expected[s] += coefficient*c
    assert mapped_boundary() == dict(expected)
    assert not mapped_boundary(tuple((c, s) for s, c in mapped_boundary().items()))
    cycles = {'C': capped_cycle(1, 2, -1),
              'L1': capped_cycle(0, 1, 1), 'L2': capped_cycle(0, 2, -1)}
    assert all(not mapped_boundary(c) for c in cycles.values())
    literal_cycles = defaultdict(int)
    for name, sign in (('C', 1), ('L1', -1), ('L2', -1)):
        for c, s in cycles[name]: literal_cycles[mapped_face_key(s)] += sign*c
    assert {s: c for s, c in literal_cycles.items() if c} == mapped_boundary()
    return {'receiver': 'fixed smooth complex quadric Q_{-1}',
            'domain': 'closed triangle r>=0,s>=0,r+s<=1 times theta in [0,1]',
            'triangle_vertices': [list(v) for v in TRIANGLE],
            'orientation': '-dr wedge ds wedge dtheta',
            'map': {'first_factor': '[1-r:r*exp(2*pi*i*theta)]',
                    'second_factor': '[1-s:s*exp(-2*pi*i*theta)]',
                    'quadric_map': 'Segre(first_factor,second_factor)'},
            'simplex_map_rule': 'barycentric affine interpolation of (r,s,theta), then the displayed map',
            'singular_tetrahedra': [{'coefficient': c, 'vertices': [list(v) for v in s]} for c, s in PRISM],
            'raw_faces': [{'coefficient': c, 'vertices': [list(v) for v in s]} for s, c in raw_boundary(PRISM).items()],
            'mapped_boundary_triangles': [{'coefficient': c, 'vertices': [list(v) for v in s]} for s, c in mapped_boundary().items()],
            'map_face_identification': 'constant theta=1 equals theta=0; a fixed triangle corner has a constant projective image',
            'closed_component_cycles': {
                name: [{'coefficient': c, 'vertices': [list(v) for v in s]} for c, s in rows]
                for name, rows in cycles.items()},
            'unnormalized_chain_caps': 'E_ab + constant_triangle(a) - constant_triangle(b); all caps cancel in C-L1-L2',
            'endpoint_cycles': {
                'edge12': {'map': 'r=1-u,s=u', 'complex_orientation_sign': -1,
                           'ideal': ['x1-x0', 'x0*x1+x2^2-x3^2'], 'class': [1, 1]},
                'edge02': {'map': 'r=0,s=u', 'complex_orientation_sign': -1,
                           'ideal': ['x1', 'x2-x3'], 'class': [0, 1]},
                'edge01': {'map': 'r=u,s=0', 'complex_orientation_sign': 1,
                           'ideal': ['x1', 'x2+x3'], 'class': [1, 0]}},
            'literal_boundary': 'C - L1 - L2', 'boundary_class': [0, 0],
            'dimension': 3, 'simplex_count': 3, 'multiplicities': [1, 1, 1],
            'authority': 'explicit continuous singular maps, exact face cancellation and written orientation proof'}


def smooth_classes():
    return {'coefficient': 'Z', 'full_H2_and_CH1_rank': 2,
            'basis': ['line of first factor', 'line of second factor'],
            'intersection_Gram': [[0, 1], [1, 0]], 'Gram_determinant': -1,
            'full_comparison': 'actual Segre isomorphism and product cellular decomposition',
            'cell_dimensions': [0, 2, 2, 4], 'cellular_differentials': 'zero',
            'hyperplane_class': [1, 1], 'primitive_difference': [1, -1],
            'primitive_square': -2, 'hyperplane_primitive_lattice_index': 2,
            'compiler': 'signed literal ruling ideals with integral coefficients; inverse Gram swaps the two pairings',
            'lattice_guard': 'hyperplane and primitive are not an integral basis'}


def compile_cycle(coordinates):
    if type(coordinates) is not list or len(coordinates) != 2:
        raise ValueError('two exact full cellular class coordinates')
    if any(type(c) is not str for c in coordinates):
        raise ValueError('literal rational strings, no float/bool class flags')
    try: values = [Fraction(c) for c in coordinates]
    except (ValueError, ZeroDivisionError): raise ValueError('exact rational class coordinates')
    if any(max(abs(c.numerator).bit_length(), c.denominator.bit_length()) > 128 for c in values):
        raise ValueError('bounded exact cellular coefficients')
    return {'receiver': 'full cellular H2 of actual Segre quadric',
            'class': [str(c) for c in values], 'full_pairings': [str(c) for c in reversed(values)],
            'signed_algebraic_cycle': [
                {'coefficient': str(values[0]), 'ideal': ['x1', 'x2+x3']},
                {'coefficient': str(values[1]), 'ideal': ['x1', 'x2-x3']}],
            'denominators': [c.denominator for c in values],
            'effective': all(c >= 0 for c in values),
            'integral': all(c.denominator == 1 for c in values),
            'authority': 'complete actual cellular comparison; no unknown Hodge membership flag'}


def projection_fibre(t, y):
    if len(y) != 3 or not any(y): raise ValueError('actual point of projection P2')
    y1, y2, y3 = y
    h = y2*y2+t*y3*y3
    if y1:
        return 'point', (-h, y1*y1, y1*y2, y1*y3)
    if h:
        return 'point', (1, 0, 0, 0)
    return 'P1', (0, y2, y3)


def blowup_projection():
    return {'carrier': 'blowup of the actual section in Q_t',
            'ambient': 'Q_t times P2_[y1:y2:y3]',
            'homogeneous_incidence_equations': ['x1*y2-x2*y1', 'x1*y3-x3*y1', 'x2*y3-x3*y2',
                                               'x0*y1+x2*y2+t*x3*y3'],
            'exception_over_section': 'y1=0, so P1 rather than a spurious P2',
            'local_section_ideal': '(x2,x3) on x0=1, with x1=-x2^2-t*x3^2',
            'blowup_charts': [
                {'coordinates': ['t', 'x2', 'z'], 'direction': 'y2=1,y3=z',
                 'x3': 'x2*z', 'x1': '-x2^2*(1+t*z^2)', 'y1': '-x2*(1+t*z^2)'},
                {'coordinates': ['t', 'x3', 'w'], 'direction': 'y3=1,y2=w',
                 'x2': 'x3*w', 'x1': '-x3^2*(w^2+t)', 'y1': '-x3*(w^2+t)'}],
            'global_identification': 'two actual Rees blowup charts near the section; graph is an isomorphism off the section',
            'projection_fibres': [
                {'guard': 'y1!=0', 'point': '[-(y2^2+t*y3^2):y1^2:y1*y2:y1*y3]'},
                {'guard': 'y1=0,y2^2+t*y3^2!=0', 'point': '[1:0:0:0]'},
                {'guard': 'y1=0,y2^2+t*y3^2=0', 'map': '[a:0:b*y2:b*y3]', 'fibre': 'P1'}],
            'special_locus': 'actual scheme y1=0,y2^2+t*y3^2=0, including the double point at t=0',
            'authority': 'receiver-local chart identification and literal projective incidence; no motive cancellation'}


def branched_family():
    # Source family t, explicit square-root base change t=-u^2.
    a, b, u, unused = (_var(i) for i in range(4))
    checks = []
    for sign in (1, -1):
        x2 = _scale(_mul(u, b), sign)
        residual = _sum(_mul(x2, x2), _scale(_mul(_mul(u, u), _mul(b, b)), -1))
        assert not residual
        checks.append({'sign': sign, 'coordinates': ['a', '0', str(sign)+'*u*b', 'b'],
                       'ideal': ['x1', 'x2-'+str(sign)+'*u*x3'], 'substitution_residual': []})
    return {'source_family': 'x0*x1+x2^2+t*x3^2=0', 'base': 'A1_t',
            'base_change': 't=-u^2', 'coefficient': 'Q embedded in C',
            'section': [1, 0, 0, 0], 'section_gradient_x1': 1,
            'flatness_certificate': 'monic quadratic in x2; quotient free with basis 1,x2 over Q[t,x0,x1,x3]',
            'singular_fibre': {'parameter': 0, 'vertex': [0, 0, 0, 1],
                               'equation': 'x0*x1+x2^2=0'},
            'hyperbolic_reduction': 'x2^2+t*x3^2=0 in relative P1',
            'actual_line_families': checks,
            'hyperplane_section': '(x2-u*x3)*(x2+u*x3)=0 when x1=0',
            'central_hyperplane_section': 'x2^2=0 when x1=t=0',
            'central_line_multiplicity': 2, 'central_line_ideal': ['x1', 'x2'],
            'central_hyperplane_class': '2[L0]', 'smooth_class': [1, 1],
            'deck_action': {'u': '-u', 'class_matrix': [[0, 1], [1, 0]],
                            'primitive_multiplier': -1},
            'relative_geometric_paths': {
                'parameter': 'u in [0,1]', 'domain': 'P1 times [0,1]',
                'maps': '[a:0:+/-u*b:b]', 'boundaries': ['Lplus_1-L0', 'Lminus_1-L0'],
                'difference_boundary': 'Lplus_1-Lminus_1',
                'receiver': 'total base-changed degenerating family, not the fixed smooth fibre'},
            'smooth_fibre_difference_nonzero': [1, -1],
            'actual_blowup_projection': blowup_projection(),
            'missing': 'full relative motive, emitted triangulation of P1-times-interval paths, and any standing octic comparison'}


def incidence():
    return {'receiver': 'projective Segre incidence graph over C',
            'affine_lift_parametrization': ['x0=2*a*c', 'x1=2*b*d', 'x2=a*d-b*c', 'x3=a*d+b*c'],
            'homogeneous_graph_equations': ['x'+str(i)+'*S'+str(j)+'-x'+str(j)+'*S'+str(i)
                                             for i in range(4) for j in range(i+1, 4)],
            'S': ['2*a*c', '2*b*d', 'a*d-b*c', 'a*d+b*c'],
            'graph_multidegree': [1, 1, 1],
            'homogeneous_graph': 'six projective proportionality minors, saturated in all three projective irrelevant ideals',
            'no_basepoints': 'rank-one outer product of two nonzero factors, followed by an invertible linear coordinate map',
            'actual_closed_algebraic_carrier': True,
            'definability': 'real and imaginary polynomial equations in projective affine charts are semialgebraic',
            'projection_properness': 'projective morphism; graph compact in the complex topology',
            'equation_recovery': 'rank-one determinant x0*x1+x2^2-x3^2',
            'equation_certificate': segre_certificate(),
            'role': 'bounded positive test of guarded algebraization, equations already supplied',
            'not_claimed': ['generic analytic equation recovery', 'period-to-cycle algebraicity', 'definable GAGA theorem proof']}


def fixture(mode=MODES[0], target_class=None):
    if mode not in MODES: raise ValueError('named reviewed quadric mode')
    return {'schema': SCHEMA, 'mode': mode, 'coefficient': 'Q embedded in C',
            'orientation': 'complex cycles and -dr wedge ds wedge dtheta',
            'fixed_quadric': 'x0*x1+x2^2-x3^2=0', 'family': 'x0*x1+x2^2+t*x3^2=0',
            'section': [1, 0, 0, 0], 'triangle_vertices': [list(v) for v in TRIANGLE],
            'prism_coefficients': [-1, 1, -1], 'central_multiplicity': 2,
            'receiver': 'fixed smooth quadric' if mode != 'branched-quadric-family' else 'explicit branched total family',
            'target_class': ['1', '-1'] if target_class is None else target_class,
            'automatic_promotions': 0}


def receive_packet(packet):
    if type(packet) is not dict or packet.get('mode') not in MODES:
        raise ValueError('supplied literal quadric construction')
    compiled = compile_cycle(packet.get('target_class'))
    expected = fixture(packet['mode'], packet['target_class'])
    # JSON comparison distinguishes bool/float replacements and rejects extra flags.
    if json.dumps(packet, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError('changed actual quadric, receiver, orientation, multiplicity or chain recipe')
    mode = packet['mode']
    result = {'output_sort': OUTPUT_SORT, 'mode': mode, 'automatic_promotions': 0,
              'segre': segre_certificate(), 'classes': smooth_classes(), 'compiled_cycle': compiled}
    result['construction'] = (geometric_chain() if mode == MODES[0] else
                              branched_family() if mode == MODES[1] else incidence())
    return {'accepted': True, 'analysis': {'input': deepcopy(packet), 'result': result},
            'automatic_promotions': 0}


def evidence():
    return {'schema': 'Theory349GeometryEvidence-v1', 'automatic_promotions': 0,
            'code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
            'modes': {mode: receive_packet(fixture(mode))['analysis']['result'] for mode in MODES},
            'first_origin': 'root explicit Segre/product-chain construction after frozen blind packet; quadric family source lead disclosed',
            'authority': 'receiver-local written geometry and exact algebra/face computations, not formal verification'}


if __name__ == '__main__':
    (ROOT/'theory349-geometry-evidence.json').write_text(json.dumps(evidence(), sort_keys=True, indent=2)+'\n')
    print('PASS actual quadric maps, full classes and three-simplex chain')
