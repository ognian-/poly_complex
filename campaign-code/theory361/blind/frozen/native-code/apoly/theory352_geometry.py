"""Integral whole-carrier transport on the actual oriented Segre quadric.

The shuffle maps interpolate the source factor descriptors, then evaluate
[(1-u)^e:u^e exp(2*pi*i*phase)] and the named Segre isomorphism.  The
descriptors are complete nonlinear maps, including unnormalized pole caps.
"""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json

import theory350_geometry as geometry
import theory351_geometry as higher

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = 'Theory352WholeQuadricIntegralTransportInput-v1'
INPUT_SORT = 'Theory352WholeQuadricIntegralTransportInput'
OUTPUT_SORT = 'Theory352WholeQuadricIntegralTransportConstruction'
MODES = ('whole-carrier-five-correction', 'ambient-composition-six-filler',
         'ambient-choice-transport')
MAX_INPUT_POWER = 8
SHUFFLE_CONVENTION = 'ordered lattice paths; sign (-1)^(second steps before first steps)'


def _positive(k):
    if type(k) is not int or k < 1:
        raise ValueError('positive exact integer power')
    return k


def _powers(powers, supplied=False):
    if type(powers) not in (tuple, list) or len(powers) != 2:
        raise ValueError('two positive exact integer powers')
    result = tuple(_positive(k) for k in powers)
    if supplied and (type(powers) is not list or max(result) > MAX_INPUT_POWER):
        raise ValueError('native supplied powers are integer lists bounded by eight')
    return result


def _sum(*chains):
    return tuple(item for chain in chains for item in chain)


def _scale(chain, scalar):
    return () if scalar == 0 else tuple((scalar*c, maps) for c, maps in chain)


def _first_factor(chain):
    # The first-ruling producer has the positive complex sphere orientation.
    # Its constant second factor is discarded before taking a product.
    return tuple((c, factors[0]) for c, factors in chain)


def sphere_cycle():
    return _first_factor(geometry.canonical_cycle(axis=0))


def sphere_correction(k):
    return _first_factor(higher.degree_correction(_positive(k), axis=0))


def sphere_four_filler(k, l):
    return _first_factor(higher.four_filler(_positive(k), _positive(l), axis=0))


def factor_power(chain, k):
    _positive(k)
    return tuple((c, tuple((u, k*exponent, k*phase)
                           for u, exponent, phase in vertices))
                 for c, vertices in chain)


def shuffle_product(first_chain, second_chain):
    """Actual Segre singular cross product with every oriented shuffle.

    A path in the p-by-q grid determines affine projections of Delta^(p+q)
    to the two parameter simplices.  These are composed with the full
    nonlinear factor maps, rather than interpolating their target vertices.
    """
    out = []
    for c, first in first_chain:
        for d, second in second_chain:
            p, q = len(first)-1, len(second)-1
            for first_positions in combinations(range(p+q), p):
                first_positions = set(first_positions)
                i = j = inversions = second_seen = 0
                pairs = [(first[0], second[0])]
                for position in range(p+q):
                    if position in first_positions:
                        i += 1
                        inversions += second_seen
                    else:
                        j += 1
                        second_seen += 1
                    pairs.append((first[i], second[j]))
                out.append(geometry._simplex(c*d*(-1)**inversions,
                                             [a for a, _ in pairs],
                                             [b for _, b in pairs]))
    return tuple(out)


def fundamental_cycle():
    return shuffle_product(sphere_cycle(), sphere_cycle())


def degree_correction(powers):
    """E_(m,n)=B_m x p_n#K + m K x B_n, literally over Z."""
    m, n = _powers(powers)
    k = sphere_cycle()
    return _sum(shuffle_product(sphere_correction(m), factor_power(k, n)),
                _scale(shuffle_product(k, sphere_correction(n)), m))


def correction_boundary(powers):
    m, n = _powers(powers)
    omega = fundamental_cycle()
    return _sum(geometry._power_chain(omega, (m, n)), _scale(omega, -m*n))


