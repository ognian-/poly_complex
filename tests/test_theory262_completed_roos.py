import unittest
from copy import deepcopy
from theory262_completed_roos import *


class CompleteTest(unittest.TestCase):
    def test_actual_countable_schema(self):
        r=construct(fixture())
        self.assertTrue(all(r['checks'].values()))
        self.assertTrue(r['nonzero_correction'])
        self.assertTrue(r['uncorrected_homotopy_defect']['coefficients'])
        self.assertFalse(r['solid_realization_verified'])
    def test_bad_bond(self):
        p=fixture();p['bond'][1][1][1]+=1
        with self.assertRaises(GuardError):construct(p)
    def test_topology_not_inferred(self):
        p=fixture();p['topology']='bounded-product'
        with self.assertRaises(GuardError):construct(p)
    def test_wrong_grading(self):
        p=fixture();p['degrees'][0]=1
        with self.assertRaises(GuardError):construct(p)
    def test_normalization_required(self):
        p=fixture();p['s'][0][3]=1
        with self.assertRaises(GuardError):construct(p)
    def test_higher_polynomial_bond(self):
        p=fixture();p['bond']+=deepcopy(p['bond'])
        self.assertTrue(construct(p)['all_stage_identity'])


if __name__=='__main__':unittest.main()
