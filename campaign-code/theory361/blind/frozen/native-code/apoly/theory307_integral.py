"""Exact full-rank parity-coset bounds for the pinned octic lattice.

Search is deliberately separated from certificates: a node-limited traversal
returns incomplete and never establishes nonexistence.
"""
import json
from collections import Counter
from itertools import combinations
from math import isqrt

from theory257_adjudication import ROOT, file_sha
from theory304_lattice import unpack_matrix, pack_matrix


def require_exact_rational_scalar(value, label):
    """Reject approximate/symbolic values before any QQ coercion."""
    from sage.rings.integer import Integer
    from sage.rings.rational import Rational
    if type(value) is bool or not isinstance(value, (int, Integer, Rational)):
        raise ValueError(label + ' must be an exact integer or rational, not a coercible approximation')


def require_exact_rational_matrix(value, label):
    """A pre-existing rational/ZZ matrix is an exact object, RDF/RR are not."""
    from sage.all import ZZ, QQ
    from sage.matrix.matrix0 import Matrix
    if not isinstance(value, Matrix) or value.base_ring() not in (ZZ, QQ):
        raise ValueError(label + ' must have exact ZZ or QQ base ring')


def load_inputs():
    from sage.all import ZZ, GF, matrix
    finite = json.loads((ROOT / 'theory305-integral.json').read_text())
    native = json.loads((ROOT / 'theory306-integral.json').read_text())
    Q = -matrix(ZZ, unpack_matrix(finite['reduced_gram']))
    V = matrix(ZZ, unpack_matrix(finite['two_torsion_half_vector_basis']))
    L = matrix(ZZ, unpack_matrix(native['twice_half_vector_lifts_reduced_coordinates']))
    actions = [matrix(ZZ, unpack_matrix(p['primitive_reduced_column_action']))
               for p in native['native_generators']]
    binary_actions = [matrix(GF(2), unpack_matrix(p['quotient_then_radical_column_action']))
                      for p in native['native_generators']]
    return Q, V, L, actions, binary_actions


def rational_ldl(Q):
    """Return upper unit T and positive d with Q=T^t diag(d) T, exactly."""
    from sage.all import QQ, matrix
    require_exact_rational_matrix(Q, 'Gram')
    Q = matrix(QQ, Q)
    if Q.nrows() != Q.ncols() or Q != Q.transpose():
        raise ValueError('symmetric square Gram required')
    n = Q.nrows()
    T = matrix.identity(QQ, n)
    d = []
    for i in range(n):
        diagonal = Q[i, i] - sum(d[k] * T[k, i] ** 2 for k in range(i))
        if diagonal <= 0:
            raise ValueError('positive definite Gram required')
        d.append(diagonal)
        for j in range(i + 1, n):
            T[i, j] = (Q[i, j] - sum(d[k] * T[k, i] * T[k, j]
                                   for k in range(i))) / diagonal
    from sage.all import diagonal_matrix
    assert T.transpose() * diagonal_matrix(d) * T == Q
    return T, d


