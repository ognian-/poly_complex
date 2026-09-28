"""Exact native stabilizer-fixed sharp-fiber analysis for Theory309.

The finite group and sign carries are reconstructed from actual 175-coordinate
isometries.  No affine action is replaced by its linear quotient.
"""
import json
from collections import Counter
from itertools import combinations

from theory257_adjudication import ROOT, file_sha
from theory308_integral import receiver, packed as old_packed, binary_word, reconstruct
from theory307_integral import binary_hex


def packed(M):
    """Preserve empty matrix dimensions omitted by the older row packer."""
    if M.nrows():
        return old_packed(M)
    import base64
    import zlib
    from hashlib import sha256
    return dict(rows=0, columns=int(M.ncols()),
                encoding='zlib+base64 canonical JSON integer rows',
                sha256=sha256(b'[]').hexdigest(),
                data=base64.b64encode(zlib.compress(b'[]', 9)).decode())


def compose(left, right):
    """Compose source-indexed signed permutations, left after right."""
    return tuple((left[i][0], sign * left[i][1]) for i, sign in right)


def native_group(data):
    from sage.all import ZZ, GF, matrix
    generators = []
    for S in data['actions']:
        P = matrix(ZZ, data['E'].transpose() * S * data['R'])
        assert S * data['R'] == data['R'] * P
        assert S.transpose() * data['Q'] * S == data['Q']
        assert all(sum(abs(a) for a in row) == 1 for row in P.rows())
        assert all(sum(abs(a) for a in col) == 1 for col in P.columns())
        generators.append(tuple(next((i, int(P[i, j])) for i in range(48)
                                     if P[i, j]) for j in range(48)))
    identity = tuple((i, 1) for i in range(48))
    words, elements = {identity: ()}, [identity]
    for current in elements:
        for j, generator in enumerate(generators):
            target = compose(generator, current)
            if target not in words:
                words[target] = words[current] + (j,)
                elements.append(target)
    assert len(elements) == 24
    indices = {g: j for j, g in enumerate(elements)}
    multiplication = [[indices[compose(g, h)] for h in elements] for g in elements]
    receipts = []
    for g in elements:
        P = matrix(ZZ, 48, 48)
        negative = matrix(GF(2), 48, 48)
        for j, (i, sign) in enumerate(g):
            P[i, j] = sign
            negative[i, j] = int(sign < 0)
        P2 = matrix(GF(2), P)
        V = data['H'] * P2 * data['A']
        assert V * data['H'] == data['H'] * P2
        receipts.append(dict(signed_permutation=g, word=words[g], P=P,
                             V=V, delta=data['H'] * negative))
    return receipts, multiplication


def all_subgroups(multiplication):
    """Enumerate every subgroup by closure under adjoining one element."""
    def closure(seed):
        group = set(seed) | {0}
        while True:
            new = group | {multiplication[a][b] for a in group for b in group}
            if new == group:
                return frozenset(group)
            group = new
    found, pending = {frozenset([0])}, [frozenset([0])]
    for subgroup in pending:
        for g in range(24):
            extended = closure(subgroup | {g})
            if extended not in found:
                found.add(extended)
                pending.append(extended)
    ordered = sorted(found, key=lambda group: (len(group), tuple(sorted(group))))
    assert len(ordered) == 30
    result = []
    for subgroup in ordered:
        generated, generators = frozenset([0]), []
        for g in sorted(subgroup):
            if g not in generated:
                generators.append(g)
                generated = closure(generated | {g})
        assert generated == subgroup
        result.append((subgroup, generators))
    return result


def all_syndrome_subspaces():
    found, pending = {frozenset([0])}, [frozenset([0])]
    for subspace in pending:
        for a in range(1, 16):
            extended = subspace | {u ^ a for u in subspace}
            if extended not in found:
                found.add(extended)
                pending.append(extended)
    assert len(found) == 67
    return sorted(found, key=lambda W: (len(W), tuple(sorted(W))))


def syndrome_word(k):
    return [(k >> a) & 1 for a in range(4)]


