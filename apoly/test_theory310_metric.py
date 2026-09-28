"""Independent literal checks plus optional Sage reconstructions of gluing."""
import json
import sys
import unittest
from unittest.mock import patch
from fractions import Fraction
from itertools import product
from math import prod, lcm

from theory257_adjudication import ROOT, file_sha
from theory304_lattice import unpack_matrix
from theory310_metric import (integer_port_certificate, evaluate_ports, rational_rank,
                             matrix_vector)


def transpose(A):
    return list(map(list, zip(*A)))


def multiply(A, B):
    return [[sum(a * b for a, b in zip(row, column)) for column in transpose(B)] for row in A]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def submatrix(A, rows, columns):
    return [[A[i][j] for j in columns] for i in rows]


def rational(A):
    return [[Fraction(value) for value in row] for row in A]


def determinant(A):
    """Independent fraction-free Bareiss determinant, with exact divisions."""
    A = [list(row) for row in A]
    if not A:
        return 1
    previous, sign, n = 1, 1, len(A)
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if A[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            A[pivot], A[k] = A[k], A[pivot]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = A[k][k] * A[i][j] - A[i][k] * A[k][j]
                assert numerator % previous == 0
                A[i][j] = numerator // previous
            A[i][k] = 0
        previous = A[k][k]
    return sign * A[-1][-1]


class LiteralGluingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = json.loads((ROOT / 'theory310-metric.json').read_text())
        cls.r = cls.p['reconstructive_receiver']

    def test_source_pins_and_native_energy_reconstruction(self):
        p, r = self.p, self.r
        for source in p['sources'] + [p['producer']]:
            self.assertEqual(file_sha(ROOT / source['path']), source['sha256'])
        native = json.loads((ROOT / 'theory173-k7-incidence-carrier.json').read_text())['boundary_matrices']['4']
        rows = [[0] * 20 for _ in range(120)]
        for i, j, value in native['entries']:
            rows[i][j] = value
        old = multiply(transpose(rows), rows)
        K = [row + [0] for row in old] + [[0] * 20 + [2]]
        v = [1] + [0] * 19 + [-1]
        K = [[a + v[i] * v[j] for j, a in enumerate(row)] for i, row in enumerate(K)]
        self.assertEqual(unpack_matrix(r['energy']), K)
        self.assertEqual(unpack_matrix(r['metric']), identity(21))
        self.assertEqual(unpack_matrix(r['external_loads']), [[int(i < 20), int(i == 20)] for i in range(21)])

    def test_primitive_intersections_and_spectral_spaces(self):
        r = self.r
        O, H = unpack_matrix(r['observed_integer_basis']), unpack_matrix(r['hidden_integer_basis'])
        LO, LH = unpack_matrix(r['observed_integer_left_inverse']), unpack_matrix(r['hidden_integer_left_inverse'])
        self.assertEqual(multiply(LO, O), identity(11))
        self.assertEqual(multiply(LH, H), identity(10))
        self.assertEqual(multiply(transpose(O), H), [[0] * 10 for _ in range(11)])
        K, E = unpack_matrix(r['energy']), unpack_matrix(r['external_loads'])
        Ko, Kh = rational(r['observed_operator']), rational(r['hidden_operator'])
        self.assertEqual(multiply(K, O), multiply(O, Ko))
        self.assertEqual(multiply(K, H), multiply(H, Kh))
        self.assertEqual(multiply(transpose(H), E), [[0] * 2 for _ in range(10)])
        # Full native Krylov reconstruction, not the producer's saturated
        # double-kernel method: exact rank proves these are the actual spaces.
        block, krylov = E, [[] for _ in range(21)]
        for _ in range(21):
            krylov = [a + b for a, b in zip(krylov, block)]
            block = multiply(K, block)
        self.assertEqual(rational_rank(krylov), 11)

    def test_smith_gluing_and_projector_exponent_not_order(self):
        r, g = self.r, self.p['native_gluing']
        F, U, V = [unpack_matrix(r[key]) for key in ('split_integer_basis', 'smith_left', 'smith_right')]
        D = [[g['smith_diagonal'][i] if i == j else 0 for j in range(21)] for i in range(21)]
        self.assertEqual(multiply(multiply(U, F), V), D)
        self.assertEqual(abs(determinant(U)), 1)
        self.assertEqual(abs(determinant(V)), 1)
        self.assertEqual(abs(determinant(F)), 1536)
        self.assertEqual(prod(g['smith_diagonal']), 1536)
        self.assertEqual(g['invariant_factors'], [2, 2, 2, 2, 2, 48])
        Pi = rational(r['projector'])
        self.assertEqual(multiply(Pi, Pi), Pi)
        self.assertEqual(transpose(Pi), Pi)
        self.assertEqual(Pi[1][1], Fraction(19, 48))
        self.assertEqual(lcm(*(x.denominator for row in Pi for x in row)), 48)
        O, H = unpack_matrix(r['observed_integer_basis']), unpack_matrix(r['hidden_integer_basis'])
        self.assertEqual(multiply(Pi, O), O)
        self.assertEqual(multiply(Pi, H), [[0] * 10 for _ in range(21)])
        self.assertNotEqual(g['exponent'], g['index'])

    def test_glue_graph_is_full_discriminant_anti_isometry(self):
        r = self.r
        glue = rational(r['fractional_split_glue'])
        Go, Gh = unpack_matrix(r['observed_metric']), unpack_matrix(r['hidden_metric'])
        go, gh = glue[:11], glue[11:]
        self.assertEqual(determinant(Go), 1536)
        self.assertEqual(determinant(Gh), 1536)
        for matrix in (multiply(Go, go), multiply(Gh, gh)):
            self.assertTrue(all(Fraction(value).denominator == 1 for row in matrix for value in row))
        bo = multiply(multiply(transpose(go), Go), go)
        bh = multiply(multiply(transpose(gh), Gh), gh)
        self.assertEqual(bo, rational(r['observed_glue_bilinear']))
        self.assertEqual(bh, rational(r['hidden_glue_bilinear']))
        self.assertTrue(all((a + b).denominator == 1 for ar, br in zip(bo, bh) for a, b in zip(ar, br)))
        seen_o, seen_h = set(), set()
        for word in product(range(2), range(2), range(2), range(2), range(2), range(48)):
            a, b = matrix_vector(go, word), matrix_vector(gh, word)
            seen_o.add(tuple(x % 1 for x in a))
            seen_h.add(tuple(x % 1 for x in b))
        # They are1536 distinct dual classes; Gram determinants1536 show
        # these are all of both discriminant groups, not partial subgroups.
        self.assertEqual(len(seen_o), 1536)
        self.assertEqual(len(seen_h), 1536)
        self.assertFalse(self.p['native_gluing']['even_lattice_quadratic_discriminant_claimed'])

    def test_full_reconstruction_keeps_metric_loads_and_native_glue(self):
        r = self.r
        F, Finv = unpack_matrix(r['split_integer_basis']), rational(r['inverse_split_basis'])
        self.assertEqual(multiply(F, Finv), identity(21))
        Gsplit = multiply(transpose(F), F)
        K = unpack_matrix(r['energy'])
        Ksplit = multiply(multiply(transpose(F), K), F)
        self.assertEqual(submatrix(Gsplit, range(11), range(11)), unpack_matrix(r['observed_metric']))
        self.assertEqual(submatrix(Gsplit, range(11, 21), range(11, 21)), unpack_matrix(r['hidden_metric']))
        self.assertEqual(multiply(multiply(transpose(Finv), Ksplit), Finv), K)
        self.assertEqual(multiply(multiply(transpose(Finv), Gsplit), Finv), identity(21))
        self.assertEqual(multiply(transpose(Finv), unpack_matrix(r['split_dual_loads'])), unpack_matrix(r['external_loads']))
        glue, lifts = rational(r['fractional_split_glue']), unpack_matrix(r['native_glue_lifts'])
        self.assertEqual(multiply(F, glue), lifts)
        U = unpack_matrix(r['smith_left'])
        expected = [[int(i == j) for j in range(15, 21)] for i in range(21)]
        self.assertEqual(multiply(U, lifts), expected)

    def test_future_ports_exact_reconstruction_and_minimum_four(self):
        future, r = self.p['future_ports'], self.r
        for name, count in (('one_new', 7), ('two_new', 8), ('three_new', 9), ('four_new', 10)):
            old = future[name]
            request = dict(coefficient='Z', receiver='native-K7-spectral-gluing', ports=[item['port'] for item in old['ports']])
            answer = integer_port_certificate(request)
            self.assertEqual(answer['hidden_dimensions_opened_jointly'], count)
            self.assertEqual(answer['ports'], old['ports'])
        L12 = rational(future['eigenvalue_12_eigenspace_basis'])
        Kh = rational(r['hidden_operator'])
        self.assertEqual(rational_rank(L12), 4)
        self.assertEqual(multiply(Kh, L12), [[12 * a for a in row] for row in L12])
        hostile = future['zero_gluing_label_nonzero_hidden_port']
        self.assertEqual(hostile['ports'][0]['gluing_labels'], [0] * 6)
        self.assertEqual(hostile['ports'][0]['observed_native_projection'], ['0'] * 21)
        self.assertEqual(hostile['hidden_dimensions_opened_jointly'], 3)
        # Fresh mixed ports: explicitly reassemble both coordinate and load
        # variance, not just dimension flags.
        ports = [[(3 * i + offset) % 5 - 2 for i in range(21)] for offset in (0, 2)]
        answer = integer_port_certificate(dict(coefficient='Z', receiver='native-K7-spectral-gluing', ports=ports))
        F = unpack_matrix(r['split_integer_basis'])
        for port, result in zip(ports, answer['ports']):
            coords = list(map(Fraction, result['observed_state_coordinates'] + result['hidden_state_coordinates']))
            self.assertEqual(matrix_vector(F, coords), port)
            self.assertEqual(matrix_vector(transpose(F), port), result['split_dual_load'])
            obs, hid = list(map(Fraction, result['observed_native_projection'])), list(map(Fraction, result['hidden_native_projection']))
            self.assertEqual([a + b for a, b in zip(obs, hid)], port)
            self.assertEqual(result['integral_separate_decomposition'], all(a.denominator == 1 for a in obs))

    def test_closed_schema_hostile_inputs(self):
        base = dict(coefficient='Z', receiver='native-K7-spectral-gluing', ports=[[0] * 21])
        for change in ({'coefficient': 'Q'}, {'receiver': 'synthetic'}, {'ports': []},
                       {'ports': [[True] + [0] * 20]}, {'ports': [[0.0] * 21]},
                       {'ports': [[9] + [0] * 20]}, {'ports': [[0] * 20]},
                       {'ports': [[0] * 21] * 5}, {'unexpected': 0}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                integer_port_certificate({**base, **change})
        self.assertEqual(integer_port_certificate(base)['hidden_dimensions_opened_jointly'], 0)

    def test_warm_calls_recheck_dependencies_and_packet_bytes(self):
        import theory310_metric_service as service
        request = dict(coefficient='Z', receiver='native-K7-spectral-gluing', ports=[[0] * 21])
        integer_port_certificate(request)
        actual_sha = service.file_sha
        changed = ROOT / self.p['sources'][0]['path']
        def altered_digest(path):
            return '0' * 64 if path == changed else actual_sha(path)
        with patch.object(service, 'file_sha', side_effect=altered_digest):
            with self.assertRaisesRegex(ValueError, 'pinned native source changed'):
                integer_port_certificate(request)
        integer_port_certificate(request)
        with patch.object(service, 'PACKET_SHA256', '0' * 64):
            with self.assertRaisesRegex(ValueError, 'packet byte digest mismatch'):
                integer_port_certificate(request)


HAVE_SAGE = 'sage.all' in sys.modules
if HAVE_SAGE:
    from sage.all import ZZ, QQ, matrix, vector, block_diagonal_matrix


@unittest.skipUnless(HAVE_SAGE, 'optional independent Sage reconstruction')
class SageGluingTests(unittest.TestCase):
    def test_fresh_native_kernel_and_smith_reconstruction(self):
        from theory310_metric import native_receiver, lattice_split
        packet = json.loads((ROOT / 'theory310-metric.json').read_text())
        K, G, E = native_receiver()
        # Build observed lattice as the integer kernel of an independently
        # rational-computed full Krylov left nullspace, then hidden similarly.
        block, krylov = E, E
        for _ in range(20):
            block = K * block
            krylov = krylov.augment(block)
        constraints = matrix(QQ, krylov).left_kernel().basis_matrix()
        mult = constraints.denominator()
        O = matrix(ZZ, mult * constraints).right_kernel().basis_matrix().transpose()
        H = O.transpose().right_kernel().basis_matrix().transpose()
        F = O.augment(H)
        savedO = matrix(ZZ, unpack_matrix(packet['reconstructive_receiver']['observed_integer_basis']))
        savedH = matrix(ZZ, unpack_matrix(packet['reconstructive_receiver']['hidden_integer_basis']))
        self.assertEqual(O.transpose().row_module(ZZ), savedO.transpose().row_module(ZZ))
        self.assertEqual(H.transpose().row_module(ZZ), savedH.transpose().row_module(ZZ))
        self.assertEqual(list(F.smith_form()[0].diagonal()), [1] * 15 + [2] * 5 + [48])
        self.assertEqual(abs(F.det()), 1536)

    def test_denominator_vs_index_and_nonunimodular_discriminant_hostiles(self):
        from theory310_metric import lattice_split
        K = block_diagonal_matrix(matrix(ZZ, [[1, -1], [-1, 1]]), matrix(ZZ, [[1, -1], [-1, 1]]))
        E = matrix(ZZ, [[1, 0], [1, 0], [0, 1], [0, 1]])
        unit = lattice_split(K, matrix.identity(ZZ, 4), E)
        self.assertEqual((unit['exponent'], unit['index']), (2, 4))
        self.assertEqual(unit['invariant_factors'], [2, 2])
        scaled = lattice_split(K, 2 * matrix.identity(ZZ, 4), E)
        self.assertEqual((scaled['exponent'], scaled['index']), (2, 4))
        self.assertFalse(scaled['unimodular_ambient_metric'])
        self.assertEqual(scaled['Gsplit'][:2, :2].det(), 16)
        self.assertNotEqual(scaled['Gsplit'][:2, :2].det(), scaled['index'])
        F = matrix(ZZ, [[1, 1], [0, 1]])
        G = F.inverse().transpose() * F.inverse()
        K = F.inverse().transpose() * matrix.diagonal(ZZ, [2, 3]) * F.inverse()
        E = F.inverse().transpose() * matrix(ZZ, [[1], [0]])
        integral = lattice_split(K, G, E)
        self.assertEqual((integral['exponent'], integral['index']), (1, 1))

    def test_new_port_profile_independent_full_native_krylov(self):
        from theory310_metric import native_receiver
        K, G, E = native_receiver()
        for indices, expected in (([1], 18), ([1, 2], 19), ([1, 2, 7], 20), ([1, 2, 7, 12], 21)):
            loads = E.augment(matrix.identity(ZZ, 21).matrix_from_columns(indices))
            block, krylov = loads, loads
            for _ in range(20):
                block = K * block
                krylov = krylov.augment(block)
            self.assertEqual(krylov.rank(), expected)


if __name__ == '__main__':
    unittest.main()
