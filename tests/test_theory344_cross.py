import unittest
import theory344_cross as m

class FiniteHodge(unittest.TestCase):
    def test_exact_actual_spectrum(self):
        r=m.spectrum()
        self.assertEqual(r['zero_multiplicities'],[244,4])
        self.assertEqual(r['filled_one_spectrum'],{'0':4,'3':32,'6':96,'9':128,'12':64})
        self.assertEqual(r['exact_characteristic_polynomials_verified'],3)
    def test_cochain_and_fold(self):
        self.assertTrue(m.cochain_descent()['winding_square_coboundary_zero'])
        self.assertFalse(m.cochain_descent()['isolated_edge_descends'])
        self.assertEqual(m.fold()['integral_cokernel'],[3]*4)
        self.assertEqual(m.fold()['F3_rank'],0)
    def test_modes(self):
        for mode in m.MODES:self.assertTrue(m.receive_packet(m.fixture(mode))['accepted'])
    def test_no_implicit_atlas_metric_or_cast(self):
        for key,val in [('incidence','atlas-adjacency'),('metric','unspecified'),('coefficient','F3-Hilbert'),('automatic_promotions',1)]:
            p=m.fixture();p[key]=val
            with self.assertRaises(ValueError):m.receive_packet(p)

if __name__=='__main__':unittest.main()
