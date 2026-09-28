import unittest
import sympy as s
from theory302_metric import Box, centered, recover, observations, small_probe_separator
from theory301_metric import forward

class Metric(unittest.TestCase):
    def packet(self):return forward([(-1,s.Rational(1,2)),(0,s.Rational(1,2)),(1,s.Rational(1,2))],[1,2,3],1)
    def test_exact(self):
        out=recover(1,[1,2,3],observations(self.packet()))
        self.assertEqual(out['address_matching'],'unique')
        for row in out['rows']:
            c=row['codes'][0];self.assertEqual(row['p'],Box(c-2,c-2));self.assertEqual(row['h'],Box(s.Rational(1,2),s.Rational(1,2)))
    def test_enclosures(self):
        for err in [s.Rational(1,10**k) for k in range(4,8)]:
            out=recover(1,[1,2,3],observations(self.packet(),err))
            self.assertEqual(out['address_matching'],'unique')
            for row in out['rows']:
                self.assertTrue(row['p'].contains(row['codes'][0]-2));self.assertTrue(row['h'].contains(s.Rational(1,2)))
    def test_signed_division(self):self.assertEqual(Box(-3,-1)/Box(2,4),Box(-s.Rational(3,2),-s.Rational(1,4)))
    def test_overlap_rejected(self):
        obs=observations(self.packet());obs[0]['lambda_error']=s.Rational(1,10)
        with self.assertRaises(ValueError):recover(1,[1,2,3],obs)
    def test_nonpositive_rejected(self):
        obs=observations(self.packet());obs[0]['residue_entry_error']=1
        with self.assertRaises(ValueError):recover(1,[1,2,3],obs)
    def test_no_native_promotion(self):
        # Positive total, disjoint pole, but a non-rank-one residue: a conditional box, not realization.
        out=recover(1,[1],[{'lambda':1,'lambda_error':0,'residue':[[1,0],[0,1]],'residue_entry_error':0}])
        self.assertEqual(out['address_matching'],'unique');self.assertFalse(out['native_realization_certified'])
    def test_ambiguous_labels(self):
        out=recover(1,[1,2], [{'lambda':1,'lambda_error':0,'residue':[[s.Rational(5,2),0],[0,0]],'residue_entry_error':s.Rational(1,8)},
          {'lambda':2,'lambda_error':0,'residue':[[10,0],[0,0]],'residue_entry_error':s.Rational(1,2)}])
        self.assertEqual(out['address_matching'],'unresolved')
    def test_bounds_not_native_extraction(self):
        out=recover(1,[1,2,3],observations(self.packet()));self.assertFalse(out['pole_extraction_certified'])
    def test_small_probe(self):
        r=small_probe_separator();self.assertGreater(r['bound'],0);self.assertGreater(r['fixed_geometry_distance'],0)
    def test_grammar_rejects_float(self):
        with self.assertRaises(ValueError):centered(1.0,0)
        with self.assertRaises(ValueError):Box(2,1)
        with self.assertRaises(ValueError):recover(0,[1],[])

if __name__=='__main__':unittest.main()
