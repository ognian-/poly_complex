"""Independent exact checks of the code/carry subgroup and native norm gap."""
import json
import unittest
from itertools import combinations

from sage.all import ZZ, QQ, GF, matrix, vector
from theory257_adjudication import ROOT, file_sha
from theory304_lattice import unpack_matrix
from theory307_integral import binary_hex
from theory308_integral import (receiver, reconstruct, add_addresses,
                               native_address, splitting_system)


def unpack_binary(packet):
    return matrix(GF(2), unpack_matrix(packet))


def decode_hex(word, size):
    n = int(word, 16)
    if n < 0 or n >= 2 ** size:
        raise ValueError('word exceeds declared dimension')
    return vector(GF(2), [(n >> i) & 1 for i in range(size)])


class CodeCarryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet = json.loads((ROOT / 'theory308-integral.json').read_text())
        cls.data = receiver()

    def test_pins_and_exact_full_embeddings(self):
        p, d = self.packet, self.data
        for source in p['sources'] + [p['producer']]:
            self.assertEqual(file_sha(ROOT / source['path']), source['sha256'])
        f = p['frame_subgroup']
        self.assertEqual(unpack_binary(f['full_175_parity_embedding']), d['B'])
        self.assertEqual(unpack_binary(f['full_123_quotient_radical_embedding']), d['full'])
        self.assertEqual(d['B'].rank(), 48)
        self.assertEqual(matrix(GF(2), d['L']) * d['full'], d['B'])
        self.assertEqual(d['full'][:12, :], 0)
        self.assertEqual(d['H'] * d['A'], matrix.identity(GF(2), 4))
        self.assertEqual(matrix(GF(2), 2 * d['R']), d['J'] * d['H'])
        self.assertEqual(matrix(GF(2), d['E'].transpose() * d['B']),
                         d['C'].transpose().augment(matrix(GF(2), 48, 4)))

    def test_independent_integral_lattice_reconstruction(self):
        d = self.data
        # This constructs Lambda from its full integral generator lattice,
        # independently of the 44+4 finite basis used by the producer.
        generators = matrix(ZZ, d['C']).stack(2 * matrix.identity(ZZ, 48))
        lattice_basis = generators.row_module(ZZ).basis_matrix()
        self.assertEqual(lattice_basis.nrows(), 48)
        self.assertEqual(abs(lattice_basis.det()), 16)
        self.assertEqual(d['H'] * matrix(GF(2), lattice_basis.transpose()), 0)
        lifts = d['R'] * lattice_basis.transpose()
        self.assertTrue(all(x in ZZ for x in lifts.list()))
        self.assertEqual(matrix(GF(2), lifts).column_space(), d['B'].column_space())
        self.assertEqual(matrix(GF(2), lifts).rank(), 48)
        # All directions pair integrally with the full order-two receiver.
        self.assertTrue(all(x % 4 == 0 for x in (d['L'].transpose() * d['Q'] * matrix(ZZ, lifts)).list()))

    def test_section_carries_generate_all_four_missing_directions(self):
        d = self.data
        syndromes = []
        for receipt in self.packet['frame_subgroup']['generation_carry_witnesses']:
            i, j = receipt['code_basis_pair']
            p, q = d['C'].row(i), d['C'].row(j)
            meet = vector(GF(2), [a * b for a, b in zip(p, q)])
            k = d['H'] * meet
            syndromes.append(k)
            self.assertEqual(list(map(int, k)), receipt['carry_syndrome'])
            defect = d['R'] * (vector(ZZ, p) + vector(ZZ, q) - vector(ZZ, p + q))
            self.assertEqual(defect, 2 * d['R'] * vector(ZZ, meet))
            self.assertEqual(binary_hex(defect), receipt['full_parity_word_hex'])
            self.assertEqual(vector(GF(2), defect), d['J'] * k)
        self.assertEqual(matrix(GF(2), syndromes).rank(), 4)

    def test_all_basis_pairs_add_and_mixed_native_addresses(self):
        d = self.data
        zero = [0] * 4
        for i, j in combinations(range(44), 2):
            p, q = list(map(int, d['C'].row(i))), list(map(int, d['C'].row(j)))
            result = add_addresses(d, (p, zero), (q, zero))
            defect = reconstruct(d, p, zero) + reconstruct(d, q, zero) - reconstruct(d, *result)
            self.assertTrue(all(x % 2 == 0 for x in defect))
        # Deterministic mixed codewords and every carry label, including signs.
        for seed in range(16):
            coefficients = vector(GF(2), [((j + 3) * (seed + 1) >> (j % 4)) & 1 for j in range(44)])
            p = list(map(int, coefficients * d['C']))
            k = [(seed >> a) & 1 for a in range(4)]
            v = reconstruct(d, p, k)
            for g, S in enumerate(d['actions']):
                result = native_address(d, g, p, k)
                self.assertTrue(all(x % 2 == 0 for x in S * v - reconstruct(d, *result)))

    def test_native_action_and_equivariant_split_with_integral_corrections(self):
        d, p = self.data, self.packet
        split = p['native_equivariant_splitting']
        X = unpack_binary(split['splitting_matrix'])
        W = matrix(ZZ, unpack_matrix(split['native_stable_section_twice_half_vector_basis']))
        full = unpack_binary(split['native_stable_section_full_123_embedding'])
        self.assertEqual(W, d['W'] + d['Jlift'] * matrix(ZZ, X))
        self.assertEqual(matrix(GF(2), d['L']) * full, matrix(GF(2), W))
        Ns = []
        for g, (S, receipt) in enumerate(zip(d['actions'], p['native_generator_receipts'])):
            N = unpack_binary(receipt['subgroup_column_action'])
            Ns.append(N)
            self.assertEqual(matrix(GF(2), S) * d['B'], d['B'] * N)
            U, D, V = N[:44, :44], N[44:, :44], N[44:, 44:]
            self.assertEqual(D + V * X, X * U)
            Z = matrix(ZZ, unpack_matrix(split['native_stable_section_integral_corrections'][g]))
            self.assertEqual(S * W, W * matrix(ZZ, U) + 2 * Z)
            self.assertEqual(receipt['literal_section_sign_carry_rank'], 4)
        M, rhs = splitting_system(Ns)
        self.assertEqual(M.rank(), 164)
        self.assertEqual(M * vector(GF(2), X.list()), rhs)
        self.assertEqual(M.ncols() - M.rank(), 12)
        self.assertEqual(p['native_image_order'], 24)
        I = matrix.identity(GF(2), 48)
        self.assertTrue(all(N * N == I for N in Ns))
        self.assertEqual((Ns[0] * Ns[1]) ** 3, I)
        self.assertEqual((Ns[1] * Ns[2]) ** 3, I)
        self.assertEqual(Ns[0] * Ns[2], Ns[2] * Ns[0])

    def test_independent_norm_splitting_inconsistency_certificate(self):
        # Reconstruct all equations directly from pinned action and support
        # annihilator labels; do not call the producer's system builder.
        d, p = self.data, self.packet
        receipt = p['native_sharp_norm_splitting_obstruction']
        rows, rhs = [], []
        for native in p['native_generator_receipts']:
            N = unpack_binary(native['subgroup_column_action'])
            for a in range(4):
                for j in range(44):
                    row = vector(GF(2), 176)
                    for b in range(4):
                        row[44 * b + j] += N[44 + a, 44 + b]
                    for t in range(44):
                        row[44 * a + t] += N[t, j]
                    rows.append(row)
                    rhs.append(N[44 + a, j])
        for equation in receipt['sharp_equation_labels']:
            j = equation['code_basis_index']
            y = vector(GF(2), equation['support_syndrome_annihilator'])
            support = [i for i, x in enumerate(d['C'].row(j)) if x]
            self.assertEqual(y * d['H'].matrix_from_columns(support), 0)
            row = vector(GF(2), 176)
            for a in range(4):
                row[44 * a + j] = y[a]
            rows.append(row)
            rhs.append(0)
        M, b = matrix(GF(2), rows), vector(GF(2), rhs)
        y = decode_hex(receipt['left_kernel_contradiction_hex'], 604)
        self.assertEqual(M.nrows(), 604)
        self.assertEqual(y * M, 0)
        self.assertEqual(y * b, 1)
        self.assertEqual(M.rank(), 173)
        self.assertEqual(M.augment(matrix(GF(2), 604, 1, list(b))).rank(), 174)

    def test_all_63_zero_tail_directions_preserved(self):
        r = self.packet['full_radical_residual']
        T = unpack_binary(r['tail_projection_matrix'])
        K = unpack_binary(r['all_63_zero_tail_basis'])
        J = unpack_binary(r['carry_embedding_radical'])
        residual = unpack_binary(r['residual_59_complement_basis'])
        self.assertEqual(T.rank(), 48)
        self.assertEqual(K.rank(), 63)
        self.assertEqual(J.rank(), 4)
        self.assertEqual(residual.rank(), 59)
        self.assertEqual(T * K.transpose(), 0)
        self.assertEqual(J.transpose().stack(residual).row_space(), K.row_space())

    def test_independent_support_span_weight_dynamic_program(self):
        # An independent automaton carries (syndrome, support span, weight)
        # through 48 coordinates; it performs no subspace-poset inversion.
        H = self.data['H']
        cols = [sum(int(H[a, j]) << a for a in range(4)) for j in range(48)]
        transitions = {}
        states = {(0, 1, 0): 1}  # span encoded as a 16-bit membership mask
        for column in cols:
            updated = dict(states)
            for (syndrome, span, weight), count in states.items():
                key = (span, column)
                if key not in transitions:
                    transitions[key] = span | sum(1 << (u ^ column) for u in range(16) if (span >> u) & 1)
                target = (syndrome ^ column, transitions[key], weight + 1)
                updated[target] = updated.get(target, 0) + count
            states = updated
        by_rank = [[0] * 49 for _ in range(5)]
        for (syndrome, span, weight), count in states.items():
            if syndrome == 0:
                rank = span.bit_count().bit_length() - 1
                by_rank[rank][weight] += count
        receipt = self.packet['sharp_norm_fibers']['exact_sharp_fiber_enumeration']
        self.assertEqual(by_rank, receipt['codeword_count_by_support_syndrome_rank_and_weight'])
        weights = [sum(2 ** r * by_rank[r][w] for r in range(5)) for w in range(49)]
        self.assertEqual(weights, receipt['sharp_coset_count_by_tail_weight'])
        self.assertEqual(sum(weights), 281474775394057)
        self.assertEqual(2 ** 48 - sum(weights), 201316599)
        old = json.loads((ROOT / 'theory307-integral.json').read_text())
        self.assertEqual([sum(by_rank[r][w] for r in range(5)) for w in range(49)],
                         old['integrality_code']['weight_enumerator'])

    def test_norm_hostiles_and_input_guards(self):
        d = self.data
        h = self.packet['sharp_norm_fibers']['same_tail_strict_gap_hostile']
        support = h['tail_support']
        k = vector(GF(2), h['carry_syndrome'])
        self.assertNotIn(k, d['H'].matrix_from_columns(support).column_space())
        v = vector(ZZ, h['twice_witness'])
        self.assertEqual(v * d['Q'] * v / 4, h['explicit_upper_bound'])
        self.assertEqual(h['proved_lower_bound'], 10)
        self.assertEqual(binary_hex(matrix(GF(2), d['L']).solve_right(vector(GF(2), v))), h['full_123_word_hex'])
        p = [int(i in support) for i in range(48)]
        for signs in ((1, 1), (1, -1)):
            w = vector(ZZ, 48)
            for i, sign in zip(support, signs):
                w[i] = sign
            witness = d['R'] * w
            self.assertEqual(witness * d['Q'] * witness / 4, 8)
        for bad in ([True] + [0] * 47, [0.0] * 48, [0] * 47, [2] + [0] * 47):
            with self.assertRaises(ValueError):
                reconstruct(d, bad, [0] * 4)
        with self.assertRaises(ValueError):
            reconstruct(d, [1] + [0] * 47, [0] * 4)
        with self.assertRaises(ValueError):
            reconstruct(d, p, [False] * 4)
        with self.assertRaises(ValueError):
            native_address(d, True, p, [0] * 4)
        self.assertEqual(self.packet['automatic_promotions'], 0)
        self.assertFalse(self.packet['guards']['ambient_saturation_proved'])
        self.assertFalse(self.packet['guards']['all_radical_minima_classified'])


if __name__ == '__main__':
    unittest.main()
