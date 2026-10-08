from pathlib import Path
from fractions import Fraction as F
import importlib.util,sys,unittest
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('theory358_sparse_ancilla_native',D/'producer.py');native=importlib.util.module_from_spec(spec);sys.modules[spec.name]=native;spec.loader.exec_module(native)
class ActualSparseAncillaBoundary(unittest.TestCase):
 def test_no_dense_identity_even_large_native_address(self):
  for n in [7,257,10**12]:
   out=native.receive_packet(native.fixture(n))
   self.assertEqual(out['density']['stored_nonzero_sparse_entries'],4)
   self.assertEqual(out['expected_density']['stored_nonzero_sparse_entries'],324)
   self.assertEqual(out['expected_density']['dimension'],81*n)
   self.assertEqual(out['evaluations'][0]['native_column_address'],n+1)
   self.assertEqual(out['actual_Gamma_clock']['normalization_coefficients'],['1','0','0','0','0'])
   self.assertEqual(len(out['actual_Gamma_clock']['square_coefficient_blocks']),15)
   self.assertFalse(out['dense_identity_allocated'])
   self.assertFalse(out['scalar_refresh_is_actual_gamma_clock'])
 def test_generic_n1_port_is_separate_from_entangled_witness(self):
  p=native.fixture(1)
  for row in p['gram_vectors'][0]:row['ancilla']=0
  p['evaluation_pairs']=[[0,0,1,0],[0,0,0,0],[2,0,2,0]]
  out=native.receive_packet(p)
  self.assertEqual(out['density']['normalized_trace'],'1')
  self.assertEqual(out['expected_density']['normalized_trace'],'1')
  self.assertFalse(out['spectral_witness'])
  self.assertNotIn('actual_clock_spectral_witness',out['actual_Gamma_clock'])
 def test_sparse_products_match_independent_dense_n1_reference(self):
  A=native.SparsePlusIdentity(1,F(2),{(0,0):F(1),(0,1):F(3),(1,0):F(4)})
  B=native.SparsePlusIdentity(1,F(3),{(0,0):F(5),(1,0):F(2),(1,1):F(-1)})
  C=A.multiply(B)
  for i,j in [(0,0),(0,1),(1,0),(1,1),(2,2),(2,0)]:
   expected=sum((A.entry(i,k)*B.entry(k,j) for k in range(81)),F(0))
   self.assertEqual(C.entry(i,j),expected)
  self.assertEqual(C.trace(),sum(C.entry(i,i) for i in range(81))/81)
 def test_actual_group_is_z3four_not_z81(self):
  self.assertEqual(native.vertex_translation(2,(0,0,0,1)),0)
  self.assertNotEqual(native.vertex_translation(2,(0,0,0,1)),3)
 def test_source_kernel_u0_is_actual_identity_not_refresh(self):
  probabilities=[sum(native.kernel_coefficients(g),F(0)) for g in range(81)]
  self.assertEqual(probabilities,[F(1)]+[F(0)]*80)
  for s in range(5):self.assertEqual(sum(native.kernel_coefficients(g)[s] for g in range(81)),1 if s==0 else 0)
  p=native.fixture(7);p['clock_time']='0';out=native.receive_packet(p)
  blocks=out['actual_Gamma_clock']['matrix_coefficient_blocks']
  rho=native.SparsePlusIdentity(7,F(0),{})
  for row in blocks:
   b=row['matrix'];rho=rho.plus(native.SparsePlusIdentity(7,F(b['identity_scalar']),{(v['row'],v['column']):F(v['value']) for v in b['sparse_entries']}))
  expected=out['density'];self.assertEqual(rho.packet(),expected)
 def test_native_guard_hostiles(self):
  for key,value in [('n',0),('n',True),('epsilon','0'),('epsilon','-1'),('channel_weight','2'),('clock_time','-1'),('automatic_promotions',False),('source_card_cast',True)]:
   p=native.fixture(7);p[key]=value
   with self.assertRaises(ValueError):native.receive_packet(p)
  p=native.fixture(1)
  with self.assertRaises(ValueError):native.receive_packet(p)
 def test_actual_identity_trace_and_expectation(self):
  I=native.SparsePlusIdentity(257,F(1),{})
  self.assertEqual(I.trace(),1);self.assertEqual(I.trace(False),81*257);self.assertEqual(I.expectation(),I)
if __name__=='__main__':unittest.main()
