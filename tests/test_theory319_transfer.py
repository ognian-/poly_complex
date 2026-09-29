import unittest
from theory319_transfer import fixture,receive_packet,shuffle

class Transfer(unittest.TestCase):
    def test_commutative(self):
        r=receive_packet(fixture());self.assertTrue(r['C_infinity_morphism']);self.assertEqual(r['suspended_shuffle_failures'],[])
    def test_shift(self):self.assertEqual(len(shuffle(wrong_sign=True)),2)
    def test_morphism_not_symmetry(self):
        for k in ['0','2','-1','1/2']:
            r=receive_packet({**fixture(),'p2_scale':k});self.assertFalse(r['C_infinity_morphism']);self.assertEqual(r['suspended_shuffle_failures'],[])
    def test_analytic_boundary(self):self.assertFalse(receive_packet(fixture())['geometric_filtered_homotopy_executed'])
    def test_guards(self):
        for d in [{'p2_scale':True},{'p2_scale':'2/2'},{'coefficient':'R'},{'receiver':'S,T'},{'certified':True}]:
            with self.assertRaises(ValueError):receive_packet({**fixture(),**d})
if __name__=='__main__':unittest.main()
