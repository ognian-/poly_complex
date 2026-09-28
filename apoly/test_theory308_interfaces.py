import unittest
from theory308_interfaces import cellular,carry
class TestInterfaces(unittest.TestCase):
    def packet(self):return {'coefficient':'Z','receiver':'addressed-K7-CW-spring','degree':2,'mode':'incidence','port':'facet'}
    def test_torsion_separator(self):
        a=cellular(self.packet());b=cellular({**self.packet(),'mode':'weight'})
        self.assertEqual(a['H3_unfilled']['torsion'],[2]);self.assertEqual(b['H3_unfilled']['torsion'],[])
    def test_balanced(self):self.assertTrue(cellular({**self.packet(),'port':'balanced'})['top_cycle_survives'])
    def test_guards(self):
        for k,v in [('degree',True),('degree',0),('degree',9),('receiver','chain-ID'),('coefficient','Q'),('mode','polyhedral'),('port','unknown')]:
            with self.assertRaises(ValueError):cellular({**self.packet(),k:v})
if __name__=='__main__':unittest.main()
