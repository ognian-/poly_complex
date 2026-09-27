import unittest
from theory293_mellin import gamma_power,example
class MellinTests(unittest.TestCase):
    def test_receiver(self):
        r=gamma_power(example());self.assertEqual(r['spectral_power_exponent'],'2');self.assertEqual(r['kernel_trace_rank'],0)
        self.assertEqual(r['large_time_terms'][0]['coefficient'],'2')
    def test_guards(self):
        for patch in ({'shape':'0'},{'power':'-1'},{'terms':True},{'time':'0'},{'receiver':'tube-algebra'},{'coefficient':'C'}):
            with self.assertRaises(ValueError):gamma_power({**example(),**patch})
    def test_elementary(self):
        r=gamma_power({**example(),'power':'1'})
        self.assertEqual([x['coefficient'] for x in r['large_time_terms']],['1','-1','1'])
if __name__=='__main__':unittest.main()
