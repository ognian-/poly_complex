import unittest
from theory319_producer import fixture,receive_packet
class Producer(unittest.TestCase):
    def test_normalization(self):
        r=receive_packet(fixture());self.assertEqual(r['untwisted_c2'],'-4');self.assertTrue(r['dimension_inequality_for_unique_Chow_extension'])
    def test_support_boundary(self):self.assertFalse(receive_packet({**fixture(),'dimension':2})['dimension_inequality_for_unique_Chow_extension'])
    def test_mixed(self):self.assertEqual(receive_packet({**fixture(),'root2':'1'})['mixed_correction'],'9')
    def test_not_geometric_binding(self):self.assertFalse(receive_packet(fixture())['cycle_constructed_by_this_service'])
    def test_guard(self):
        for d in [{'dimension':True},{'coefficient':'F2'},{'root1':'1.0'},{'bundle_exists':True}]:
            with self.assertRaises(ValueError):receive_packet({**fixture(),**d})
if __name__=='__main__':unittest.main()
