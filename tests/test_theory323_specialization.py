from fractions import Fraction as F
import unittest
import theory323_specialization as s

class GeometricSliceTests(unittest.TestCase):
 def test_relations_and_first_column_faithfulness(self):
  for t in map(F,['0','1/3','-1','1']):
   A,B=s.matrices(t)
   for a,b,c in ((1,2,3),(-2,0,1),(0,1,-1)):
    I=[[F(i==j) for j in range(3)] for i in range(3)]
    M=s.plus(s.plus(s.scale(a,I),s.scale(b,A)),s.scale(c,B))
    self.assertEqual([row[0] for row in M],[a,b,c])
 def test_slice_substitution(self):
  for t in map(F,['0','1/2','-1']):
   A,B=s.matrices(t);I=[[F(i==j) for j in range(3)] for i in range(3)]
   W=s.plus(s.scale(2*t,I),s.scale(-1,s.plus(A,B)))
   zero=[[F(0)]*3 for _ in range(3)]
   self.assertEqual(s.mm(s.plus(W,s.scale(-t,I)),A),zero)
   self.assertEqual(s.mm(W,B),zero)
 def test_nonmonogenic_central_algebra(self):
  A,B=s.matrices(F(0));Z=[[F(0)]*3 for _ in range(3)]
  for X in (A,B):
   for Y in (A,B):self.assertEqual(s.mm(X,Y),Z)
  self.assertNotEqual(A,B);self.assertNotEqual(A,Z);self.assertNotEqual(B,Z)
  J=[[F(0),F(0),F(0)],[F(1),F(0),F(0)],[F(0),F(1),F(0)]]
  self.assertNotEqual(s.mm(J,J),Z)
 def test_independent_moments_from_matrix_polynomial_samples(self):
  for t in map(F,['0','1/7','1/2','1']):
   C=s.plus(*s.matrices(t));L=s.mm(s.trans(C),C);P=L
   for n in range(1,9):
    expected=sum(c*t**(2*j) for j,c in enumerate(s.moment_polys(n)[n]))
    self.assertEqual(s.tr(P),expected);P=s.mm(P,L)
 def test_exact_first_moment_and_kernel(self):
  a=s.receive_packet(s.fixture());self.assertEqual(a['diffuse_moments'][1],'29/36')
  self.assertEqual(a['fibre_kernel_trace'],'1/3');self.assertEqual(a['special_fibre_kernel_trace'],'2/3')
 def test_evaluation_map(self):
  for t in ('1','1/2','-1'):
   a=s.receive_packet({**s.fixture(),'parameter':t});self.assertNotEqual(a['evaluation_Gram_determinant'],'0')
  self.assertEqual(s.receive_packet({**s.fixture(),'parameter':'0'})['evaluation_Gram_determinant'],'0')
 def test_hostile_fields(self):
  for p in ({},None,[],{**s.fixture(),'inferred_trace':True},{**s.fixture(),'coefficient':'Q'},
    {**s.fixture(),'metric':'evaluation'},{**s.fixture(),'parameter':'2/4'},
    {**s.fixture(),'epsilon':'0'},{**s.fixture(),'moment_order':True}):
   with self.assertRaises(ValueError):s.receive_packet(p)
 def test_bounds_and_copy(self):
  p=s.fixture();r=s.receive_packet(p);r['input']['basis'][0]='wrong'
  self.assertEqual(p,s.fixture())
  for key,v in [('moment_order',13),('parameter','2'),('alpha','0')]:
   with self.assertRaises(ValueError):s.receive_packet({**p,key:v})
 def test_nonclaims(self):
  r=s.receive_packet(s.fixture())
  for k in ('same_length_implies_same_algebra','uniform_log_control_inferred_from_samples',
    'trace_or_metric_canonical','global_elliptic_finite_family_claimed','higher_regulator_computed'):
   self.assertIs(r[k],False)

if __name__=='__main__':unittest.main()
