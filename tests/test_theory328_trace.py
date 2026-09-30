from copy import deepcopy
from fractions import Fraction as F
import unittest

import theory328_trace as r


class NonabelianTraceTests(unittest.TestCase):
    def test_actual_nonabelian_group_and_regular_spectrum(self):
        self.assertNotEqual(r.compose(r.TRANS, r.CYCLE), r.compose(r.CYCLE, r.TRANS))
        q = 6
        eye = r.identity(q)
        h = r.add(r.scale(eye, 4), r.scale(r.translation(1, r.TRANS), -2),
                  r.scale(r.translation(1, r.CYCLE), -1),
                  r.scale(r.translation(1, r.inverse(r.CYCLE)), -1))
        for value, multiplicity in r.WEIGHTS[0].items():
            self.assertEqual(q-r.rank(r.add(h, r.scale(eye, -value))), multiplicity)
        c = r.complex_matrices(1, F(1))
        self.assertEqual(c["laplacians"][0], h)

    def test_native_d_squared_and_nonabelian_deck_squares(self):
        n, radius = 2, F(5, 4)
        c = r.complex_matrices(n, radius)
        self.assertEqual(r.matmul(c["d1"], c["d0"]), r.zeros(12*n, 6*n))
        for g in r.S3:
            for shift in range(n):
                left = r.translation(n, g, shift, "left")
                one, two = r.block_diagonal(left, left, left), r.block_diagonal(left, left)
                self.assertEqual(r.matmul(c["d0"], left), r.matmul(one, c["d0"]))
                self.assertEqual(r.matmul(c["d1"], one), r.matmul(two, c["d1"]))

    def test_full_product_laplacian_not_diagonal_edge_shortcut(self):
        n, radius = 2, F(3, 2)
        c = r.complex_matrices(n, radius)
        q = 6*n
        a, b, t = [c[k] for k in ("A", "B", "T")]
        dh = a+b
        hv, he = r.matmul(r.transpose(dh), dh), r.matmul(dh, r.transpose(dh))
        circle = r.matmul(r.transpose(t), t)
        vertex = r.add(hv, circle)
        edge = r.add(he, r.block_diagonal(circle, circle))
        self.assertEqual(c["laplacians"], [vertex, r.block_diagonal(edge, vertex), edge])
        # A and B do not commute; silently substituting a 2-torus is false.
        self.assertNotEqual(r.matmul(a, b), r.matmul(b, a))

    def test_exact_native_determinants_match_shifted_products(self):
        for n in (1, 2, 3):
            c = r.complex_matrices(n, F(3, 2))
            self.assertEqual(r.determinant(c["laplacians"][0]), r.reduced_product(n, F(3, 2), r.WEIGHTS[0]))
        c = r.complex_matrices(1, F(3, 2))
        for p in (1, 2):
            self.assertEqual(r.determinant(c["laplacians"][p]), r.reduced_product(1, F(3, 2), r.WEIGHTS[p]))

    def test_critical_pseudodeterminant_and_all_degree_kernels(self):
        n = 2
        c = r.complex_matrices(n, F(1))
        for p, kernel in enumerate((1, 8, 7)):
            lap = c["laplacians"][p]
            self.assertEqual(len(lap)-r.rank(lap), kernel)
            self.assertEqual(r.determinant(lap), 0)
        lap = c["laplacians"][0]
        cofactor = r.determinant([row[1:] for row in lap[1:]])
        self.assertEqual(6*n*cofactor, r.reduced_product(n, 1, r.WEIGHTS[0]))
        packet = r.receive_packet({**r.fixture("critical"), "degree": 1})
        self.assertEqual([p["kernel_dimension"] for p in packet["certificates"]], [1, 8, 7])
        self.assertTrue(all(p["Haar_log_interval"] is not None for p in packet["certificates"]))

    def test_circle_recurrence_independent_scalar_matrix(self):
        for n in (1, 2, 3, 5):
            for shift in (0, 3, 4, 7):
                radius = F(5, 4)
                lap = [[F(0)]*n for _ in range(n)]
                for j in range(n):
                    lap[j][j] += shift+radius**2+1
                    lap[(j+1) % n][j] -= radius
                    lap[(j-1) % n][j] -= radius
                self.assertEqual(r.determinant(lap), r.circle_shift_determinant(n, radius, shift))
        for n in range(1, 12):
            self.assertEqual(r.circle_shift_determinant(n, F(3, 2), 0), (F(3, 2)**n-1)**2)

    def test_packet_guard_and_copy_hostiles(self):
        for key, value in (("deck_action", "diagonal-character"), ("receiver", "arbitrary-Gamma"),
                           ("kernel_convention", "ordinary-determinant"), ("trace", "one-over-n"),
                           ("degree", True), ("degree", 1.0), ("circle_holonomy", 1),
                           ("circle_holonomy", "0"),
                           ("circle_holonomy", str(1+2**300)+"/"+str(2**300))):
            with self.assertRaises(ValueError):
                r.receive_packet({**r.fixture(), key: value})
        with self.assertRaises(ValueError):
            r.receive_packet({**r.fixture(), "torsion": True})
        p = r.fixture()
        old = deepcopy(p)
        r.receive_packet(p)
        self.assertEqual(p, old)


if __name__ == "__main__":
    unittest.main()
