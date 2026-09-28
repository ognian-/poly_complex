import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import theory313_metric as m

class CoupledMetric(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.c=m.certificate()
    def test_staged_response(self):
        self.assertEqual(self.c['staged_responses'],[self.c['response']]*2)
    def test_visible_modes(self):
        self.assertEqual(self.c['visible_modes'],3)
        self.assertNotEqual(self.c['response'],self.c['dropped_coupling_response'])
    def test_integral_extension(self):
        self.assertEqual(self.c['total_glue'],'Z/4')
        self.assertEqual(self.c['grouping_stage_indices']['UV_then_W'],[2,2])
        self.assertEqual(self.c['grouping_stage_indices']['UW_then_V'],[1,4])
    def test_integer_versus_continuous(self):
        self.assertEqual(self.c['boundary_one_integral_minimum'],25)
        self.assertEqual(self.c['continuous_minimum'],'50/19')
        self.assertEqual(len(self.c['minimizers']),2)
    def test_removable_stage_pole(self):
        r=m.response_at('10')
        self.assertEqual(r['response'],'-1/5')
        self.assertFalse(r['W_first_stage_available'])
        self.assertTrue(r['V_first_stage_available'])
    def test_frequency_guard(self):
        for x in (True,1,1.5,'nan','1/0','x','1.0',''):
            with self.assertRaises(ValueError):m.response_at(x)

if __name__=='__main__':unittest.main()
