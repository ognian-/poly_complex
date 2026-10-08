"""Exact code-with-carries reconstruction in the pinned octic receiver.

This module builds only an advisory finite subgroup and native action.  It
does not promote atlas entries or claim a classification of all coset minima.
"""
import json
from collections import Counter
from itertools import combinations

from theory257_adjudication import ROOT, file_sha
from theory304_lattice import pack_matrix
from theory307_integral import load_inputs, dual_frame, binary_hex


def packed(M):
    return pack_matrix([list(map(int, row)) for row in M.rows()])


def binary_word(word, length, label):
    from sage.all import GF, vector
    if (type(word) not in (tuple, list) or len(word) != length or
            any(type(x) is not int or x not in (0, 1) for x in word)):
        raise ValueError(label + ' must be a literal binary word')
    return vector(GF(2), word)


def receiver():
    from sage.all import ZZ, GF, matrix
    Q, V, L, actions, binary_actions = load_inputs()
    E, R, H = dual_frame(Q)
    C = H.right_kernel().basis_matrix()
    # A is an exact binary right inverse for the syndrome map, fixed by
    # Sage's deterministic pivot-column convention; no approximate coercion.
    pivots = list(H.pivots())
    A = matrix(GF(2), 48, 4)
    inverse = H.matrix_from_columns(pivots).inverse()
    for i, row in zip(pivots, inverse.rows()):
        A[i, :] = row
    assert H * A == matrix.identity(GF(2), 4)
    W = matrix(ZZ, R * matrix(ZZ, C.transpose()))
    Jlift = matrix(ZZ, 2 * R * matrix(ZZ, A))
    lifts = W.augment(Jlift)
    B = matrix(GF(2), lifts)
    assert B.rank() == 48
    full = matrix(GF(2), L).solve_right(B)
    assert full[:12, :] == 0
    J = B[:, 44:]
    assert matrix(GF(2), 2 * R) == J * H
    return dict(Q=Q, E=E, R=R, H=H, C=C, A=A, W=W, Jlift=Jlift,
                lifts=lifts, B=B, J=J, full=full, L=L,
                actions=actions, binary_actions=binary_actions)


def reconstruct(data, tail, carry):
    """Return an actual twice-half-vector for (p,k), p in C, k in F2^4."""
    from sage.all import ZZ, vector, matrix
    p = binary_word(tail, 48, 'tail')
    k = binary_word(carry, 4, 'carry')
    if data['H'] * p != 0:
        raise ValueError('tail is outside the frame integrality code')
    v = data['R'] * (vector(ZZ, p) + 2 * matrix(ZZ, data['A']) * vector(ZZ, k))
    assert all(x in ZZ for x in v)
    return vector(ZZ, v)


def add_addresses(data, left, right):
    """The literal binary section has cocycle H(p AND q), not zero."""
    from sage.all import GF, vector
    p = binary_word(left[0], 48, 'left tail')
    q = binary_word(right[0], 48, 'right tail')
    k = binary_word(left[1], 4, 'left carry')
    l = binary_word(right[1], 4, 'right carry')
    if data['H'] * p != 0 or data['H'] * q != 0:
        raise ValueError('tail is outside the frame integrality code')
    carry = data['H'] * vector(GF(2), [a * b for a, b in zip(p, q)])
    return list(map(int, p + q)), list(map(int, k + l + carry))


def native_address(data, generator, tail, carry):
    from sage.all import ZZ, GF, vector, matrix
    if type(generator) is not int or generator not in range(3):
        raise ValueError('native adjacent generator index must be 0, 1, or 2')
    p = binary_word(tail, 48, 'tail')
    k = binary_word(carry, 4, 'carry')
    if data['H'] * p != 0:
        raise ValueError('tail is outside the frame integrality code')
    P = data['E'].transpose() * data['actions'][generator] * data['R']
    pnew = matrix(GF(2), P) * p
    sign_carry = vector(ZZ, (P * vector(ZZ, p) - vector(ZZ, pnew)) / 2)
    syndrome_action = data['H'] * matrix(GF(2), P) * data['A']
    knew = syndrome_action * k + data['H'] * vector(GF(2), sign_carry)
    return list(map(int, pnew)), list(map(int, knew))


