import unittest
import sympy as s
from theory307_characters import projectors, certificate, nodal_control, encode


class SignCharacters(unittest.TestCase):
    def test_regular_representation(self):
        generators = [s.zeros(4), s.zeros(4)]
        for bit in range(2):
            for col in range(4):
                generators[bit][col ^ (1 << bit), col] = 1
        ps = projectors(generators)
        self.assertEqual(sum(ps.values(), s.zeros(4)), s.eye(4))
        self.assertTrue(all(P.rank() == 1 for P in ps.values()))
        for a, P in ps.items():
            for b, Q in ps.items():
                self.assertEqual(P * Q, P if a == b else s.zeros(4))

    def test_nodal_characters(self):
        for eta in ((1, 0, 0, 0), (1, 1, 1, 0), (1, 1, 1, 1)):
            rows = nodal_control(eta)
            self.assertEqual([r["total"] for r in rows], [1, 3, 5, 5, 2])
            self.assertEqual([r["trivial_rank"] for r in rows], [1, 3, 4, 3, 1])
            self.assertEqual([r["eta_rank"] for r in rows], [0, 0, 1, 2, 1])
            self.assertTrue(all(not r["other_nonzero"] for r in rows))

    def test_rational_change_of_basis(self):
        T = s.Matrix([[1, 2, 0], [0, 1, 3], [0, 0, 1]])
        gs = [s.diag(1, -1, 1), s.diag(1, 1, -1)]
        original = projectors(gs)
        transported = projectors([T*A*T.inv() for A in gs])
        self.assertTrue(all(transported[k] == T*P*T.inv() for k, P in original.items()))

    def test_intertwiner_naturality(self):
        left = [s.diag(1, -1)]
        right = [s.diag(1, -1, -1)]
        T = s.Matrix([[2, 0], [0, 3], [0, 1]])
        self.assertEqual(T*left[0], right[0]*T)
        self.assertTrue(all(T*P == projectors(right)[k]*T for k, P in projectors(left).items()))

    def test_hard_group_guards(self):
        with self.assertRaises(ValueError):
            projectors([s.Matrix([[0, -1], [1, -1]])])  # order three, not exponent two
        with self.assertRaises(ValueError):
            projectors([s.diag(1, -1), s.Matrix([[0, 1], [1, 0]])])
        with self.assertRaises(ValueError):
            projectors([s.Matrix([[1, 1], [0, 1]])])

    def test_literal_api(self):
        packet = {"coefficient": "Q", "receiver": "finite-rational-commuting-involutions",
                  "generators": [encode(s.diag(1, -1))]}
        result = certificate(packet)
        self.assertEqual(result["status"], "constructed")
        self.assertFalse(result["automatic_promotions"])
        for key, value in (("coefficient", "C"), ("receiver", "ChowCorresp"), ("generators", [[[True]]])):
            with self.assertRaises(ValueError):
                certificate({**packet, key: value})

    def test_preparse_resource_guard(self):
        packet = {"coefficient": "Q", "receiver": "finite-rational-commuting-involutions"}
        for value in ("1e1000000000", "1.0", "1_000", "1+1", " 1 ", "1/0", "1/-2"):
            with self.assertRaises(ValueError):
                certificate({**packet, "generators": [[[value]]]})


if __name__ == "__main__":
    unittest.main()
