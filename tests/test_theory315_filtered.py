import unittest
from theory315_filtered import modal,certificate
class FilteredSpectral(unittest.TestCase):
    def test_modes(self):self.assertEqual(modal(-3,4)['eigenvalue'],27)
    def test_multiplicities(self):
        r=certificate()['initial_mean_zero_spectrum'];self.assertEqual(r[0]['multiplicity'],2);self.assertEqual(r[8]['multiplicity'],6)
    def test_zero_guard(self):
        with self.assertRaises(ValueError):modal(0,0)
        with self.assertRaises(ValueError):modal(True,1)
if __name__=='__main__':unittest.main()
