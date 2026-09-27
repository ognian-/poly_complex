"""Post-blind orthogonal source guards and alternate reconstruction paths."""
from fractions import Fraction as F
import unittest
try:
    from . import theory289_search as sq
    from .test_theory289_search import request, receipt, decoded
    from . import theory288_search as old
except ImportError:
    import theory289_search as sq
    from test_theory289_search import request, receipt, decoded
    import theory288_search as old


class SourceGuardTests(unittest.TestCase):
    def test_cyclic_is_not_regular_for_noncommuting_matrices(self):
        # x v=0 but x y v=v: Ann(v) is not a two-sided ideal.
        x = ((F(0), F(1)), (F(0), F(0)))
        y = ((F(0), F(0)), (F(1), F(0)))
        xy = sq._matmul(x, y)
        self.assertEqual(tuple(row[0] for row in x), (0, 0))
        self.assertEqual(tuple(row[0] for row in y), (0, 1))
        self.assertEqual(tuple(row[0] for row in xy), (1, 0))
        self.assertNotEqual(xy, sq._matmul(y, x))

    def test_cubic_regular_cyclic_basis_is_exact(self):
        r = receipt("cubic-algebra-section")
        t = tuple(tuple(decoded(v) for v in row) for row in r["extension_multiplication"])
        one, x = (F(1), F(0), F(0)), (F(0), F(1), F(0))
        x2 = sq._bilinear(t, x, x)
        self.assertEqual((one, x, x2), sq._basis(3))
        self.assertEqual(sq._bilinear(t, x, x2), sq._zero(3))

    def test_triangle_section_gauge_identifies_split_extension(self):
        p = request("triangle-coboundary")
        twisted = sq.check_square_zero_extension(p)
        h = tuple(decoded(row) for row in twisted["algebra_splitting"]["section"])
        p["receiver"]["cocycle"] = [[[[0, 1] for _ in range(3)] for _ in range(3)] for _ in range(3)]
        untwisted = sq.check_square_zero_extension(p)
        t = tuple(tuple(decoded(v) for v in row) for row in twisted["extension_multiplication"])
        t0 = tuple(tuple(decoded(v) for v in row) for row in untwisted["extension_multiplication"])
        def phi(a):
            ha = tuple(sum(a[i] * h[i][j] for i in range(3)) for j in range(3))
            return a[:3] + tuple(a[3+j] - ha[j] for j in range(3))
        for a in sq._basis(6):
            for b in sq._basis(6):
                self.assertEqual(phi(sq._bilinear(t, a, b)), sq._bilinear(t0, phi(a), phi(b)))

    def test_old_central_receiver_is_preserved_on_shared_finite_input(self):
        p = {"kind": "polynomial", "coefficient": "Q", "receiver": {
             "presentation": "central-dual-number", "base_quiver": {
             "vertices": ["V"], "arrows": [], "relations": []},
             "epsilon_loops": [{"id": "eps", "vertex": "V"}]},
             "cutoff": 0, "degree_bound": 0, "side": "left", "projectives": ["V"],
             "observer": "regular", "terms": [{"source": "V", "target": "V", "arrows": ["eps"], "coefficient": [1, 1]}]}
        old_result = old.check_dual_path_defect(p)
        new_result = receipt("central-ideal-middle")
        self.assertEqual(old_result["sparse_operator"], new_result["sparse_operator"])
        self.assertEqual(old_result["full_algebra_dimension"], new_result["dimensions"]["extension"])


if __name__ == "__main__":
    unittest.main()