def splitting_system(native_matrices):
    """Return M,b for D+VX=XU, X a 4 by 44 binary matrix.

    Variables are row-major X[a,j].  Equations are ordered by generator,
    carry row, then code column.  No division by the group order occurs.
    """
    from sage.all import GF, matrix, vector
    rows, rhs = [], []
    for N in native_matrices:
        U, D, V = N[:44, :44], N[44:, :44], N[44:, 44:]
        assert N[:44, 44:] == 0
        for a in range(4):
            for j in range(44):
                row = [0] * 176
                for b in range(4):
                    row[44 * b + j] ^= int(V[a, b])
                for t in range(44):
                    row[44 * a + t] ^= int(U[t, j])
                rows.append(row)
                rhs.append(D[a, j])
    return matrix(GF(2), rows), vector(GF(2), rhs)


def sharp_weight_distribution(H):
    """Exact syndrome/weight DP and subspace-poset inversion, no 2^44 loop."""
    syndromes = [sum(int(H[i, j]) << i for i in range(4)) for j in range(48)]
    subspaces = {frozenset([0])}
    pending = list(subspaces)
    while pending:
        U = pending.pop()
        for a in range(1, 16):
            V = U | frozenset(u ^ a for u in U)
            if V not in subspaces:
                subspaces.add(V)
                pending.append(V)
    ordered = sorted(subspaces, key=lambda U: (len(U), tuple(sorted(U))))
    assert len(ordered) == 67
    exact, receipts = {}, []
    by_rank = [[0] * 49 for _ in range(5)]
    for U in ordered:
        columns = [s for s in syndromes if s in U]
        states = {(0, 0): 1}
        for s in columns:
            new = dict(states)
            for (t, weight), number in states.items():
                key = (t ^ s, weight + 1)
                new[key] = new.get(key, 0) + number
            states = new
        contained = [states.get((0, w), 0) for w in range(49)]
        spanning = list(contained)
        for V, counts in exact.items():
            if V < U:
                spanning = [a - b for a, b in zip(spanning, counts)]
        assert all(a >= 0 for a in spanning)
        dimension = len(U).bit_length() - 1
        exact[U] = spanning
        by_rank[dimension] = [a + b for a, b in zip(by_rank[dimension], spanning)]
        receipts.append({'syndrome_subspace_words': sorted(U), 'dimension': dimension,
                         'allowed_column_count': len(columns),
                         'supported_codeword_count': str(sum(contained)),
                         'exact_support_span_codeword_count': str(sum(spanning))})
    code_weights = [sum(by_rank[r][w] for r in range(5)) for w in range(49)]
    sharp_weights = [sum(2 ** r * by_rank[r][w] for r in range(5)) for w in range(49)]
    assert sum(code_weights) == 2 ** 44
    assert sharp_weights[:3] == [1, 0, 144]
    return {'method': 'syndrome/weight dynamic program on all 67 F2^4 subspaces, then exact poset inversion',
            'subspace_receipts': receipts,
            'codeword_count_by_support_syndrome_rank_and_weight': by_rank,
            'code_weight_enumerator': code_weights,
            'sharp_coset_count_by_tail_weight': sharp_weights,
            'sharp_coset_count': str(sum(sharp_weights)),
            'frame_classes_not_attaining_tail_bound': str(2 ** 48 - sum(sharp_weights)),
            'norm_for_weight_w': '4w'}


def norm_compatible_splitting_system(M, b, H, C):
    """Necessary sharp-attainment conditions on the 44 fixed code-basis words.

    The orthogonal annihilator of image(H_support(c_j)) must kill X[:,j].
    These are necessary, not declared sufficient for all codewords.
    """
    from sage.all import GF, matrix, vector
    rows, labels = [], []
    for j, p in enumerate(C.rows()):
        support = [i for i, x in enumerate(p) if x]
        annihilator = H.matrix_from_columns(support).left_kernel().basis_matrix()
        for y in annihilator.rows():
            row = [0] * 176
            for a in range(4):
                row[44 * a + j] = y[a]
            rows.append(row)
            labels.append({'code_basis_index': j, 'support_syndrome_annihilator': list(map(int, y))})
    return M.stack(matrix(GF(2), rows)), vector(GF(2), list(b) + [0] * len(rows)), labels