def subspace_basis(W):
    from sage.all import GF, matrix
    return matrix(GF(2), [syndrome_word(k) for k in sorted(W)]).row_space().basis_matrix().transpose()


def fiber(data, group, tail):
    """Return the exact native stabilizer and its fixed sharp carries."""
    from sage.all import GF, vector
    p = binary_word(tail, 48, 'tail')
    if data['H'] * p != 0:
        raise ValueError('tail is outside the frame integrality code')
    support = [j for j, value in enumerate(p) if value]
    span = data['H'].matrix_from_columns(support).column_space()
    stabilizer = [j for j, g in enumerate(group) if g['P'] * p == p]
    sharp = [k for k in range(16) if vector(GF(2), syndrome_word(k)) in span]
    fixed = [k for k in sharp if all(
        g['V'] * vector(GF(2), syndrome_word(k)) + g['delta'] * p
        == vector(GF(2), syndrome_word(k)) for g in (group[j] for j in stabilizer))]
    return dict(tail_support=support, stabilizer_indices=stabilizer,
                sharp_carry_words=sharp, fixed_sharp_carry_words=fixed)


def invariant_support_test(data, group, subgroup, generators, W):
    """Exact universal linear test for a subgroup and syndrome subspace.

    All invariant codewords supported on J(W) must have a fixed carry in W.
    Failure provides a concrete invariant codeword, hence a sharp obstruction.
    If all subgroup-stable W pass, applying W=span(H_support(p)) proves the
    converse for every tail without enumerating 2^44 codewords.
    """
    from sage.all import GF, matrix, vector
    WB = subspace_basis(W)
    if any((g['V'] * WB).column_space() != WB.column_space()
           for g in (group[j] for j in generators)):
        return None
    syndromes = [sum(int(data['H'][a, j]) << a for a in range(4)) for j in range(48)]
    allowed = {j for j in range(48) if syndromes[j] in W}
    orbits, remaining = [], set(allowed)
    while remaining:
        j = min(remaining)
        orbit = {group[g]['signed_permutation'][j][0] for g in subgroup}
        assert orbit <= allowed
        orbits.append(orbit)
        remaining -= orbit
    O = matrix(GF(2), 48, len(orbits),
               [int(i in orbit) for i in range(48) for orbit in orbits])
    L = O * (data['H'] * O).right_kernel().basis_matrix().transpose()
    K = matrix(GF(2), 0, WB.ncols())
    D = matrix(GF(2), 0, L.ncols())
    for j in generators:
        K = K.stack((group[j]['V'] - matrix.identity(GF(2), 4)) * WB)
        D = D.stack(group[j]['delta'] * L)
    rank, joint_rank = K.rank(), K.augment(D).rank()
    receipt = dict(subgroup_indices=sorted(subgroup), subgroup_generators=generators,
                   syndrome_subspace_words=sorted(W), invariant_code_dimension=L.ncols(),
                   fixed_carry_linear_rank=rank, joint_rank=joint_rank,
                   all_invariant_supported_tails_have_fixed_carry_in_W=rank == joint_rank)
    if joint_rank != rank:
        column = next(j for j in range(D.ncols()) if D.column(j) not in K.column_space())
        p = L.column(column)
        receipt['obstruction'] = fiber(data, group, list(map(int, p)))
        assert not receipt['obstruction']['fixed_sharp_carry_words']
    else:
        Y = K.solve_right(D) if K.nrows() else matrix(GF(2), K.ncols(), D.ncols())
        assert K * Y == D
        receipt.update(support_orbits=[sorted(orbit) for orbit in orbits],
                       syndrome_subspace_basis=packed(WB),
                       invariant_code_basis=packed(L),
                       fixed_carry_solution_matrix=packed(Y))
    return receipt


