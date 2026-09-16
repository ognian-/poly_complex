import unittest
import theory168_tree_transfer as lane


class TreeTransferTests(unittest.TestCase):
    def test_panel(self):
        p=lane.build_panel();self.assertEqual(p["failures"],0)
        self.assertEqual(p["operations"]["3"]["nonzero_input_words"],6)
        self.assertEqual(p["K4"]["nontrivial_boundaries"],30)
        self.assertEqual(p["K4"]["nonzero_face_terms"],60)
        self.assertEqual(len(p["missing_Koszul_control"]["failures"]),6)


if __name__=="__main__":unittest.main()