def build():
    from sage.all import ZZ, GF, matrix, vector
    data = receiver()
    Q, E, R, H, C = [data[key] for key in ('Q', 'E', 'R', 'H', 'C')]
    B, J, full = [data[key] for key in ('B', 'J', 'full')]
    pair_packets, carry_columns = [], []
    for i, j in combinations(range(44), 2):
        p, q = C.row(i), C.row(j)
        meet = vector(GF(2), [a * b for a, b in zip(p, q)])
        carry = H * meet
        if not carry:
            continue
        if not carry_columns or matrix(GF(2), carry_columns + [carry]).rank() > len(carry_columns):
            carry_columns.append(carry)
            p_int, q_int = vector(ZZ, p), vector(ZZ, q)
            xor_int = vector(ZZ, p + q)
            assert R * (p_int + q_int - xor_int) == 2 * R * vector(ZZ, meet)
            pair_packets.append({'code_basis_pair': [i, j], 'carry_syndrome': list(map(int, carry)),
                                 'full_parity_word_hex': binary_hex(J * carry)})
        if len(carry_columns) == 4:
            break
    assert len(carry_columns) == 4
    native_packets, native_matrices = [], []
    for g, (S, A_native) in enumerate(zip(data['actions'], data['binary_actions'])):
        P = matrix(ZZ, E.transpose() * S * R)
        assert S * R == R * P and E.transpose() * S == P * E.transpose()
        assert S.transpose() * Q * S == Q
        N = B.solve_right(matrix(GF(2), S) * B)
        assert A_native * full == full * N
        assert N[:44, 44:] == 0
        assert C.transpose() * N[:44, :44] == matrix(GF(2), P) * C.transpose()
        assert N[44:, 44:] * H == H * matrix(GF(2), P)
        native_matrices.append(N)
        # Literal-section sign carry is linear on C, despite the nonlinear
        # change from literal-section to an additive group basis.
        sign_columns = []
        for p in C.rows():
            pnew = matrix(GF(2), P) * p
            t = vector(ZZ, (P * vector(ZZ, p) - vector(ZZ, pnew)) / 2)
            sign_columns.append(H * vector(GF(2), t))
        native_packets.append({'generator_index': g, 'frame_signed_permutation': packed(P),
                               'subgroup_column_action': packed(N),
                               'syndrome_column_action': packed(N[44:, 44:]),
                               'literal_section_sign_carry_on_code_basis': packed(matrix(GF(2), sign_columns).transpose()),
                               'literal_section_sign_carry_rank': int(matrix(GF(2), sign_columns).rank())})
    I = matrix.identity(GF(2), 48)
    assert all(N * N == I for N in native_matrices)
    assert (native_matrices[0] * native_matrices[1]) ** 3 == I
    assert (native_matrices[1] * native_matrices[2]) ** 3 == I
    assert native_matrices[0] * native_matrices[2] == native_matrices[2] * native_matrices[0]
    closure = {tuple(I.list()): I}
    queue = [I]
    while queue:
        current = queue.pop()
        for N in native_matrices:
            new = current * N
            key = tuple(new.list())
            if key not in closure:
                closure[key] = new
                queue.append(new)
    M, b = splitting_system(native_matrices)
    rank, augmented_rank = M.rank(), M.augment(matrix(GF(2), len(b), 1, list(b))).rank()
    splitting = {'equations': int(M.nrows()), 'variables': int(M.ncols()),
                 'coefficient_rank': int(rank), 'augmented_rank': int(augmented_rank),
                 'equivariantly_split': rank == augmented_rank,
                 'variable_order': 'row-major X[a,j], 4 by 44',
                 'equation_order': 'generator, carry row a, code column j',
                 'equation_rule': 'D+VX=XU for native subgroup blocks [[U,0],[D,V]]'}
    if rank == augmented_rank:
        solution = M.solve_right(b)
        assert M * solution == b
        X = matrix(GF(2), 4, 44, list(solution))
        splitting['splitting_matrix'] = packed(X)
        splitting['space_of_splittings_dimension'] = int(M.ncols() - rank)
        split_lifts = data['W'] + data['Jlift'] * matrix(ZZ, X)
        split_B = matrix(GF(2), split_lifts)
        split_full = matrix(GF(2), data['L']).solve_right(split_B)
        assert split_B.rank() == 44 and split_full[:12, :] == 0
        split_corrections = []
        for S, N in zip(data['actions'], native_matrices):
            U = N[:44, :44]
            assert matrix(GF(2), S) * split_B == split_B * U
            correction = (S * split_lifts - split_lifts * matrix(ZZ, U)) / 2
            assert all(x in ZZ for x in correction.list())
            split_corrections.append(packed(matrix(ZZ, correction)))
        splitting['native_stable_section_twice_half_vector_basis'] = packed(split_lifts)
        splitting['native_stable_section_full_175_embedding'] = packed(split_B)
        splitting['native_stable_section_full_123_embedding'] = packed(split_full)
        splitting['native_stable_section_integral_corrections'] = split_corrections
        splitting['metric_neutrality_claimed'] = False
        for j, p in enumerate(C.rows()):
            support = [i for i, value in enumerate(p) if value]
            if X.column(j) not in H.matrix_from_columns(support).column_space():
                v = split_lifts.column(j)
                splitting['chosen_split_section_strict_norm_gap'] = {
                    'code_basis_index': j, 'tail_support': support,
                    'carry_syndrome': list(map(int, X.column(j))),
                    'sharp_tail_stratum_minimum': 4 * len(support),
                    'split_class_lower_bound': 4 * len(support) + 2,
                    'split_class_explicit_upper_bound': int(v * Q * v / 4),
                    'full_123_word_hex': binary_hex(split_full.column(j))}
                break
    else:
        obstruction = next(y for y in M.left_kernel().basis() if y * b)
        assert obstruction * M == 0 and obstruction * b == 1
        splitting['left_kernel_contradiction_hex'] = binary_hex(obstruction)
        splitting['left_kernel_contradiction_weight'] = sum(map(int, obstruction))
    norm_M, norm_b, norm_labels = norm_compatible_splitting_system(M, b, H, C)
    norm_rank = norm_M.rank()
    norm_augmented_rank = norm_M.augment(matrix(GF(2), len(norm_b), 1, list(norm_b))).rank()
    assert norm_augmented_rank == norm_rank + 1
    norm_obstruction = next(y for y in norm_M.left_kernel().basis() if y * norm_b)
    assert norm_obstruction * norm_M == 0 and norm_obstruction * norm_b == 1
    norm_splitting = {
        'equations': int(norm_M.nrows()), 'variables': int(norm_M.ncols()),
        'native_equivariance_equations': int(M.nrows()),
        'sharp_basis_attainment_equations': len(norm_labels),
        'sharp_equation_labels': norm_labels,
        'coefficient_rank': int(norm_rank), 'augmented_rank': int(norm_augmented_rank),
        'left_kernel_contradiction_hex': binary_hex(norm_obstruction),
        'left_kernel_contradiction_weight': sum(map(int, norm_obstruction)),
        'equivariant_additive_all_sharp_section_exists': False,
        'scope': 'No S4-equivariant F2-linear section C44 -> F48 attains the frame bound on every codeword; already impossible on these44 basis words.',
        'nonlinear_native_section_obstructed': False,
        'unrestricted_nonequivariant_sharp_linear_section_obstructed': False}
    tail = matrix(GF(2), E.transpose() * data['L'][:, 12:])
    zero_tail = tail.right_kernel().basis_matrix()
    assert tail.rank() == 48 and zero_tail.rank() == 63
    carry_radical = full[12:, 44:]
    assert tail * carry_radical == 0 and carry_radical.rank() == 4
    # Extend these four carry directions to all 63 zero-tail directions,
    # retaining a concrete 59-dimensional residual complement, not deleting it.
    residual_rows = []
    accumulated = carry_radical.transpose()
    for row in zero_tail.rows():
        trial = accumulated.stack(matrix(GF(2), [row]))
        if trial.rank() > accumulated.rank():
            residual_rows.append(row)
            accumulated = trial
    assert len(residual_rows) == 59 and accumulated.rank() == 63
    # A minimal-support exact hostile against universal sharp-bound claims:
    # the support {i,j} has one-dimensional sign carry span, not all four.
    i, j = next((i, j) for i, j in combinations(range(48), 2) if H.column(i) == H.column(j))
    p = [int(t in (i, j)) for t in range(48)]
    allowed = H.matrix_from_columns([i, j]).column_space()
    k = next(vector(GF(2), [(n >> t) & 1 for t in range(4)]) for n in range(1, 16)
             if vector(GF(2), [(n >> t) & 1 for t in range(4)]) not in allowed)
    v = reconstruct(data, p, list(map(int, k)))
    a = matrix(GF(2), data['L']).solve_right(vector(GF(2), v))
    upper = int(v * Q * v / 4)
    assert not any(a[:12]) and upper >= 10
    sources = ('theory304-integral-lattice.json', 'theory305-integral.json',
               'theory305-quadratic-quotient.json', 'theory306-integral.json',
               'theory307-integral.json', 'apoly/theory307_integral.py')
    return {
        'schema': 'Theory308ExactCodeCarryReconstruction-v1',
        'baseline': 'bb98b7ce939f06e44336e30786961497075bd31a',
        'sources': [{'path': path, 'sha256': file_sha(ROOT / path)} for path in sources],
        'producer': {'path': 'apoly/theory308_integral.py', 'sha256': file_sha(ROOT / 'apoly/theory308_integral.py')},
        'automatic_promotions': 0,
        'authority': 'receiver-local exact reconstruction, native action, and finite linear obstruction; advisory pending main adjudication',
        'frame_subgroup': {
            'dimension': 48, 'class_count': str(2 ** 48),
            'binary_section_dimension': 44, 'tail_kernel_dimension': 4,
            'parity_check_matrix': packed(H), 'code_basis': packed(C),
            'syndrome_right_inverse': packed(data['A']),
            'twice_half_vector_basis': packed(data['lifts']),
            'full_175_parity_embedding': packed(B),
            'full_123_quotient_radical_embedding': packed(full),
            'carry_embedding_175': packed(J),
            'tail_matrix_in_subgroup_basis': packed(matrix(GF(2), E.transpose() * B)),
            'all_classes_in_full_radical': True,
            'generated_by_literal_binary_section': True,
            'generation_carry_witnesses': pair_packets,
            'presentation': 'Lambda/2Lambda, Lambda={w in Z^48 : H(w mod2)=0}, w maps to Rw/2+N',
            'literal_address': '(p,k) maps to Rp/2 + R A k + N, p in C, k in F2^4',
            'addition_rule': '(p,k)+(q,l)=(p xor q,k xor l xor H(p AND q))',
            'literal_binary_section_is_subgroup': False,
            'abstract_abelian_extension_splits': True},
        'native_generator_receipts': native_packets,
        'native_image_order': len(closure),
        'native_literal_address_rule': 'pprime=(P mod2)p; kprime=V k+H((Pp-pprime)/2 mod2)',
        'native_equivariant_splitting': splitting,
        'native_sharp_norm_splitting_obstruction': norm_splitting,
        'full_radical_residual': {
            'radical_dimension': 111, 'tail_rank': 48,
            'zero_tail_dimension': 63, 'carry_dimension': 4,
            'zero_tail_mod_carry_dimension': 59,
            'tail_projection_matrix': packed(tail),
            'all_63_zero_tail_basis': packed(zero_tail),
            'carry_embedding_radical': packed(carry_radical),
            'residual_59_complement_basis': packed(matrix(GF(2), residual_rows)),
            'complement_is_asserted_native_stable': False},
        'sharp_norm_fibers': {
            'rule': 'For p in C, precisely 2^rank(H_support(p)) full radical classes attain 4 wt(p); they are (p,k) with k in image(H_support(p)).',
            'equality_characterization': 'Every equality representative is Rw/2 with w a signed binary word supported exactly on support(p).',
            'other_same_tail_classes_lower_bound': '4 wt(p)+2, except zero class already counted at p=0',
            'noncode_tail_lower_bound': '4 wt(p)+2',
            'zero_tail_equality_class_count': 1,
            'weight_two_support_count': 72,
            'weight_two_equality_classes_per_support': 2,
            'weight_two_frame_classes_per_support': 16,
            'weight_two_nonattaining_frame_classes_per_support': 14,
            'weight_two_total_radical_classes_per_support': str(2 ** 63),
            'weight_two_minimum_eight_classes': 144,
            'full_radical_minimum_eight_classification_claimed': False,
            'exact_sharp_fiber_enumeration': sharp_weight_distribution(H),
            'same_tail_strict_gap_hostile': {
                'tail_support': [i, j], 'carry_syndrome': list(map(int, k)),
                'full_123_word_hex': binary_hex(a), 'twice_witness': list(map(int, v)),
                'proved_lower_bound': 10, 'explicit_upper_bound': upper}},
        'guards': {'exact_coefficient_field': 'ZZ, QQ, and GF(2) only',
                   'ambient_saturation_proved': False, 'all_radical_minima_classified': False,
                   'new_algebraic_cycles_constructed': False,
                   'integral_orthogonal_lattice_splitting_claimed': False,
                   'native_stability_of_chosen_59_complement_claimed': False},
    }


if __name__ == '__main__':
    print(json.dumps(build(), sort_keys=True, indent=2))
