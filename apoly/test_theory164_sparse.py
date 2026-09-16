#!/usr/bin/env python3
import unittest
from fractions import Fraction as Q
from theory164_common import ROOT
from theory164_sparse import SparseMatrixQ,atlas_sidecar_census

class SparseTests(unittest.TestCase):
 def test_algebra(self):
  a=SparseMatrixQ.from_dense([[1,0,2],[0,3,0]]);self.assertEqual(a.rank(),2);self.assertEqual(a.transpose().transpose(),a);self.assertEqual(a.matmul(a.transpose()).to_dense(),[[Q(5),Q(0)],[Q(0),Q(9)]])
 def test_atlas_squares(self):
  p=atlas_sidecar_census(ROOT,"atlas-deltas/theory163/atlas/manifest.json");self.assertFalse(p["chart"]["boundary_square_failures"]);self.assertEqual(p["rejected_phase_star"]["kernel_dimension"],0)
if __name__=="__main__":unittest.main()
