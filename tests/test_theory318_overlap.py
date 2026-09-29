import unittest
from theory318_overlap import receive_packet,fixture
class Overlap(unittest.TestCase):
    def test_actual_log(self):
        r=receive_packet(fixture());self.assertFalse(r['global_primitive_correction_exists']);self.assertEqual(r['harmonic_energy'],'1/4')
    def test_exact_correction(self):
        r=receive_packet({**fixture(),'overlap_defect':['2','2']});self.assertEqual(r['correcting_constants'],['0','-2'])
    def test_cover_retains_period(self):
        r=receive_packet({**fixture(),'cover_degree':37});self.assertEqual(r['pulled_back_obstruction'],'37')
    def test_guards(self):
        for b in [{'trace':'0'},{'cover_degree':True},{'overlap_defect':['1']},{'coefficient':'L-infinity-of-z'},{'extra':0}]:
            with self.assertRaises(ValueError):receive_packet({**fixture(),**b})
if __name__=='__main__':unittest.main()