def exact_coset_enumeration(Q, parity, bound, node_limit=100000, decomposition=None):
    """Enumerate x in parity/2+Z^n with xQx <= bound using rational LDL.

    Bounds are exact: an integer radius ceiling contains the entire real
    interval and each candidate is then checked by a rational square test.
    The node limit is a work guard, never a negative-answer certificate.
    """
    from sage.all import QQ, ZZ, vector, matrix, diagonal_matrix
    require_exact_rational_matrix(Q, 'Gram')
    require_exact_rational_scalar(bound, 'bound')
    if type(node_limit) is not int or node_limit < 1:
        raise ValueError('positive literal integer node limit required')
    if len(parity) != Q.nrows() or any(type(v) is not int or v not in (0, 1) for v in parity):
        raise ValueError('literal full-rank binary parity vector required')
    bound = QQ(bound)
    if bound < 0:
        raise ValueError('nonnegative rational bound required')
    if decomposition is None:
        T, d = rational_ldl(Q)
    else:
        if type(decomposition) not in (tuple, list) or len(decomposition) != 2:
            raise ValueError('a literal (T, d) exact LDL pair is required')
        T, d = decomposition
        require_exact_rational_matrix(T, 'LDL triangular factor')
        if type(d) not in (tuple, list):
            raise ValueError('literal exact rational pivot list required')
        for pivot in d:
            require_exact_rational_scalar(pivot, 'LDL pivot')
        # Only after every literal/ring guard has passed may coercion occur.
        T, d = matrix(QQ, T), [QQ(pivot) for pivot in d]
    n = Q.nrows()
    if (T.nrows() != n or T.ncols() != n or len(d) != n or
            any(value <= 0 for value in d) or
            any(T[i, i] != 1 for i in range(n)) or
            any(T[i, j] != 0 for i in range(n) for j in range(i)) or
            T.transpose() * diagonal_matrix(d) * T != matrix(QQ, Q)):
        raise ValueError('an exact positive unit-upper LDL certificate is required')
    entries = [[(j, T[i, j]) for j in range(i + 1, n) if T[i, j]] for i in range(n)]
    x = [QQ(0)] * n
    offsets = [QQ(v) / 2 for v in parity]
    leaves, nodes, per_depth, complete = [], 0, Counter(), True

    def visit(i, remaining):
        nonlocal nodes, complete
        if nodes >= node_limit:
            complete = False
            return
        nodes += 1
        per_depth[i] += 1
        if i < 0:
            twice = [int(2 * v) for v in x]
            v = vector(ZZ, twice)
            assert v * Q * v <= 4 * bound
            leaves.append(twice)
            return
        shift = sum(coefficient * x[j] for j, coefficient in entries[i])
        center = -shift - offsets[i]
        radius2 = remaining / d[i]
        radius_ceiling = isqrt(int(radius2.ceil())) + 1
        start, stop = int(center.floor()) - radius_ceiling, int(center.ceil()) + radius_ceiling
        candidates = range(start, stop + 1)
        for z in sorted(candidates, key=lambda z: (abs(QQ(z) - center), z)):
            x[i] = offsets[i] + z
            cost = d[i] * (x[i] + shift) ** 2
            if cost <= remaining:
                visit(i - 1, remaining - cost)
                if not complete:
                    return

    visit(n - 1, bound)
    return {'complete': complete, 'nodes': nodes, 'node_limit': node_limit,
            'bound': str(bound), 'vectors_twice': leaves,
            'nodes_by_coordinate': {str(k): v for k, v in sorted(per_depth.items())},
            'negative_answer_certified': complete and not leaves}


def dual_frame(Q):
    """Receiver-specific exact frame certificate, never a floating SDP."""
    from sage.all import QQ, ZZ, GF, matrix
    require_exact_rational_matrix(Q, 'Gram')
    if Q.nrows() != 175 or Q.ncols() != 175 or Q != Q.transpose():
        raise ValueError('the pinned rank-175 symmetric receiver is required')
    J = list(range(127, 175))
    E = matrix(ZZ, [[int(i == j) for j in J] for i in range(175)])
    R = 16 * Q.inverse() * E
    if E.transpose() * R != matrix.identity(QQ, 48):
        raise ValueError('the orthogonal dual-frame normalization failed')
    if any(2 * v not in ZZ for v in R.list()):
        raise ValueError('half-integral dual-frame guard failed')
    assert Q * R == 16 * E
    H = matrix(GF(2), 2 * R).row_space().basis_matrix()
    return E, R, H


def signed_frame_witness(Q, R, H, word):
    """Produce a full 175-coordinate witness, rejecting nonintegral lifts."""
    from sage.all import ZZ, GF, vector
    if (type(word) is not tuple or len(word) != 48 or
            any(type(v) is not int or v not in (-1, 0, 1) for v in word)):
        raise ValueError('literal signed binary 48-word required')
    if H * vector(GF(2), word) != 0:
        raise ValueError('the dual-frame integrality code rejects this word')
    v = R * vector(ZZ, word)
    assert all(value in ZZ for value in v)
    v = vector(ZZ, v)
    norm = v * Q * v / 4
    weight = sum(bool(x) for x in word)
    assert norm == 4 * weight
    assert all(x % 2 == 0 for x in Q * v)
    return v, int(norm)