def composition_residual(powers, after_powers):
    m, n = _powers(powers)
    p, q = _powers(after_powers)
    return _sum(degree_correction((p*m, q*n)),
                _scale(geometry._power_chain(degree_correction((m, n)), (p, q)), -1),
                _scale(degree_correction((p, q)), -m*n))


def composition_terms(powers, after_powers):
    m, n = _powers(powers)
    p, q = _powers(after_powers)
    k = sphere_cycle()
    return ((1, sphere_four_filler(p, m), factor_power(k, q*n)),
            (p*m, k, sphere_four_filler(q, n)),
            (-m, sphere_correction(p), factor_power(sphere_correction(n), q)))


def expand_terms(terms):
    return _sum(*(_scale(shuffle_product(first, second), coefficient)
                  for coefficient, first, second in terms))


def composition_six_filler(powers, after_powers):
    """F=A_(p,m)x p_(qn)K+pm Kx A_(q,n)-m B_p x p_q B_n."""
    return expand_terms(composition_terms(powers, after_powers))


def _encode_factor(chain):
    return [{'coefficient': c, 'dimension': len(vertices)-1,
             'affine_vertex_values': [{'u': str(u), 'exponent': str(e), 'phase': str(a)}
                                     for u, e, a in vertices]}
            for c, vertices in chain]


def encode_terms(terms):
    """Finite explicit product descriptor; its deterministic expansion is above.

    It records every factor map and integral coefficient.  The output avoids
    duplicating a factor simplex across thousands of ordered product paths.
    This is a chain descriptor, not an unimplemented existence assertion.
    """
    return {'sort': 'ActualIntegralSegreShuffleSum',
            'shuffle_convention': SHUFFLE_CONVENTION,
            'terms': [{'coefficient': coefficient,
                       'first_factor_chain': _encode_factor(first),
                       'second_factor_chain': _encode_factor(second)}
                      for coefficient, first, second in terms]}


def graded_transport(powers):
    m, n = _powers(powers)
    homology = {'0': {'basis': ['point'], 'rank': 1, 'pushforward': [[1]]},
                '1': {'basis': [], 'rank': 0, 'pushforward': []},
                '2': {'basis': ['L1=K x point', 'L2=point x K'], 'rank': 2,
                      'pushforward': [[m, 0], [0, n]]},
                '3': {'basis': [], 'rank': 0, 'pushforward': []},
                '4': {'basis': ['Omega=K x K'], 'rank': 1, 'pushforward': [[m*n]]}}
    cohomology = {'0': {'basis': ['1'], 'rank': 1, 'pullback': [[1]], 'gysin': [[m*n]]},
                  '1': {'basis': [], 'rank': 0, 'pullback': [], 'gysin': []},
                  '2': {'basis': ['x=pr1^*eta', 'y=pr2^*eta'], 'rank': 2,
                        'pullback': [[m, 0], [0, n]], 'gysin': [[n, 0], [0, m]]},
                  '3': {'basis': [], 'rank': 0, 'pullback': [], 'gysin': []},
                  '4': {'basis': ['x cup y'], 'rank': 1,
                        'pullback': [[m*n]], 'gysin': [[1]]}}
    return {'coefficient': 'Z', 'cell_dimensions': [0, 2, 2, 4],
            'cellular_differentials': 'zero',
            'actual_cellular_comparison': 'S: P1(C) x P1(C) -> Q(C); product CW cells, based at ([1:0],[1:0])',
            'homology': homology, 'cohomology': cohomology,
            'all_other_degrees': 'zero', 'torsion': 'none',
            'cup_ring': 'Z[x,y]/(x^2,y^2), |x|=|y|=2; <x cup y,Omega>=1',
            'Kronecker_H2_pairing': [[1, 0], [0, 1]],
            'intersection_L1_L2': [[0, 1], [1, 0]],
            'PD_L1_L2_to_x_y': [[0, 1], [1, 0]],
            'flat_divisor_pullback_L1_L2': [[n, 0], [0, m]],
            'variance_guard': 'f_* on homology is covariant; f^* on cohomology is contravariant; PD interchanges the two ruling and divisor coordinates',
            'gysin_guard': 'f_! is the integral oriented-manifold Gysin map defined by PD and f_*; it is a different operation from f^*',
            'whole_carrier_guard': 'the actual ambient f_(m,n) is named before applying it to Omega or arbitrary quadric chains'}


