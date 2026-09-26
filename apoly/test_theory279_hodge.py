import unittest

from apoly import theory279_hodge as h


class Hodge279Tests(unittest.TestCase):
    def test_full_diagonal_stabilizer(self):
        self.assertEqual(len(h.diagonal_group()), 4096)
        self.assertEqual(len(h.stabilizer(h.diagonal_group())), 512)

    def test_receiver_and_boundaries(self):
        result = h.run()
        self.assertEqual(result["algebraic_candidate_dimension"], 2)
        self.assertEqual(result["single_cycle_invariants"][1]["weight"], 6)
        self.assertFalse(result["cycle_coordinates_evaluated"])

    def test_tate_convention(self):
        self.assertEqual(h.twisted((4, 0, 0), (4, 0, 0)), (0, 1, 2))

    def test_boundary_polynomial_identities(self):
        self.assertTrue(h.boundary_identities())


if __name__ == "__main__":
    unittest.main()