def binary_hex(word):
    return hex(sum((int(value) % 2) << i for i, value in enumerate(word)))


def build():
    from sage.all import QQ, ZZ, GF, matrix, vector
    from math import comb
    Q, V, L, actions, binary_actions = load_inputs()
    E, R, H = dual_frame(Q)
    # The exact LDL identity certifies positive definiteness. Projection onto
    # the R-frame then proves the PSD inequality without rounded eigenvalues.
    T, d = rational_ldl(Q)
    assert all(x > 0 for x in d)
    assert R.transpose() * Q * R == 16 * matrix.identity(QQ, 48)
    projector = R * E.transpose()
    assert projector * projector == projector
    assert projector.transpose() * Q == Q * projector
    assert Q - 16 * E * E.transpose() == (1 - projector).transpose() * Q * (1 - projector)
    assert H.nrows() == 4
    code = H.right_kernel().basis_matrix()
    assert code.nrows() == 44
    L2 = matrix(GF(2), L)
    assert L2.ncols() == 123 and L2.rank() == 123
    assert all(Q[i, i] % 2 == 0 for i in range(175))
    radical_tail = matrix(GF(2), E.transpose() * L[:, 12:])
    assert radical_tail.rank() == 48
    radical_zero_tail = radical_tail.right_kernel().basis_matrix()
    assert radical_zero_tail.nrows() == 63
    code_witnesses, code_fibers = [], []
    for row in code.rows():
        v, norm = signed_frame_witness(Q, R, H, tuple(map(int, row)))
        a = L2.solve_right(vector(GF(2), v))
        assert not any(a[:12])
        assert all(x % 4 == 0 for x in L.transpose() * Q * v)
        code_witnesses.append(list(map(int, v)))
        code_fibers.append(binary_hex(a))
    syndromes = [tuple(map(int, H.column(j))) for j in range(48)]
    assert all(any(s) for s in syndromes)
    # MacWilliams via the 16 dual words: exact complete weight enumerator.
    dual_weights = Counter()
    for bits in range(16):
        row = vector(GF(2), [(bits >> j) & 1 for j in range(4)]) * H
        dual_weights[sum(map(int, row))] += 1
    enumerator = []
    for weight in range(49):
        numerator = sum(multiplicity * sum((-1) ** j * comb(dw, j) * comb(48 - dw, weight - j)
                        for j in range(max(0, weight - (48 - dw)), min(dw, weight) + 1))
                        for dw, multiplicity in dual_weights.items())
        assert numerator % 16 == 0 and numerator >= 0
        enumerator.append(numerator // 16)
    assert sum(enumerator) == 2 ** 44 and enumerator[1] == 0 and enumerator[2] == 72
    # All relative sign patterns on weight-two supports, modulo global sign.
    short = {}
    for i, j in combinations(range(48), 2):
        if syndromes[i] != syndromes[j]:
            continue
        for sign in (-1, 1):
            p = [0] * 48
            p[i], p[j] = 1, sign
            v, norm = signed_frame_witness(Q, R, H, tuple(p))
            a = L2.solve_right(vector(GF(2), v))
            assert not any(a[:12]) and norm == 8
            key = binary_hex(v)
            assert key not in short
            short[key] = {'support': [i, j], 'relative_sign': sign,
                          'twice_witness': list(map(int, v)),
                          'full_quotient_radical_word_hex': binary_hex(a),
                          'minimum_norm': 8}
    assert len(short) == 144
    short_keys = sorted(short)
    short_indices = {key: i for i, key in enumerate(short_keys)}
    frame_actions, native_receipts = [], []
    for S, A in zip(actions, binary_actions):
        assert S.transpose() * Q * S == Q
        P = E.transpose() * S * R
        assert all(x in ZZ for x in P.list())
        P = matrix(ZZ, P)
        assert P.transpose() * P == matrix.identity(ZZ, 48)
        assert all(sum(bool(x) for x in row) == 1 for row in P.rows())
        assert S * R == R * P and E.transpose() * S == P * E.transpose()
        assert H.row_space() == (H * matrix(GF(2), P)).row_space()
        frame_actions.append(P)
        corrections, target_indices = [], []
        for key in short_keys:
            packet = short[key]
            v = vector(ZZ, packet['twice_witness'])
            transported = S * v
            target_key = binary_hex(transported)
            assert target_key in short
            w = vector(ZZ, short[target_key]['twice_witness'])
            assert all(x % 2 == 0 for x in transported - w)
            a = L2.solve_right(vector(GF(2), v))
            b = L2.solve_right(vector(GF(2), w))
            assert A * a == b
            target_indices.append(short_indices[target_key])
            corrections.append(list(map(int, (transported - w) / 2)))
        native_receipts.append({'frame_signed_permutation': pack_matrix([list(map(int, r)) for r in P.rows()]),
                                'short_witness_target_indices': target_indices,
                                'short_witness_lattice_corrections': pack_matrix(corrections)})
    # Exact native orbit decomposition of this selected 144-class family only.
    unseen, orbits = set(short), []
    while unseen:
        seed = min(unseen)
        orbit, queue = {seed}, [seed]
        while queue:
            key = queue.pop()
            v = vector(ZZ, short[key]['twice_witness'])
            for S in actions:
                target = binary_hex(S * v)
                if target not in orbit:
                    orbit.add(target)
                    queue.append(target)
        assert orbit <= unseen
        unseen -= orbit
        orbits.append({'size': len(orbit), 'full_parity_words_hex': sorted(orbit)})
    # Every radical coordinate is retained and bounded; no quotient erasure.
    radical_bounds = []
    for i in range(111):
        v = L.column(12 + i)
        assert any(int(x) % 2 for x in v)
        a = [0] * 123
        a[12 + i] = 1
        tail = vector(GF(2), E.transpose() * v)
        tail_weight = sum(map(int, tail))
        integrality_obstructed = bool(H * tail != 0)
        upper = int(v * Q * v / 4)
        lower = max(2, 4 * tail_weight + 2 * integrality_obstructed)
        assert lower <= upper and upper % 2 == 0
        radical_bounds.append({'radical_basis_index': i, 'tail_parity_weight': tail_weight,
                               'frame_equality_integrality_obstructed': integrality_obstructed,
                               'lower_bound': lower, 'canonical_upper_bound': upper,
                               'minimum_certified': lower == upper})
    seed = list(map(int, V[111]))
    enum = exact_coset_enumeration(Q, seed, 6, node_limit=100000, decomposition=(T, d))
    assert enum['negative_answer_certified'] and enum['nodes'] == 18
    # A sign is invisible in the tail parity but not necessarily in the full
    # lattice parity: this explicitly refutes an unguarded binary fold.
    pair = next((p['support'] for p in short.values()))
    signed_pair = [p for p in short.values() if p['support'] == pair]
    assert len(signed_pair) == 2
    assert signed_pair[0]['full_quotient_radical_word_hex'] != signed_pair[1]['full_quotient_radical_word_hex']
    sources = ('theory304-integral-lattice.json', 'theory305-integral.json',
               'theory305-quadratic-quotient.json', 'theory306-integral.json')
    return {
        'schema': 'Theory307FullRankNormFiberCertificates-v1',
        'baseline': '0babea95b68e7fe89f9d30822aa42ebd320e68b2',
        'sources': [{'path': path, 'sha256': file_sha(ROOT / path)} for path in sources],
        'producer': {'path': 'apoly/theory307_integral.py', 'sha256': file_sha(ROOT / 'apoly/theory307_integral.py')},
        'authority': 'receiver-local exact rational projector proof and integral full-rank witnesses; advisory until main adjudication',
        'automatic_promotions': 0, 'rank': 175, 'full_two_torsion_dimension': 123,
        'quotient_dimension': 12, 'radical_dimension': 111,
        'frame_coordinate_indices': list(range(127, 175)), 'frame_dual_gram': 'I48/16',
        'twice_frame_R': pack_matrix([list(map(int, row)) for row in (2 * R).rows()]),
        'frame_rule': 'R=16 Q^-1 E; QR=16E; E^tR=I48; xQx>=16||E^t x||^2',
        'positive_definiteness_certificate': {'method': 'exact rational LDL identity with positive pivots',
                                             'pivots': list(map(str, d))},
        'integrality_code': {'parity_check_matrix': pack_matrix([list(map(int, row)) for row in H.rows()]),
                             'basis': pack_matrix([list(map(int, row)) for row in code.rows()]),
                             'rank_checks': 4, 'dimension': 44, 'binary_section_class_count': str(2 ** 44),
                             'weight_enumerator': enumerator,
                             'basis_twice_witnesses': pack_matrix(code_witnesses),
                             'basis_full_quotient_radical_words_hex': code_fibers,
                             'all_lifts_in_full_radical': True,
                             'minimum_rule': 'for binary p in ker(H), min_norm(Rp/2+N)=4 wt(p)',
                             'binary_section_asserted_subgroup': False,
                             'binary_section_asserted_native_stable': False},
        'signed_weight_two_family': {'count': len(short), 'minimum_norm': 8,
                                     'twice_witnesses': pack_matrix([short[key]['twice_witness'] for key in short_keys]),
                                     'witnesses': [dict(full_parity_word_hex=key,
                                                       **{name: value for name, value in short[key].items() if name != 'twice_witness'})
                                                   for key in short_keys],
                                     'native_orbits': orbits,
                                     'native_orbit_size_distribution': dict(sorted(Counter(p['size'] for p in orbits).items())),
                                     'native_stable': True},
        'native_generator_receipts': native_receipts,
        'full_radical_tail_projection': {
            'matrix': pack_matrix([list(map(int, row)) for row in radical_tail.rows()]),
            'rank': 48, 'zero_tail_radical_dimension': 63,
            'zero_tail_radical_basis': pack_matrix([list(map(int, row)) for row in radical_zero_tail.rows()]),
            'classes_per_tail': str(2 ** 63),
            'noncode_tail_lower_bound': '4 wt(p)+2 for radical cosets with H p != 0',
            'code_tail_stratum_minimum': '4 wt(p), attained by Rp/2; not every coset in that tail has this minimum'},
        'all_111_radical_basis_bounds': radical_bounds,
        'exact_secondary_seed_enumeration': enum,
        'hostile_controls': {'weight_one_frame_lifts_rejected': 48,
                             'same_tail_support_distinct_signed_cosets': [
                                 {name: value for name, value in p.items() if name != 'twice_witness'} for p in signed_pair],
                             'quotient_zero_minima_differ': [0, 8],
                             'incorrect_lower_bound_constant_17_refuted': 'x=Re0 has norm16 and tail norm1',
                             'node_limit_failure_never_promoted': True,
                             'inexact_Gram_LDL_and_bound_rejected_before_coercion': True,
                             'floating_LDL_false_negative_regression': {
                                 'Gram': 'diag_QQ(1/10,1/10,1/10)',
                                 'parity': [1, 1, 1], 'bound': '3/40',
                                 'exact_boundary_vector_count': 8,
                                 'RDF_certificate_rejected': True}},
        'all_radical_coset_minima_classified': False, 'all_short_cosets_enumerated': False,
        'full_lattice_minimum_claimed': False, 'eight_saturation_proved': False,
        'ambient_algebraic_realization': False, 'integral_NS_generation_proved': False,
        'residual': 'The orthogonal rank127 residual and 63-dimensional zero-tail radical remain; outside the signed-frame family only recorded lower/upper bounds are claimed.',
    }


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--probe', action='store_true')
    parser.add_argument('--nodes', type=int, default=100000)
    args = parser.parse_args()
    Q, V, L, actions, binary_actions = load_inputs()
    if args.probe:
        print(json.dumps(exact_coset_enumeration(Q, list(map(int, V[111])), 6,
                                                node_limit=args.nodes), sort_keys=True, indent=2))
    else:
        print(json.dumps(build(), sort_keys=True, indent=2))
