import unittest
from theory328_incident import *


class IncidentTests(unittest.TestCase):
    def test_rank3(self):self.assertEqual(receive_packet(fixture())['minimum_segment_count'],3)
    def test_rank1(self):
        p=fixture();p['offset_rows']=[['1','2','0','0','0'],['2','4','0','0','0'],['0']*5]
        self.assertEqual(receive_packet(p)['minimum_segment_count'],1)
    def test_nondecomposable(self):
        p=fixture();p['wedge_degree']=3;p['beta']=[[[0,1,2],'1'],[[0,3,4],'1']]
        p['offset_rows']=[['1','0','0','0','0'],['2','0','0','0','0'],['0']*5]
        self.assertEqual(receive_packet(p)['minimum_segment_count'],1)
    def test_nonzero_beta(self):
        p=fixture();p['beta']=[]
        with self.assertRaises(ValueError):receive_packet(p)
    def test_nonincident(self):
        p=fixture();p['offset_rows'][2]=['0','0','0','1','0']
        with self.assertRaises(ValueError):receive_packet(p)
    def test_zero_offset(self):
        p=fixture();p['offset_rows']=[['0']*5]*3
        self.assertEqual(receive_packet(p)['minimum_segment_count'],0)


if __name__=='__main__':unittest.main()
