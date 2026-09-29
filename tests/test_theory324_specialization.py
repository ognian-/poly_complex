import unittest
from fractions import Fraction as F
from theory324_specialization import fixture,receive_packet,determinant,rank

class StarCollision(unittest.TestCase):
 def test_fixture(self):
  r=receive_packet(fixture())
  self.assertEqual(r['flat_degree'],4)
  self.assertEqual(r['central_hilbert_profile'],[1,3])
  self.assertEqual(r['special_kernel_trace'],'3/4')
  self.assertEqual(r['evaluation_Gram_determinant'],'9/4096')
 def test_all_bounded_ranks(self):
  for d in range(1,13):
   for t in ('0','1/2','-1'):
    r=receive_packet({**fixture(),'slopes':['2']*d,'parameter':t})
    self.assertEqual(r['fibre_kernel_trace'],str(F(d if t=='0' else 1,4)))
 def test_rank_one_control(self):
  r=receive_packet({**fixture(),'slopes':['3'],'parameter':'0'})
  self.assertEqual(r['diffuse_reduced_log_limit'],'0')
  self.assertEqual(r['positive_block_determinant'],'1')
 def test_unequal_slopes(self):
  r=receive_packet({**fixture(),'slopes':['1/2','3/2']})
  self.assertEqual(r['determinant_factor_packet']['sigma'],'40/9')
 def test_metric_factors(self):
  self.assertEqual(receive_packet(fixture())['uniform_metric_singular_square_factors'],['1/6','6'])
 def test_guards(self):
  for k,v in [('metric','evaluation'),('coefficient','Z'),('trace','ordinary-matrix-Hilbert'),('slopes',['0']),
              ('slopes',[]),('parameter','2'),('parameter',True),('metric_bounds',['0','1','1','1'])]:
   with self.assertRaises(ValueError):receive_packet({**fixture(),k:v})
 def test_unknown_field(self):
  with self.assertRaises(ValueError):receive_packet({**fixture(),'proof':True})
 def test_elimination(self):
  self.assertEqual(determinant([[0,1],[2,3]]),-2)
  self.assertEqual(rank([[1,2],[2,4]]),1)
 def test_authority(self):
  r=receive_packet(fixture())
  self.assertTrue(r['metric_bounds_are_conditional_inputs_not_verified_metrics'])
  self.assertFalse(r['arbitrary_von_Neumann_operator_claim'])
  self.assertEqual(r['automatic_promotions'],0)