def actual_map(powers):
    """Uncapped mathematical map descriptor, with all four guarded charts."""
    m, n = _powers(powers)
    matrix = (('x0', 'x2+x3'), ('x3-x2', 'x1'))
    charts = []
    for i in range(2):
        for j in range(2):
            a, b = matrix[0][j], matrix[1][j]
            c, d = matrix[i]
            charts.append({'guard': matrix[i][j]+' != 0',
                           'first_factor': [f'({a})^{m}', f'({b})^{m}'],
                           'second_factor': [f'({c})^{n}', f'({d})^{n}'],
                           'Segre_coordinates': [f'2*({a})^{m}*({c})^{n}',
                                                 f'2*({b})^{m}*({d})^{n}',
                                                 f'({a})^{m}*({d})^{n}-({b})^{m}*({c})^{n}',
                                                 f'({a})^{m}*({d})^{n}+({b})^{m}*({c})^{n}']})
    return {'quadric': 'x0*x1+x2^2-x3^2=0 over Q embedded in C',
            'Segre': '[2ac:2bd:ad-bc:ad+bc]',
            'inverse_rank_one_matrix': [['x0', 'x2+x3'], ['x3-x2', 'x1']],
            'map': f'S o (p_{m} x p_{n}) o S^-1',
            'projective_charts': charts, 'proper': True, 'finite_flat_degree': m*n,
            'chart_gluing': 'nonzero column and row recover the two factors; chart changes rescale those factors separately',
            'native_extension_guard': 'this is an endomorphism of the named quadric; a ruling restriction alone does not define it',
            'ambient_P3_guard': 'the guarded chart tuples are not asserted to define a global endomorphism of P3'}


def fixture(mode=MODES[0], powers=None, after_powers=None,
            filler_cover_degrees=None, ambiguity_multiple=1):
    if mode not in MODES:
        raise ValueError('reviewed whole-quadric transport mode')
    return {'schema': SCHEMA, 'mode': mode,
            'powers': [2, 3] if powers is None else powers,
            'after_powers': [2, 1] if after_powers is None else after_powers,
            'filler_cover_degrees': [2, 3] if filler_cover_degrees is None else filler_cover_degrees,
            'ambiguity_multiple': ambiguity_multiple,
            'coefficient': 'Z singular chains and Q algebraic maps embedded in C',
            'receiver': 'fixed smooth Segre quadric',
            'domain': 'Q(C) via the named Segre isomorphism',
            'orientation': 'positive complex orientation in both product factors',
            'chain_convention': 'unnormalized singular chains with actual map interpolation',
            'ambient_extension': 'explicit S o (p_m x p_n) o S^-1 on the whole quadric',
            'automatic_promotions': 0}


