"""Literal integral four-fillers for power-cover correction composition.

All emitted singular simplices are actual continuous Segre maps.  The
descriptor interpolates u, positive exponent, and phase separately before
evaluating [(1-u)^e:u^e exp(2*pi*i*phase)].  It is not vertex interpolation
in the target.  No normalization of unnormalized singular chains is used.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json

import theory350_geometry as old

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = 'Theory351IntegralHigherCompositionInput-v1'
INPUT_SORT = 'Theory351IntegralHigherCompositionInput'
OUTPUT_SORT = 'Theory351IntegralHigherCompositionConstruction'
MODES = ('integral-four-filler', 'triple-coherence-residual',
         'literal-filler-postcomposition', 'ambient-filler-ambiguity')
MAX_INPUT_POWER = 8
REALIZATIONS = ('first-ruling', 'second-ruling', 'conic-normalization')


def _positive_integer(k):
    if type(k) is not int or k < 1:
        raise ValueError('positive exact integer cover degree')
    return k


def _input_power(k):
    _positive_integer(k)
    if k > MAX_INPUT_POWER:
        raise ValueError('native input power exceeds the finite receiver bound')
    return k


def _realization(name, normalization_powers):
    if name not in REALIZATIONS:
        raise ValueError('named actual sphere realization')
    if (type(normalization_powers) is not list or len(normalization_powers) != 2):
        raise ValueError('two exact normalization powers')
    reduced = tuple(_input_power(k) for k in normalization_powers)
    # A morphism from P1 is valid without coprimality; it is called a
    # normalization here only when the torus exponents are coprime.
    from math import gcd
    if gcd(*reduced) != 1:
        raise ValueError('coprime powers for the actual named normalization')
    if name == 'first-ruling': return {'axis': 0}
    if name == 'second-ruling': return {'axis': 1}
    return {'reduced': reduced}


def _mapped(chain, winding, exponent, axis=None, reduced=None):
    sign = 1 if axis == 0 else -1
    return tuple(old._simplex(sign*c, *old._sphere_map(vs, winding, exponent,
                                                    axis, reduced))
                 for c, vs in chain)


def _sum(*chains):
    return tuple(item for chain in chains for item in chain)


def _scale(chain, coefficient):
    return tuple((coefficient*c, vs) for c, vs in chain)


def _domain_transform(chain, function):
    return tuple((c, tuple(function(v) for v in vs)) for c, vs in chain)


def _pole_triangle(k, u):
    difference = ((1, ((u, Q(0)), (u, Q(1)))),)+tuple(
        (-1, ((u, Q(j, k)), (u, Q(j+1, k)))) for j in range(k))
    assert not old._domain_boundary(difference)
    return old._cone((u, Q(0)), difference)


def _angular_cone(k):
    return old.angular_subdivision_domain(k)


def _strip(chain, j, strips):
    return _domain_transform(chain, lambda v: (v[0], (j+v[1])/strips))


def angular_composition_filler_domain(k, l):
    """A literal square-domain four-chain, with zero-map pole correction.

    Its mapped boundary is C_(kl)-p_k C_l-l C_k after setting the radial
    exponent to one.  The domain boundary need not already vanish: the
    emitted pole-edge cones correct that precise defect before the final
    convex-square cone is applied.
    """
    _positive_integer(k); _positive_integer(l)
    angular_residual = _sum(_angular_cone(k*l), _scale(_angular_cone(l), -1),
                            *(_scale(_strip(_angular_cone(k), j, l), -1)
                              for j in range(l)))
    pole_fillers = []
    pole_residuals = []
    for u in (Q(0), Q(1)):
        residual = _sum(_pole_triangle(k*l, u),
                        _scale(_pole_triangle(l, u), -1),
                        *(_scale(_strip(_pole_triangle(k, u), j, l), -1)
                          for j in range(l)))
        assert not old._domain_boundary(residual)
        assert sum(c for c, _ in residual) == 0
        filler = old._cone((u, Q(0)), residual)
        assert old._domain_boundary(filler) == old._domain_collect(residual)
        pole_residuals.append(residual)
        pole_fillers.append(filler)
    assert old._domain_boundary(angular_residual) == old._domain_collect(
        _sum(pole_residuals[0], _scale(pole_residuals[1], -1)))
    closed = _sum(angular_residual, _scale(pole_fillers[0], -1), pole_fillers[1])
    assert not old._domain_boundary(closed)
    filler = old._cone((Q(0), Q(0)), closed)
    assert old._domain_boundary(filler) == old._domain_collect(closed)
    return filler


def _prism_domain(chain, a, b):
    """Signed staircase homotopy from scalar value a to scalar value b."""
    out = []
    for c, vs in chain:
        for i in range(len(vs)):
            vertices = (tuple(v+(Q(a),) for v in vs[:i+1])+
                        tuple(v+(Q(b),) for v in vs[i:]))
            out.append((c*(-1)**i, vertices))
    return tuple(out)


def _product_with_scalar_triangle(chain, scalar_vertices):
    """Standard ordered shuffle triangulation of Delta^2 times Delta^2."""
    out = []
    for c, vs in chain:
        if len(vs) != 3 or len(scalar_vertices) != 3:
            raise ValueError('two simplices of dimension two')
        for a_positions in combinations(range(4), 2):
            a_positions = set(a_positions)
            i = j = 0
            path = [vs[0]+(Q(scalar_vertices[0]),)]
            inversions = 0
            b_seen = 0
            for position in range(4):
                if position in a_positions:
                    i += 1
                    inversions += b_seen
                else:
                    j += 1
                    b_seen += 1
                path.append(vs[i]+(Q(scalar_vertices[j]),))
            out.append((c*(-1)**inversions, tuple(path)))
    return tuple(out)


def fundamental_quadric_cycle():
    """Actual Segre image of the integral product fundamental cycle of P1xP1."""
    out = []
    for c, first in old._canonical_domain_cycle():
        for d, second in old._canonical_domain_cycle():
            for a_positions in combinations(range(4), 2):
                a_positions = set(a_positions)
                i = j = inversions = b_seen = 0
                pairs = [(first[0], second[0])]
                for position in range(4):
                    if position in a_positions:
                        i += 1; inversions += b_seen
                    else:
                        j += 1; b_seen += 1
                    pairs.append((first[i], second[j]))
                first_map = tuple((v[0], Q(1), v[1]) for v, _ in pairs)
                second_map = tuple((v[0], Q(1), v[1]) for _, v in pairs)
                out.append(old._simplex(c*d*(-1)**inversions, first_map, second_map))
    assert not old.boundary(out)
    return tuple(out)


def _radial_prism(winding, a, b, **realization):
    return _mapped(_prism_domain(old._canonical_domain_cycle(), a, b),
                   winding, lambda v: v[2], **realization)


def degree_correction(k, **realization):
    """The exact Theory350 B_k formula, without capping derived powers."""
    _positive_integer(k)
    if k == 1: return ()
    return _sum(_radial_prism(k, 1, k, **realization),
                _mapped(_angular_cone(k), k, lambda _: Q(1), **realization))


def cover_push(chain, k):
    """Postcompose the parameter sphere by p_k before its named realization."""
    _positive_integer(k)
    return tuple((c, tuple(tuple((u, k*e, k*phase) for u, e, phase in factor)
                           for factor in factors)) for c, factors in chain)


def composition_residual(k, l, **realization):
    _positive_integer(k); _positive_integer(l)
    result = _sum(degree_correction(k*l, **realization),
                  _scale(cover_push(degree_correction(l, **realization), k), -1),
                  _scale(degree_correction(k, **realization), -l))
    assert not old.boundary(result)
    return result


def four_filler(k, l, **realization):
    """An explicit integral four-chain A_(k,l), dA=B_kl-p_k B_l-lB_k."""
    _positive_integer(k); _positive_integer(l)
    if k == 1 or l == 1:
        # The frozen B_1 is zero, so the residual is literally zero.
        assert not old.chain_dictionary(composition_residual(k, l, **realization))
        return ()
    radial_triangle = _mapped(
        _scale(_product_with_scalar_triangle(old._canonical_domain_cycle(),
                                            (1, k, k*l)), -1),
        k*l, lambda v: v[2], **realization)
    angular_radial_prism = _mapped(
        _prism_domain(_angular_cone(l), 1, k),
        k*l, lambda v: v[2], **realization)
    angular_filler = _mapped(angular_composition_filler_domain(k, l),
                             k*l, lambda _: Q(1), **realization)
    filler = _sum(radial_triangle, _scale(angular_radial_prism, -1), angular_filler)
    residual = composition_residual(k, l, **realization)
    assert old.boundary(filler) == old.chain_dictionary(residual)
    return filler


def triple_residual(k, l, m, **realization):
    """Closed actual four-chain measuring the two associative filler paths."""
    for power in (k, l, m): _positive_integer(power)
    result = _sum(four_filler(k*l, m, **realization),
                  _scale(four_filler(k, l, **realization), m),
                  _scale(four_filler(k, l*m, **realization), -1),
                  _scale(cover_push(four_filler(l, m, **realization), k), -1))
    assert not old.boundary(result)
    return result


def _construction(k, l, realization):
    filler = four_filler(k, l, **realization)
    residual = composition_residual(k, l, **realization)
    return {'cover_degrees': [k, l], 'composition_degree': k*l,
            'literal_boundary_formula': f'B_{k*l} - p_{k}#B_{l} - {l}*B_{k}',
            'actual_integral_four_chain': old.encode_chain(filler),
            'actual_closed_three_chain': old.encode_chain(residual),
            'full_actual_map_boundary_verified': True,
            'component_counts': {'radial_scalar_triangle': 0 if min(k,l) == 1 else 24,
                                 'angular_radial_prism': 0 if min(k,l) == 1 else 4*len(_angular_cone(l)),
                                 'angular_square_cone': 0 if min(k,l) == 1 else len(angular_composition_filler_domain(k,l))},
            'map_convention': 'interpolate u, positive exponent, phase; then evaluate the nonlinear sphere map and Segre',
            'pole_and_seam_guard': 'unnormalized constant caps retained; cancellation uses complete maps, constant poles and integer phase shifts',
            'authority': 'explicit integral singular four-chain with written product/prism/domain-cone proof; exact finite face verification',
            'formal_verification': False,
            'retained_Work2_guard': 'geometric singular C4 is distinct from the original retained Work2 complex with C4=0'}


def fixture(mode=MODES[0], cover_degrees=None, third_cover_degree=2,
            realization='first-ruling', normalization_powers=None,
            postcomposition_powers=None, ambiguity_multiple=1):
    if mode not in MODES: raise ValueError('reviewed higher-composition mode')
    return {'schema': SCHEMA, 'mode': mode,
            'cover_degrees': [2, 3] if cover_degrees is None else cover_degrees,
            'third_cover_degree': third_cover_degree,
            'realization': realization,
            'normalization_powers': [2, 3] if normalization_powers is None else normalization_powers,
            'postcomposition_powers': [2, 3] if postcomposition_powers is None else postcomposition_powers,
            'ambiguity_multiple': ambiguity_multiple,
            'coefficient': 'Z singular chains and Q algebraic maps embedded in C',
            'receiver': 'fixed smooth Segre quadric',
            'orientation': 'inherited 349 capped cycles',
            'chain_convention': 'unnormalized singular chains with actual map interpolation',
            'automatic_promotions': 0}


def receive_packet(packet):
    if type(packet) is not dict or packet.get('mode') not in MODES:
        raise ValueError('literal higher-composition packet')
    covers = packet.get('cover_degrees')
    if type(covers) is not list or len(covers) != 2:
        raise ValueError('two literal bounded cover degrees')
    k, l = (_input_power(v) for v in covers)
    m = _input_power(packet.get('third_cover_degree'))
    realization = _realization(packet.get('realization'), packet.get('normalization_powers'))
    post = packet.get('postcomposition_powers')
    if type(post) is not list or len(post) != 2:
        raise ValueError('two literal postcomposition powers')
    post = tuple(_input_power(v) for v in post)
    ambiguity = packet.get('ambiguity_multiple')
    if type(ambiguity) is not int or abs(ambiguity) > MAX_INPUT_POWER:
        raise ValueError('exact bounded signed integral ambient ambiguity multiple')
    expected = fixture(packet['mode'], covers, m, packet['realization'],
                       packet['normalization_powers'], list(post), ambiguity)
    if json.dumps(packet, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError('changed receiver, coefficient, orientation, convention or promotion flag')
    mode = packet['mode']
    if mode == MODES[0]:
        construction = _construction(k, l, realization)
    elif mode == MODES[1]:
        residual = triple_residual(k, l, m, **realization)
        construction = {'cover_degrees': [k, l, m],
                        'literal_formula': f'A_{{{k*l},{m}}}+{m}*A_{{{k},{l}}}-A_{{{k},{l*m}}}-p_{k}#A_{{{l},{m}}}',
                        'actual_closed_four_chain': old.encode_chain(residual),
                        'full_actual_map_boundary_zero': True,
                        'literal_strict_coherence': not bool(old.chain_dictionary(residual)),
                        'five_chain_status': 'existence through the actual P1 factor and H4(P1,Z)=0; no explicit five-chain producer',
                        'ambient_H4_guard': 'the quadric has H4=Z; vanishing here uses factorization through the named actual P1, not a general quadric H4 claim',
                        'formal_verification': False}
    elif mode == MODES[2]:
        filler = four_filler(k, l, **realization)
        residual = composition_residual(k, l, **realization)
        mapped = old._power_chain(filler, post)
        mapped_residual = old._power_chain(residual, post)
        assert old.boundary(mapped) == old.chain_dictionary(mapped_residual)
        # Postcomposition is literal: no replacement of parameterized cycles
        # by their Chow or homological multiplicities occurs in this mode.
        twice = old._power_chain(old._power_chain(filler, post), (l, k))
        direct = old._power_chain(filler, (post[0]*l, post[1]*k))
        assert twice == direct
        construction = {'actual_finite_map': old.actual_map(post),
                        'actual_integral_four_chain': old.encode_chain(mapped),
                        'actual_three_boundary': old.encode_chain(mapped_residual),
                        'literal_chain_map_boundary_verified': True,
                        'strict_double_postcomposition_verified': True,
                        'canonical_cycle_replacement': False,
                        'Chow_guard': 'this is actual singular-chain postcomposition; a rational function divisor is a separate realization'}
    else:
        filler = four_filler(k, l, **realization)
        residual = composition_residual(k, l, **realization)
        omega = fundamental_quadric_cycle()
        alternate = _sum(filler, _scale(omega, ambiguity))
        assert old.boundary(alternate) == old.chain_dictionary(residual)
        construction = {'actual_fundamental_quadric_four_cycle': old.encode_chain(omega),
                        'actual_alternate_four_filler': old.encode_chain(alternate),
                        'literal_boundary_unchanged': True,
                        'alternate_minus_chosen_integral_H4_coordinate': ambiguity,
                        'H4_quadric': 'Z generated by the actual oriented Segre product fundamental cycle',
                        'normalized_product_volume_pairing': 1,
                        'chosen_filler_factorization': 'the named actual P1 realization',
                        'ambient_choice_guard': 'a general ambient filler can differ by any integral fundamental-quadric class; the P1 factorization is a retained choice',
                        'same_first_ruling_cover_extensions': {
                            'maps': [f'f_({k},1)', f'f_({k},{k})'],
                            'restrictions_to_first_ruling': f'p_{k}',
                            'integral_H4_pushforward_degrees': [k, k*k],
                            'guard': 'equal restrictions on a ruling do not determine ambient top-dimensional transport'},
                        'formal_verification': False}
    return {'accepted': True, 'analysis': {'input': deepcopy(packet),
            'result': {'output_sort': OUTPUT_SORT, 'mode': mode,
                       'construction': construction, 'automatic_promotions': 0}},
            'automatic_promotions': 0}


def evidence():
    pairs = []
    for k in range(1, MAX_INPUT_POWER+1):
        for l in range(1, MAX_INPUT_POWER+1):
            for name in REALIZATIONS:
                realization = _realization(name, [2, 3])
                filler = four_filler(k, l, **realization)
                residual = composition_residual(k, l, **realization)
                pairs.append({'degrees': [k,l], 'realization': name,
                              'four_simplex_count': len(filler),
                              'closed_residual_three_simplex_count': len(residual),
                              'complete_map_boundary_verified': old.boundary(filler) == old.chain_dictionary(residual)})
    triples = []
    for degrees in ((2,2,2), (2,3,2), (3,2,3), (1,3,2), (8,7,6)):
        residual = triple_residual(*degrees, axis=0)
        triples.append({'degrees': list(degrees), 'four_simplex_count': len(residual),
                        'literal_nonzero_actual_map_classes': len(old.chain_dictionary(residual)),
                        'complete_map_boundary_zero': not bool(old.boundary(residual)),
                        'five_chain_emitted': False})
    return {'schema': 'Theory351IntegralHigherGeometryEvidence-v1',
            'code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
            'immutable_theory350_geometry_sha256': sha256((ROOT/'apoly/theory350_geometry.py').read_bytes()).hexdigest(),
            'automatic_promotions': 0,
            'first_origin': 'receiver-local product triangle, exponent prism and nested subdivision cone before mirrored source consumption',
            'bounded_pair_realization_checks': pairs, 'triple_checks': triples,
            'native_fixtures': {mode: receive_packet(fixture(mode))['analysis']['result'] for mode in MODES},
            'nonclaims': ['no global contraction of P1', 'no identification of equal target vertices with equal simplex maps',
                          'no missing-pole-cap cancellation', 'no native Work2 C4 cast',
                          'no explicit five-chain filler', 'no filtered Chow-period comparison square',
                          'no formal kernel verification']}


if __name__ == '__main__':
    (ROOT/'theory351-geometry-evidence.json').write_text(json.dumps(evidence(), indent=2, sort_keys=True)+'\n')
    print('PASS explicit integral four-fillers and literal higher-composition residuals')
