"""Native S4 isometries and lossless radical-aware norm sidecar.

Coordinate permutations preserve the actual curve lattice by a factor/cofactor
Chow relation, not by pretending the selected effective curves are an orbit.
Sage is used only for exact integer/rational/binary linear algebra.
"""
import json

from theory257_adjudication import ROOT, file_sha
from theory304_lattice import MATCHINGS, degree, lines, exceptional_cycles, pack_matrix, unpack_matrix


def validate_permutation(permutation):
    if (type(permutation) is not tuple or len(permutation) != 4 or
            any(type(x) is not int for x in permutation) or sorted(permutation) != list(range(4))):
        raise ValueError('literal permutation tuple of four coordinate indices required')


def line_image(cycle, permutation):
    validate_permutation(permutation)
    if cycle not in lines():
        raise ValueError('addressed native line required')
    edges = []
    for (i, j), phase in zip(MATCHINGS[cycle[1]], cycle[2:]):
        u, v = permutation[i], permutation[j]
        edges.append(((min(u, v), max(u, v)), phase if u < v else (-phase) % 16))
    edges.sort()
    matching = tuple(edge for edge, _ in edges)
    return ('line', MATCHINGS.index(matching), *(phase for _, phase in edges))


def curve_image(cycle, permutation):
    """Return (selected actual curve, sign, hyperplane multiple).

If sorting the odd slots moves the phase onto the other variable, odd t
interchanges the actual quartic factor/cofactor. Their sum is 2h in CH1(S).
"""
    validate_permutation(permutation)
    if cycle not in exceptional_cycles():
        raise ValueError('selected addressed native degree-eight curve required')
    _, slots, t = cycle
    transformed = tuple(permutation[i] for i in slots)
    swapped = transformed[1] > transformed[2]
    ordered = (transformed[0], min(transformed[1:3]), max(transformed[1:3]), transformed[3])
    complement = swapped and t % 2 == 1
    return ('surface4', ordered, t), (-1 if complement else 1), (2 if complement else 0)


def generator_action(permutation, forget_cofactor=False):
    validate_permutation(permutation)
    if type(forget_cofactor) is not bool:
        raise ValueError('literal hostile-control flag required')
    curves = lines() + exceptional_cycles()
    addresses = {curve: i for i, curve in enumerate(curves)}
    rows = [[0] * len(curves) for _ in curves]
    for row, curve in zip(rows, curves):
        if curve[0] == 'line':
            row[addresses[line_image(curve, permutation)]] = 1
        else:
            target, coefficient, hyperplane = curve_image(curve, permutation)
            if forget_cofactor:
                coefficient, hyperplane = 1, 0
            row[addresses[target]] = coefficient
            for j in range(8):
                row[j] += hyperplane
    return rows


def int_rows(M):
    return [[int(v) for v in row] for row in M.rows()]


