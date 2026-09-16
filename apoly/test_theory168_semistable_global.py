import unittest
import theory168_semistable_global as lane


class SemistableGlobalTests(unittest.TestCase):
    def test_panel(self):
        p=lane.build_panel(); self.assertEqual(p["failures"],0)
        self.assertEqual(p["normalization"]["normalization_genus"],0)
        self.assertEqual(p["strata"]["generic"]["normalization_genus"],2)
        self.assertTrue(p["limit_mixed_Hodge_shadow"]["specialization_image_is_common_kernel"])
        self.assertTrue(p["predecessor_comparison"]["all_exact"])


if __name__ == "__main__": unittest.main()
