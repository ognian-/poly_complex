import sys
from pathlib import Path
import unittest
from fractions import Fraction
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
from theory314_metric import family,minimum,energy,PORTS

class Metric(unittest.TestCase):
    def test_periods_and_visibility(self):
        self.assertEqual([family(p)['correction_period'] for p in PORTS],[76,5,59,22])
        self.assertTrue(all(family(p)['visible_modes']==3 for p in PORTS))

    def test_complete_residue_witnesses(self):
        for p in PORTS:
            f=family(p)
            for row in f['residues']:
                self.assertEqual(row['correction']=='0',row['residue']==0)
                for x in row['minimizers']:
                    self.assertEqual(energy(x),row['minimum'])
                    self.assertEqual(sum(a*b for a,b in zip(f['covector'],x)),row['residue'])

    def test_period_translation_and_symmetry(self):
        for p in PORTS:
            f=family(p);period=f['correction_period'];a=Fraction(f['continuous_energy_coefficient'])
            for n in range(-9,10):
                v=minimum(n,p); w=minimum(n+period,p)
                self.assertEqual(v['minimum'],minimum(-n,p)['minimum'])
                self.assertEqual(w['minimum']-v['minimum'],a*(2*n*period+period*period))

    def test_old_boundary_and_large_integer(self):
        self.assertEqual(minimum(1)['minimum'],25)
        self.assertEqual(minimum(76)['correction'],'0')
        self.assertEqual(minimum(10**12)['minimum'],minimum(-10**12)['minimum'])

    def test_hostile(self):
        for n in (True,1.0,Fraction(1,1),'1'):
            with self.assertRaises(ValueError):minimum(n)
        with self.assertRaises(ValueError):minimum(1,'unsupplied')

if __name__=='__main__':unittest.main()
