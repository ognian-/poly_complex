import unittest
import theory168_affine_ball as lane


class AffineBallTests(unittest.TestCase):
    def test_panel(self):
        p=lane.build_panel();self.assertEqual(p["failures"],0)
        self.assertEqual([p["incidence"][k] for k in ("vertices","edges","triangles")],[113,343,231])
        self.assertTrue(p["collapse"]["collapses_to_origin"])
        self.assertEqual(p["apartment"]["boundary_vertices"],12)
        self.assertTrue(p["radial_convolution"]["weighted_self_adjoint"])


if __name__=="__main__":unittest.main()