def finite_certificate(data, group, table):
    from sage.all import GF, vector
    receipts, exclusions = [], []
    for subgroup, generators in all_subgroups(table):
        for W in all_syndrome_subspaces():
            result = invariant_support_test(data, group, subgroup, generators, W)
            if result is not None:
                receipts.append(result)
                if 'obstruction' in result:
                    return dict(tested=len(receipts), first_obstruction=result,
                                native_words=[list(g['word']) for g in group])
            else:
                j, k, image = next((j, k, tail_integer(group[j]['V'] * vector(GF(2), syndrome_word(k))))
                                   for j in generators for k in sorted(W)
                                   if tail_integer(group[j]['V'] * vector(GF(2), syndrome_word(k))) not in W)
                exclusions.append(dict(subgroup_indices=sorted(subgroup),
                                       syndrome_subspace_words=sorted(W),
                                       violating_generator=j, syndrome_word=k,
                                       image_word=image, reason='W is not stable under this subgroup'))
    return dict(tested=len(receipts), all_passed=True, receipts=receipts,
                subgroup_count=30, syndrome_subspace_count=67,
                nonstable_pairs_rejected=30 * 67 - len(receipts),
                nonstable_pair_guards=exclusions)


def tail_integer(p):
    return sum(int(value) << j for j, value in enumerate(p))


def choose_carry(data, group, tail):
    """Canonical finite-orbit nonlinear sharp section, in literal addresses.

    The least tail word identifies an orbit representative.  The least sharp
    carry fixed by its stabilizer is transported with the complete signed
    affine action.  Stabilizer fixedness makes the transport independent of
    the group element chosen.  No global table of 2^44 tails is needed.
    """
    from sage.all import GF, matrix, vector
    p = binary_word(tail, 48, 'tail')
    if data['H'] * p != 0:
        raise ValueError('tail is outside the frame integrality code')
    q = min((matrix(GF(2), g['P']) * p for g in group), key=tail_integer)
    qinfo = fiber(data, group, list(map(int, q)))
    if not qinfo['fixed_sharp_carry_words']:
        raise ValueError('the actual native stabilizer has no fixed sharp carry')
    k0 = min(qinfo['fixed_sharp_carry_words'])
    transport = next(j for j, g in enumerate(group) if matrix(GF(2), g['P']) * q == p)
    g = group[transport]
    k = g['V'] * vector(GF(2), syndrome_word(k0)) + g['delta'] * q
    return dict(tail=list(map(int, p)), carry=list(map(int, k)),
                canonical_tail_hex=binary_hex(q), canonical_carry_word=k0,
                transport_group_index=transport,
                canonical_stabilizer_indices=qinfo['stabilizer_indices'])


def sharp_section(data, group, tail):
    """Return a sharp representative in actual 175 and 123 coordinates."""
    from sage.all import ZZ, GF, matrix, vector
    result = choose_carry(data, group, tail)
    p, k = vector(GF(2), result['tail']), vector(GF(2), result['carry'])
    support = [i for i, value in enumerate(p) if value]
    signs = data['H'].matrix_from_columns(support).solve_right(k)
    w = vector(ZZ, p)
    for i, sign in zip(support, signs):
        w[i] -= 2 * int(sign)
    v = vector(ZZ, data['R'] * w)
    full = matrix(GF(2), data['L']).solve_right(vector(GF(2), v))
    assert full[:12] == 0
    assert v * data['Q'] * v / 4 == 4 * len(support)
    assert vector(GF(2), v) == vector(GF(2), reconstruct(data, result['tail'], result['carry']))
    result.update(signed_frame_word=list(map(int, w)), twice_half_vector=list(map(int, v)),
                  full_175_parity_hex=binary_hex(v), full_123_address_hex=binary_hex(full),
                  exact_minimum=4 * len(support))
    return result