def build():
    from sage.all import ZZ, GF, matrix
    old_path, finite_path, fold_path = ('theory304-integral-lattice.json',
                                      'theory305-integral.json',
                                      'theory305-quadratic-quotient.json')
    old = json.loads((ROOT / old_path).read_text())
    finite = json.loads((ROOT / finite_path).read_text())
    fold = json.loads((ROOT / fold_path).read_text())['quadratic_quotient']
    G = matrix(ZZ, unpack_matrix(old['gram']))
    B = matrix(ZZ, unpack_matrix(old['primitive_full_curve_lattice']['basis_gram']))
    lifts = matrix(ZZ, unpack_matrix(old['primitive_full_curve_lattice']['basis_integral_lifts']))
    d = old['degrees']
    primitive_embedding = matrix(ZZ, [[-d[i]] + [int(j == i) for j in range(1, 240)]
                                      for i in range(1, 240)])
    actual_basis = lifts * primitive_embedding
    assert actual_basis * G * actual_basis.transpose() == B
    U = matrix(ZZ, unpack_matrix(finite['LLL_integral_change_of_basis']))
    reduced = matrix(ZZ, unpack_matrix(finite['reduced_gram']))
    V = matrix(ZZ, unpack_matrix(finite['two_torsion_half_vector_basis']))
    W = matrix(ZZ, unpack_matrix(finite['four_times_half_vector_pairing']))
    pivots = fold['complement_coordinate_indices']
    radical_bits = [int(value, 16) for value in fold['radical_basis_bitsets_hex']]
    split = matrix(ZZ, [[int(i == p) for p in pivots] + [(word >> i) & 1 for word in radical_bits]
                        for i in range(123)])
    split2 = matrix(GF(2), split)
    assert split2.rank() == 123 and len(pivots) == 12 and len(radical_bits) == 111
    physical_lifts = V.transpose() * split
    norm_sidecar = -physical_lifts.transpose() * reduced * physical_lifts
    assert norm_sidecar == -split.transpose() * W * split
    permutations = ((1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2))
    matrices, finite_matrices, packets = [], [], []
    Uinv, Binv = U.inverse(), B.inverse()
    splitinv = split2.inverse()
    for permutation in permutations:
        action = matrix(ZZ, generator_action(permutation))
        assert action * G * action.transpose() == G
        assert action * matrix(ZZ, d).transpose() == matrix(ZZ, d).transpose()
        images = actual_basis * action
        # T is row-action; S=T^t is the column action on coefficient vectors.
        T = images * G * actual_basis.transpose() * Binv
        assert all(value in ZZ for value in T.list())
        T = matrix(ZZ, T)
        assert (images - T * actual_basis) * G == 0
        S = T.transpose()
        assert S.transpose() * B * S == B and S * S == matrix.identity(ZZ, 175)
        Sred = matrix(ZZ, Uinv * S * U)
        finite_action = matrix(GF(2), V.transpose()).solve_right(matrix(GF(2), Sred * V.transpose()))
        assert matrix(GF(2), V.transpose()) * finite_action == matrix(GF(2), Sred * V.transpose())
        block_action = splitinv * finite_action * split2
        assert block_action[:12, 12:] == 0
        # Binary canonical representatives differ by twice an actual lattice
        # vector. Freeze that correction: applying a binary action alone does
        # NOT preserve the displayed representative norm.
        canonical = matrix(ZZ, block_action)
        correction_twice = Sred * physical_lifts - physical_lifts * canonical
        assert all(value % 2 == 0 for value in correction_twice.list())
        correction = matrix(ZZ, correction_twice / 2)
        lifted_image = physical_lifts * canonical + 2 * correction
        assert lifted_image.transpose() * (-reduced) * lifted_image == norm_sidecar
        hostile = matrix(ZZ, generator_action(permutation, forget_cofactor=True))
        hostile_residual = hostile * G * hostile.transpose() - G
        assert hostile_residual != 0
        packets.append({
            'coordinate_permutation': list(permutation),
            'primitive_original_column_action': pack_matrix(int_rows(S)),
            'primitive_reduced_column_action': pack_matrix(int_rows(Sred)),
            'two_torsion_column_action': pack_matrix(int_rows(matrix(ZZ, finite_action))),
            'quotient_then_radical_column_action': pack_matrix(int_rows(canonical)),
            'representative_lattice_correction': pack_matrix(int_rows(correction)),
            'determinant': int(S.det()),
            'radical_preserved': True,
            'quotient_rank': int(block_action[:12, :12].rank()),
            'radical_action_rank': int(block_action[12:, 12:].rank()),
            'quotient_to_radical_block_nonzero': block_action[12:, :12] != 0,
            'forgetting_cofactor_nonzero_gram_entries': sum(v != 0 for v in hostile_residual.list()),
        })
        matrices.append(S)
        finite_matrices.append(finite_action)
    one = matrix.identity(ZZ, 175)
    assert matrices[0] * matrices[2] == matrices[2] * matrices[0]
    assert (matrices[0] * matrices[1]) ** 3 == one
    assert (matrices[1] * matrices[2]) ** 3 == one
    group = {tuple(one.list()): one}
    queue = [one]
    while queue:
        current = queue.pop()
        for generator in matrices:
            element = current * generator
            key = tuple(element.list())
            if key not in group:
                group[key] = element
                queue.append(element)
                assert len(group) <= 24
    assert len(group) == 24
    # Exact norm variation inside a SINGLE radical fiber. All radical
    # coordinates survive; q=0 does not mean norm=0 or one canonical norm.
    radical_norms = [int(norm_sidecar[12 + j, 12 + j]) for j in range(111)]
    positive_examples = [(j, value) for j, value in enumerate(radical_norms) if value > 0]
    assert len(positive_examples) == 111
    return {
        'schema': 'Theory306NativeSymmetryNormFold-v1',
        'baseline': '7167b0488ef73250facf822c724368dd04055ffe',
        'sources': [{'path': path, 'sha256': file_sha(ROOT / path)}
                    for path in (old_path, finite_path, fold_path)],
        'producer': {'path': 'apoly/theory306_lattice.py', 'sha256': file_sha(ROOT / 'apoly/theory306_lattice.py')},
        'authority': 'receiver-local native factor/cofactor proof; exact integral matrix certificates',
        'automatic_promotions': 0,
        'native_group': 'S4 coordinate permutations of the fixed Fermat octic surface',
        'group_order': 24,
        'faithful_integral_action_order_checked': len(group),
        'cofactor_Chow_relation': 'C(q,p)+C(q,h)=2h',
        'full_curve_lattice_preserved': True,
        'primitive_lattice_preserved': True,
        'Coxeter_relations_checked': True,
        'native_generators': packets,
        'finite_dimension': 123,
        'quotient_dimension': 12,
        'radical_dimension': 111,
        'quotient_then_radical_binary_basis': pack_matrix(int_rows(split)),
        'twice_half_vector_lifts_reduced_coordinates': pack_matrix(int_rows(physical_lifts)),
        'four_times_positive_representative_norm_gram': pack_matrix(int_rows(norm_sidecar)),
        'norm_rule': '(L*a+2*z)^t*(-B_reduced)*(L*a+2*z)/4, a in {0,1}^123, z in Z^175',
        'canonical_binary_action_carry_rule': 'beta=A*a mod2; k=(A*a-beta)/2; S*L*a=L*beta+2*(correction*a+L*k)',
        'minimum_norm_rule': 'min over ALL z in Z^175 of the retained exact norm rule; not computed here',
        'radical_fiber_example': {'quotient_word': 0, 'radical_basis_index': positive_examples[0][0],
                                'four_times_representative_norm': positive_examples[0][1],
                                'zero_word_norm': 0, 'both_quadratic_values_mod_two': 0},
        'radical_coordinates_erased': False,
        'norm_preserved_after_lattice_correction': True,
        'coset_minima_enumerated': False,
        'all_isotropic_orbits_classified': False,
        'eight_saturation_proved': False,
        'integral_NS_generation_proved': False,
        'residual': 'Classify or bound native S4 orbits with full111-bit fibers, then certify coset short vectors; S4 alone is not a full automorphism group or a saturation theorem.',
    }


if __name__ == '__main__':
    print(json.dumps(build(), sort_keys=True, indent=2))
