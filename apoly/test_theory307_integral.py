"""Independent exact checks of the full-rank dual-frame norm certificates."""
import json
import unittest
from sage.all import ZZ, QQ, GF, RDF, RR, matrix, vector
from theory257_adjudication import ROOT, file_sha
from theory304_lattice import unpack_matrix
from theory307_integral import (load_inputs, dual_frame, signed_frame_witness,
                               exact_coset_enumeration, binary_hex)


class NormFiberTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet = json.loads((ROOT / 'theory307-integral.json').read_text())
        cls.Q, cls.V, cls.L, cls.actions, cls.binary_actions = load_inputs()
        cls.E, cls.R, cls.H = dual_frame(cls.Q)

    def test_pins_and_receiver(self):
        for source in self.packet['sources']:
            self.assertEqual(file_sha(ROOT / source['path']), source['sha256'])
        self.assertEqual(file_sha(ROOT / self.packet['producer']['path']), self.packet['producer']['sha256'])
        self.assertEqual(self.Q.nrows(), 175)
        self.assertEqual(self.L.ncols(), 123)
        self.assertEqual(matrix(ZZ, unpack_matrix(self.packet['twice_frame_R'])), 2 * self.R)

    def test_rational_orthogonal_projection(self):
        Q, E, R = self.Q, self.E, self.R
        self.assertEqual(Q * R, 16 * E)
        self.assertEqual(E.transpose() * R, matrix.identity(ZZ, 48))
        P = R * E.transpose()
        self.assertEqual(P * P, P)
        self.assertEqual(Q - 16 * E * E.transpose(), (1 - P).transpose() * Q * (1 - P))
        # Independent positivity check via Sage's exact block-LDL routine,
        # not the producer's LDL implementation and not numerical eigenvalues.
        self.assertTrue(Q.is_positive_definite())
        self.assertEqual((1 - P).rank(), 127)

    def test_integrality_code_full_radical(self):
        code = self.packet['integrality_code']
        H = matrix(GF(2), unpack_matrix(code['parity_check_matrix']))
        C = matrix(GF(2), unpack_matrix(code['basis']))
        self.assertEqual(H.rank(), 4)
        self.assertEqual(C.rank(), 44)
        self.assertEqual(H * C.transpose(), 0)
        self.assertEqual(H.row_space(), matrix(GF(2), 2 * self.R).row_space())
        tail_packet = self.packet['full_radical_tail_projection']
        radical_tail = matrix(GF(2), self.E.transpose() * self.L[:, 12:])
        zero_tail = matrix(GF(2), unpack_matrix(tail_packet['zero_tail_radical_basis']))
        self.assertEqual(radical_tail.rank(), 48)
        self.assertEqual(zero_tail.rank(), 63)
        self.assertEqual(radical_tail * zero_tail.transpose(), 0)
        self.assertEqual(sum(code['weight_enumerator']), 2 ** 44)
        self.assertEqual(code['weight_enumerator'][1:3], [0, 72])
        # Independent syndrome/weight DP, not producer's MacWilliams sum.
        counts = {(0, 0): 1}
        for j in range(48):
            syndrome = sum(int(H[i, j]) << i for i in range(4))
            updated = dict(counts)
            for (state, weight), number in counts.items():
                key = (state ^ syndrome, weight + 1)
                updated[key] = updated.get(key, 0) + number
            counts = updated
        self.assertEqual([counts.get((0, w), 0) for w in range(49)], code['weight_enumerator'])
        for p in C.rows():
            v = self.R * vector(ZZ, p)
            self.assertTrue(all(x in ZZ for x in v))
            self.assertEqual(v * self.Q * v, 16 * sum(map(int, p)))
            # All 123 directions checked, including all 111 radical directions.
            self.assertTrue(all(x % 4 == 0 for x in self.L.transpose() * self.Q * v))
            a = matrix(GF(2), self.L).solve_right(vector(GF(2), v))
            self.assertFalse(any(a[:12]))

    def test_all144_minimum_witnesses_and_native_transport(self):
        packets = self.packet['signed_weight_two_family']['witnesses']
        self.assertEqual(len(packets), 144)
        self.assertEqual(len({p['full_parity_word_hex'] for p in packets}), 144)
        witnesses = matrix(ZZ, unpack_matrix(self.packet['signed_weight_two_family']['twice_witnesses'])).rows()
        for v, p in zip(witnesses, packets):
            self.assertEqual(v * self.Q * v, 32)
            self.assertEqual(sum(int(x) % 2 for x in self.E.transpose() * v), 2)
            self.assertEqual(binary_hex(v), p['full_parity_word_hex'])
        for S, receipt in zip(self.actions, self.packet['native_generator_receipts']):
            P = matrix(ZZ, unpack_matrix(receipt['frame_signed_permutation']))
            self.assertEqual(S * self.R, self.R * P)
            self.assertEqual(S.transpose() * self.Q * S, self.Q)
            self.assertEqual(P.transpose() * P, matrix.identity(ZZ, 48))
            corrections = matrix(ZZ, unpack_matrix(receipt['short_witness_lattice_corrections']))
            targets = receipt['short_witness_target_indices']
            self.assertEqual(sorted(targets), list(range(144)))
            for i, j in enumerate(targets):
                self.assertEqual(S * witnesses[i], witnesses[j] + 2 * corrections.row(i))
        orbits = self.packet['signed_weight_two_family']['native_orbits']
        self.assertEqual(sorted(p['size'] for p in orbits), [6] * 8 + [12] * 8)
        self.assertEqual(sum(p['size'] for p in orbits), 144)

    def test_all111_radical_bounds(self):
        bounds = self.packet['all_111_radical_basis_bounds']
        self.assertEqual(len(bounds), 111)
        for i, packet in enumerate(bounds):
            v = self.L.column(12 + i)
            self.assertEqual(packet['radical_basis_index'], i)
            self.assertEqual(packet['canonical_upper_bound'], v * self.Q * v / 4)
            tail = vector(GF(2), self.E.transpose() * v)
            obstructed = self.H * tail != 0
            self.assertEqual(packet['frame_equality_integrality_obstructed'], obstructed)
            self.assertEqual(packet['lower_bound'], max(2, 4 * sum(map(int, tail)) + 2 * obstructed))
            self.assertLessEqual(packet['lower_bound'], packet['canonical_upper_bound'])
        self.assertEqual(sum(p['minimum_certified'] for p in bounds), 4)

    def test_exact_enumerator_and_limit_hostile(self):
        Q = matrix(ZZ, [[4, 0], [0, 4]])
        no_vector = exact_coset_enumeration(Q, [1, 1], 1, node_limit=100)
        self.assertTrue(no_vector['negative_answer_certified'])
        four = exact_coset_enumeration(Q, [1, 1], 2, node_limit=100)
        self.assertTrue(four['complete'])
        self.assertEqual(len(four['vectors_twice']), 4)
        clipped = exact_coset_enumeration(Q, [1, 1], 2, node_limit=1)
        self.assertFalse(clipped['complete'])
        self.assertFalse(clipped['negative_answer_certified'])
        for bad in ([True, 0], [2, 0], [0]):
            with self.assertRaises(ValueError):
                exact_coset_enumeration(Q, bad, 2)
        with self.assertRaises(ValueError):
            exact_coset_enumeration(Q, [1, 1], 2,
                                    decomposition=(matrix.identity(QQ, 2), [QQ(100), QQ(100)]))
        actual = exact_coset_enumeration(self.Q, list(map(int, self.V[111])), 6,
                                        node_limit=100000)
        self.assertEqual(actual, self.packet['exact_secondary_seed_enumeration'])

    def test_hostile_normalizations_and_no_saturation(self):
        for i in range(48):
            p = tuple(int(i == j) for j in range(48))
            with self.assertRaises(ValueError):
                signed_frame_witness(self.Q, self.R, self.H, p)
        with self.assertRaises(ValueError):
            signed_frame_witness(self.Q, self.R, self.H, (True,) + (0,) * 47)
        x = self.R.column(0)
        self.assertEqual(x * self.Q * x, 16)
        self.assertLess(x * self.Q * x, 17 * sum(v ** 2 for v in self.E.transpose() * x))
        p, q = self.packet['hostile_controls']['same_tail_support_distinct_signed_cosets']
        self.assertEqual(p['support'], q['support'])
        self.assertNotEqual(p['full_quotient_radical_word_hex'], q['full_quotient_radical_word_hex'])
        self.assertEqual(self.packet['automatic_promotions'], 0)
        for key in ('all_radical_coset_minima_classified', 'all_short_cosets_enumerated',
                    'full_lattice_minimum_claimed', 'eight_saturation_proved',
                    'ambient_algebraic_realization', 'integral_NS_generation_proved'):
            self.assertFalse(self.packet[key])

    def test_reject_inexact_certificate_before_coercion(self):
        Q = (QQ(1) / 10) * matrix.identity(QQ, 3)
        T = matrix.identity(QQ, 3)
        d = [QQ(1) / 10] * 3
        bound = QQ(3) / 40
        exact = exact_coset_enumeration(Q, [1, 1, 1], bound,
                                        decomposition=(T, d))
        self.assertTrue(exact['complete'])
        self.assertFalse(exact['negative_answer_certified'])
        self.assertEqual(len(exact['vectors_twice']), 8)
        # Previously RDF factors could pass equality after ring coercion,
        # then floating subtraction discarded every boundary vector.
        bad_factors = [
            (T.change_ring(RDF), [RDF(1) / 10] * 3),
            (T.change_ring(RDF), d),
            (T, [RDF(1) / 10] * 3),
            (T, [RR(1) / 10] * 3),
            (T, [0.1] * 3),
            (T, [True] * 3),
        ]
        for factors in bad_factors:
            with self.subTest(factors=factors), self.assertRaises(ValueError):
                exact_coset_enumeration(Q, [1, 1, 1], bound, decomposition=factors)
        for bad_bound in (True, False, 0.075, RDF(bound), RR(bound), '3/40'):
            with self.subTest(bound=bad_bound), self.assertRaises(ValueError):
                exact_coset_enumeration(Q, [1, 1, 1], bad_bound)
        for bad_gram in (Q.change_ring(RDF), Q.change_ring(RR), True):
            with self.subTest(gram=bad_gram), self.assertRaises(ValueError):
                exact_coset_enumeration(bad_gram, [1, 1, 1], bound)


if __name__ == '__main__':
    unittest.main()