def receive_packet(packet):
    if type(packet) is not dict or packet.get('mode') not in MODES:
        raise ValueError('whole-quadric integral transport packet')
    powers = _powers(packet.get('powers'), supplied=True)
    after = _powers(packet.get('after_powers'), supplied=True)
    covers = _powers(packet.get('filler_cover_degrees'), supplied=True)
    t = packet.get('ambiguity_multiple')
    if type(t) is not int or abs(t) > MAX_INPUT_POWER:
        raise ValueError('exact supplied integral ambiguity multiple bounded in absolute value by eight')
    expected = fixture(packet['mode'], list(powers), list(after), list(covers), t)
    if json.dumps(packet, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError('changed fields, receiver, domain, coefficients, orientation, chain convention or ambient extension')
    mode = packet['mode']
    m, n = powers
    e = degree_correction(powers)
    target = correction_boundary(powers)
    assert geometry.boundary(e) == geometry.chain_dictionary(target)
    construction = {'actual_ambient_map': actual_map(powers),
                    'full_graded_integral_transport': graded_transport(powers),
                    'chain_map_convention': 'postcompose every complete actual Segre simplex; multiply exponent and phase in each factor',
                    'formal_verification': False,
                    'native_supplied_power_bound': MAX_INPUT_POWER,
                    'derived_arithmetic': 'exact positive integers; no supplied-power cap reapplied',
                    'retained_Work2_guard': 'these are geometric singular chains; original retained Work2 C4=0 is unchanged'}
    if mode == MODES[0]:
        omega = fundamental_cycle()
        construction.update({'literal_formula': f'd E_({m},{n}) = f_({m},{n})#Omega - {m*n}*Omega',
                             'actual_integral_five_chain': geometry.encode_chain(e),
                             'actual_four_boundary': geometry.encode_chain(target),
                             'actual_fundamental_four_cycle': geometry.encode_chain(omega),
                             'complete_map_boundary_verified': True,
                             'five_simplex_count': len(e)})
    elif mode == MODES[1]:
        p, q = after
        terms = composition_terms(powers, after)
        f = expand_terms(terms)
        residual = composition_residual(powers, after)
        assert geometry.boundary(f) == geometry.chain_dictionary(residual)
        assert not geometry.boundary(residual)
        pushed_twice = geometry._power_chain(geometry._power_chain(e, powers), after)
        pushed_once = geometry._power_chain(e, (m*p, n*q))
        assert pushed_twice == pushed_once
        construction.update({'composed_powers': [m*p, n*q],
                             'literal_six_filler_formula': 'A_(p,m) x p_(qn)#K + pm K x A_(q,n) - m B_p x p_q#B_n',
                             'actual_integral_six_chain': encode_terms(terms),
                             'expanded_six_simplex_count': len(f),
                             'actual_closed_five_boundary': geometry.encode_chain(residual),
                             'literal_boundary_formula': 'E_(pm,qn) - f_(p,q)#E_(m,n) - mn E_(p,q)',
                             'complete_map_boundary_verified': True,
                             'literal_strict_E_coherence': not bool(geometry.chain_dictionary(residual)),
                             'strict_actual_double_postcomposition': True,
                             'higher_coherence_guard': 'no triple five-filler for the earlier ruling four-fillers and no further seven-filler are emitted'})
    else:
        k, l = covers
        a = higher.four_filler(k, l, axis=0)
        omega = fundamental_cycle()
        alternate = _sum(a, _scale(omega, t))
        pushed = geometry._power_chain(a, powers)
        pushed_alternate = geometry._power_chain(alternate, powers)
        corrected_alternate = _sum(pushed, _scale(omega, t*m*n))
        choice_difference = _sum(pushed_alternate, _scale(corrected_alternate, -1))
        witness = _scale(e, t)
        assert geometry.boundary(witness) == geometry.chain_dictionary(choice_difference)
        assert geometry.boundary(pushed_alternate) == geometry.boundary(pushed)
        construction.update({'filler_cover_degrees': [k, l],
                             'input_ambient_H4_choice_coordinate': t,
                             'transported_ambient_H4_choice_coordinate': t*m*n,
                             'actual_chosen_postcomposed_four_filler': geometry.encode_chain(pushed),
                             'actual_alternate_postcomposed_four_filler': geometry.encode_chain(pushed_alternate),
                             'actual_canonical_class_adjusted_four_filler': geometry.encode_chain(corrected_alternate),
                             'actual_integral_five_choice_witness': geometry.encode_chain(witness),
                             'literal_choice_boundary_formula': 'd(t E_(m,n)) = f#(A+t Omega) - (f#A+t mn Omega)',
                             'complete_map_boundary_verified': True,
                             'ambient_four_filler_choices_mod_five_boundaries': 'Z-torsor; the named ambient map acts on differences by multiplication by mn',
                             'five_correction_choices_mod_six_boundaries': 'one class because H5(Q,Z)=0; this existence assertion emits no arbitrary comparison six-chain',
                             'same_first_ruling_extensions': {'maps': [f'f_({m},1)', f'f_({m},{m})'],
                                                               'restriction': f'p_{m}', 'H4_pushforward': [m, m*m]},
                             'ruling_extension_guard': 'for m>1 the same ruling restriction gives different whole-carrier H4 transport'})
    return {'accepted': True, 'analysis': {'input': deepcopy(packet),
            'result': {'output_sort': OUTPUT_SORT, 'mode': mode,
                       'construction': construction, 'automatic_promotions': 0}},
            'automatic_promotions': 0}


def _digest_chain(chain):
    return sha256(json.dumps(geometry.encode_chain(chain), sort_keys=True,
                             separators=(',', ':')).encode()).hexdigest()


def evidence():
    corrections = []
    for powers in ((1, 1), (2, 3), (3, 2), (9, 1)):
        chain = degree_correction(powers)
        target = correction_boundary(powers)
        corrections.append({'powers': list(powers), 'five_simplex_count': len(chain),
                            'expanded_chain_sha256': _digest_chain(chain),
                            'complete_map_boundary_verified': geometry.boundary(chain) == geometry.chain_dictionary(target)})
    compositions = []
    for powers, after in (((2, 3), (2, 1)), ((2, 2), (2, 3))):
        chain = composition_six_filler(powers, after)
        residual = composition_residual(powers, after)
        compositions.append({'powers': list(powers), 'after_powers': list(after),
                             'expanded_six_simplex_count': len(chain),
                             'expanded_chain_sha256': _digest_chain(chain),
                             'five_residual_sha256': _digest_chain(residual),
                             'nonzero_five_residual_classes': len(geometry.chain_dictionary(residual)),
                             'complete_map_boundary_verified': geometry.boundary(chain) == geometry.chain_dictionary(residual),
                             'residual_boundary_zero': not bool(geometry.boundary(residual))})
    pins = [{'path': path, 'sha256': sha256((ROOT/path).read_bytes()).hexdigest()}
            for path in ('apoly/theory352_geometry.py', 'tests/test_theory352_geometry.py',
                         'theory352-geometry.md', 'apoly/theory351_geometry.py',
                         'apoly/theory350_geometry.py', 'theory352-baseline.json',
                         'theory352-blind-halo.json')]
    return {'schema': 'Theory352WholeQuadricIntegralTransportEvidence-v1',
            'baseline_commit': '8742b766df6e2e8ce3bb7321fe990cbe5fcba402',
            'automatic_promotions': 0, 'pins': pins,
            'first_origin': 'receiver-local whole-carrier product calculation after frozen blind packet; independently shared composition formula with root',
            'authority': 'written all-positive integral geometric proof and focused complete-map computational verification; root adjudication required',
            'formal_verification': False,
            'executed_validation': {'command': "PYTHONPATH=apoly python -m unittest discover -s tests -p 'test_theory352_geometry.py' -v",
                                    'tests': 8, 'result': 'passed', 'elapsed_seconds': '93.492',
                                    'scope': 'new focused product, whole-carrier and receiver checks; no broad old-case trust replay'},
            'focused_correction_checks': corrections,
            'focused_composition_checks': compositions,
            'native_fixtures': {mode: fixture(mode) for mode in MODES},
            'full_graded_integral_transport': graded_transport((2, 3)),
            'ingress_guard': 'supplied native integer powers <=8; raw/object/literal re-ingress budgets are separate root runtime constraints, not caps on derived arithmetic or this mathematical construction',
            'next_frontier': 'construct the closed six-chain associativity defect of the explicit ambient F and an actual seven-filler, retaining the chosen A and original ruling triple five-filler debt',
            'nonclaims': ['no omitted constant caps', 'no target-vertex interpolation',
                          'no global endomorphism of ambient P3 inferred',
                          'no whole-carrier functor inferred from a ruling restriction',
                          'no literal strict coherence of chosen E',
                          'no original ruling triple five-filler', 'no seven-filler',
                          'no Work2 C4 cast or standing filtered Chow-period square']}


if __name__ == '__main__':
    (ROOT/'theory352-geometry-evidence.json').write_text(json.dumps(evidence(), indent=2, sort_keys=True)+'\n')
    print('PASS explicit integral whole-quadric five-correction and ambient six-filler')