def build():
    from sage.all import ZZ, GF, matrix, vector
    from theory308_integral import add_addresses
    data = receiver()
    group, table = native_group(data)
    certificate = finite_certificate(data, group, table)
    assert certificate['all_passed'] and certificate['tested'] == 546
    samples = [sharp_section(data, group, [0] * 48),
               sharp_section(data, group, [1] * 48)]
    samples.extend(sharp_section(data, group, list(map(int, data['C'].row(j)))) for j in range(4))
    nonadditive = None
    for i, j in combinations(range(44), 2):
        p, q = list(map(int, data['C'].row(i))), list(map(int, data['C'].row(j)))
        sp, sq = choose_carry(data, group, p), choose_carry(data, group, q)
        added = add_addresses(data, (p, sp['carry']), (q, sq['carry']))
        sr = choose_carry(data, group, added[0])
        if sr['carry'] != added[1]:
            nonadditive = dict(code_basis_pair=[i, j], left=sp, right=sq,
                               sum_of_section_addresses=[added[0], added[1]],
                               section_at_sum=sr)
            break
    assert nonadditive is not None
    native_samples = []
    for sample in samples:
        p = vector(GF(2), sample['tail'])
        v = vector(ZZ, sample['twice_half_vector'])
        for g, S in enumerate(data['actions']):
            pp = matrix(GF(2), group[g + 1]['P']) * p
            transported = sharp_section(data, group, list(map(int, pp)))
            vv = vector(ZZ, transported['twice_half_vector'])
            correction = (S * v - vv) / 2
            assert all(value in ZZ for value in correction)
            native_samples.append(dict(source_full_123_hex=sample['full_123_address_hex'],
                                       generator_index=g, target=transported,
                                       integral_175_correction=list(map(int, correction))))
    source_paths = ['theory304-integral-lattice.json', 'theory305-integral.json',
                    'theory305-quadratic-quotient.json', 'theory306-integral.json',
                    'theory307-integral.json', 'theory308-integral.json',
                    'apoly/theory307_integral.py', 'apoly/theory308_integral.py']
    return dict(
        schema='Theory309NativeNonlinearSharpSection-v1',
        baseline='fd7af636cec781b0cde058b4a7b7681dde48c351', automatic_promotions=0,
        sources=[dict(path=path, sha256=file_sha(ROOT / path)) for path in source_paths],
        producer=dict(path='apoly/theory309_integral.py', sha256=file_sha(ROOT / 'apoly/theory309_integral.py')),
        sage_free_service=dict(path='apoly/theory309_selection.py', sha256=file_sha(ROOT / 'apoly/theory309_selection.py')),
        authority='receiver-local mathematical proof with exhaustive finite linear certificates; advisory pending main adjudication',
        theorem=dict(native_equivariant_sharp_set_section_exists=True,
                     native_equivariant_additive_sharp_section_exists=False,
                     domain='actual binary tail code C44', codomain='actual frame subgroup F48 in full radical',
                     selected_class_exact_minimum='4 wt(p)',
                     criterion='every tail stabilizer fixes a point in its actual affine sharp carry fiber'),
        pure_selection_receiver=dict(parity_check_matrix=packed(data['H']),
                                     twice_rational_frame=packed(matrix(ZZ, 2 * data['R'])),
                                     full_123_to_175_parity_embedding=packed(matrix(GF(2), data['L']))),
        group_elements=[dict(index=j, word=list(g['word']),
                             signed_permutation=[list(pair) for pair in g['signed_permutation']],
                             syndrome_action=packed(g['V']), sign_carry_matrix=packed(g['delta']))
                        for j, g in enumerate(group)],
        multiplication_table=table, finite_fixed_fiber_certificate=certificate,
        canonical_section_rule='least numeric 48-bit orbit tail; least numeric stabilizer-fixed sharp carry; affine signed transport',
        exact_section_samples=samples, native_full_coordinate_samples=native_samples,
        explicit_nonadditivity=nonadditive,
        guards=dict(ambient_saturation_proved=False, new_algebraic_cycles_constructed=False,
                    all_radical_minima_classified=False, section_is_additive=False,
                    integral_orthogonal_splitting_claimed=False, canonical_minimum_vector_equivariant=False,
                    all_63_zero_tail_directions_retained=True, noncarry_59_directions_unchanged=True,
                    automatic_promotions=0))


if __name__ == '__main__':
    print(json.dumps(build(), sort_keys=True, indent=2))
