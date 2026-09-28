import unittest
from copy import deepcopy
from theory307_probe import fixtures
from theory307_interfaces import SPECS
class TestInterfaces(unittest.TestCase):
    def test_examples(self):
        for row,spec in zip(fixtures(),SPECS):self.assertEqual(spec[3](row[4])['status'],'constructed')
    def test_boundaries(self):
        for row,spec in zip(fixtures(),SPECS):
            for key,value in [('receiver','geometric-ID'),('coefficient','C')]:
                with self.assertRaises(ValueError):spec[3]({**row[4],key:value})
    def test_metric_expression(self):
        v=deepcopy(fixtures()[2][4]);v['components'][0]['K'][0][0]='1e1000000000'
        with self.assertRaises(ValueError):SPECS[2][3](v)
if __name__=='__main__':unittest.main()
