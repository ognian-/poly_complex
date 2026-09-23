import unittest

from theory253_corpus_pilots import bicomplex_page2, f2_terminal_family


class SourcePilots(unittest.TestCase):
    def test_terminal_ambiguity(self):
        row = f2_terminal_family()
        self.assertEqual(row["isomorphism_classes"], 3)
        self.assertEqual(row["projective_line_F2_count"], 3)
        self.assertEqual(set(row["terminal_arrow_pairs"]),
                         {(0, 1), (1, 0), (1, 1)})

    def test_bicomplex_zigzag(self):
        row = bicomplex_page2()
        for key in ("d0_squared_zero", "d1_squared_zero", "anticommute",
                    "strong_retract", "side_conditions", "page1_differential_zero",
                    "delta2_a_to_d", "delta2_only_nonzero_entry"):
            self.assertTrue(row[key], key)
        self.assertEqual(row["e2_rank_over_Q"], 2)
        self.assertFalse(row["bv_rank_one_guard_met"])


if __name__ == "__main__":
    unittest.main()
