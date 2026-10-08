import copy,json,sys,unittest
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'apoly'))
import theory357_computation as c
try:
 import sympy as s
except ImportError:s=None

class NativePorts(unittest.TestCase):
 def test_parameterized_dispatch_and_zero_guard(self):
  p=c.fixture('dispatch');p['parameters'].update(x='-7/3',y='11/5',operation='multiply')
  r=c.receive_packet(p);self.assertEqual(r['analysis']['value'],'-77/15');self.assertEqual(r['output_sort'],c.OUTPUT_SORT)
  p['parameters'].update(y='0',operation='divide')
  with self.assertRaises(ValueError):c.receive_packet(p)
 def test_native_schema_rejects_metadata_and_wrong_authority(self):
  p=c.fixture();p['source_card_cast']=True
  with self.assertRaises(ValueError):c.receive_packet(p)
  p=c.fixture();p['parameters']['paper_id']='376'
  with self.assertRaises(ValueError):c.receive_packet(p)
  for value in (False,True,'0',1):
   p=c.fixture('dispatch');p['automatic_promotions']=value
   with self.assertRaises(ValueError):c.receive_packet(p)
  p=c.fixture('dispatch');p['parameters']['x']=True
  with self.assertRaises(ValueError):c.receive_packet(p)
 def test_actual_finite_recorder_total_table_and_budget(self):
  p=c.fixture();r=c.receive_packet(p)
  self.assertEqual(r['analysis']['compiled_rule_count'],41)
  self.assertEqual(r['analysis']['routing']['branch_count'],125)
  self.assertEqual(r['analysis']['routing']['slot_count'],625)
  self.assertEqual(r['analysis']['routing']['neighborhood_radius'],'1/1945555200')
  json.dumps(r)
  p['parameters']['branch_budget']=124
  with self.assertRaises(ValueError):c.receive_packet(p)
 def test_fresh_two_symbol_machine_with_actual_input(self):
  p=c.fixture();p['parameters'].update(states=['enter','stop'],alphabet=['a','b'],
       table=[['enter','a','stop','a',0],['enter','b','stop','b',0]],
       start='enter',halt='stop',blank='a',input=['b','a','b'],branch_budget=512)
  r=c.receive_packet(p);self.assertEqual(r['analysis']['compiled_symbol_count'],16)
  self.assertEqual(r['analysis']['routing']['branch_count'],302)
  self.assertTrue(r['analysis']['routing']['endpoint_boxes_exact'])
  self.assertFalse(r['analysis']['universal_machine_claim'])
  p=c.fixture();p['parameters']['table'].pop()
  with self.assertRaises(ValueError):c.receive_packet(p)
 def test_fresh_start_and_bad_displacement_rejected(self):
  p=c.fixture();p['parameters']['table'][0][-1]=1
  with self.assertRaises(ValueError):c.receive_packet(p)
  p=c.fixture();p['parameters']['table'][1][-1]=True
  with self.assertRaises(ValueError):c.receive_packet(p)
 def test_all_tail_rectangle_and_target_fibre_guards(self):
  p=c.fixture()['parameters'];table={(q,a):(qp,b,d) for q,a,qp,b,d in p['table']}
  m=c.compile_recorder(p['states'],p['alphabet'],table,start=p['start'],halt=p['halt'],blank=p['blank']);g=c.recorder_geometry(m)
  for b in g['branches']:
   point=tuple(a+(z-a)*F(3,11) for a,z in b['source'])
   self.assertEqual(c.branch_apply(b,c.branch_apply(b,point),inverse=True),point)
  with self.assertRaises(ValueError):c.branch_apply(g['branches'][0],(-1,0))
  with self.assertRaises(ValueError):c.recorder_step(m,(('unknown',),0,{}),reverse=True)
 def test_source_target_overlap_allowed_but_same_family_collision_rejected(self):
  b={'actual_source':((F(1,4),F(1,4)+F(1,100)),(F(1,4),F(1,4)+F(1,100))), 'actual_target':((F(1,4),F(1,4)+F(1,100)),(F(1,4),F(1,4)+F(1,100))), 'diagonal':(F(1),F(1))}
  self.assertEqual(c.routing_schedule({'branches':[b]})['slot_count'],5)
  with self.assertRaises(ValueError):c.routing_schedule({'branches':[b,b]})
 def test_retained_dispatch_recorder_is_actual_conjugacy(self):
  p=c.fixture()['parameters'];m=c.compile_recorder(p['states'],p['alphabet'],{tuple(r[:2]):tuple(r[2:]) for r in p['table']},start=p['start'],halt=p['halt'],blank=p['blank']);g=c.recorder_geometry(m);states=list(g['charts'])
  for b in g['branches']:
   x,y=tuple((a+z)/2 for a,z in b['source']);encoded=(c.dispatch_pack(x,states.index(b['rule'].state)),y)
   target=c.dispatch_recorder_transition(g,encoded)
   self.assertEqual(c.dispatch_recorder_transition(g,target,inverse=True),encoded)
 def test_polynomial_fibres_unit_and_signature_guards(self):
  x=('x',);one=('one',)
  self.assertNotEqual(c.constantfree_fibre_fold(('add',x,('power',x,x))),c.constantfree_fibre_fold(('power',x,x)))
  self.assertEqual(c.fibre_fold(('power',one,x)),c.fibre_fold(one))
  with self.assertRaises(ValueError):c.constantfree_fibre_fold(one)
  with self.assertRaises(ValueError):c.PolynomialExponentialFibre((-1,))
 def test_effective_all_order_cutoff_and_seam_bounds(self):
  self.assertEqual(c.rho_polynomials(2),[{0:1},{2:1},{4:1,3:-2}])
  self.assertEqual(c.flat_seam_bound(1,2),24)
  self.assertEqual(c.smooth_step_bounds(1)['beta'],[1,272])
  p=c.fixture('smooth-cutoff');r=c.receive_packet(p);self.assertFalse(r['analysis']['strict_analytic_EML_gate'])
  p['parameters']['interval']=['0','1/2','1/2','1']
  with self.assertRaises(ValueError):c.receive_packet(p)
 def test_nongenerator_law_separator(self):
  r=c.receive_packet(c.fixture('generator-laws'));self.assertEqual(r['analysis']['law_checks'],[True]*3)
  self.assertFalse(r['analysis']['generating_completeness'])
  term=('difference',('variable','x'),('difference',('zero',),('variable','y')))
  self.assertEqual(c.difference_linear_form(term,('x','y')),(1,1))

@unittest.skipUnless(s is not None,'installed SymPy runtime required')
class ExactAnalyticPorts(unittest.TestCase):
 def test_actual234_primitive_jets(self):
  r=c.receive_packet(c.fixture('raw-jet'));a=r['analysis'];self.assertEqual(a['node_evaluations'],234);self.assertEqual(a['primitive_evaluations'],230)
  self.assertEqual([j['gradient'] for j in a['outputs']],[['5','0','0'],['0','1','0'],['0','0','1/5']])
  self.assertTrue(all(j['hessian']==[['0']*3 for _ in range(3)] for j in a['outputs']))
  self.assertEqual(a['macro_derivative_substitutions'],0)
  self.assertEqual(a['variable_order'],['X','Y','t'])
 def test_raw_tensor_axes_ignore_json_key_order(self):
  p=c.fixture('raw-jet');p['parameters']['point']={'t':'1/2','Y':'1/2','X':'3/10'}
  a=c.receive_packet(p)['analysis']
  self.assertEqual(a['variable_order'],['X','Y','t'])
  self.assertEqual([j['gradient'] for j in a['outputs']],[['5','0','0'],['0','1','0'],['0','0','1/5']])
 def test_log_guard_and_mixed_occurrence_hessian(self):
  with self.assertRaises(ValueError):c.primitive_dag_jets({'nodes':[['variable','x'],['variable','y'],['E',0,1]],'outputs':[2]},{'x':'0','y':'0'})
  dag={'nodes':[['variable','x'],['variable','y'],['E',0,1],['one'],['E',3,3],['E',4,2]],'outputs':[2]}
  # Independent two-variable primitive kernel and composition with a shared input.
  r=c.primitive_dag_jets({'nodes':[['variable','x'],['one'],['E',0,1],['E',0,2]],'outputs':[3]},{'x':'0'})
  self.assertEqual(r['outputs'][0].gradient,(s.S.Zero,))
  self.assertEqual(r['outputs'][0].hessian,((s.S.One,),))
 def test_exponential_lattice_and_positive_log_normalization(self):
  q=s.exp(s.Rational(3,2));self.assertEqual(c.exact_local_normalize(s.log(s.exp(3)-3*q+s.Rational(9,4))-2*s.log(q-s.Rational(3,2))),0)
  self.assertEqual(c.exact_local_normalize(s.exp(2*q)/s.exp(q)**2),1)
 def test_actual413_activation_macro(self):
  r=c.receive_packet(c.fixture('activation-reconstruction'));a=r['analysis']
  self.assertEqual(a['node_evaluations'],413)
  self.assertEqual(a['absolute_error_comparison_less_than_2_pow_minus128'],[True]*5)
  self.assertEqual(len(a['log_certificates']),411)
  self.assertFalse(a['computational_enclosure_is_formal_proof'])
 def test_routed_nonlinear_path_preserves_volume(self):
  b={'actual_source':((F(1,4),F(1,4)+F(1,100)),(F(1,4),F(1,4)+F(1,100))), 'actual_target':((F(1,4),F(1,4)+F(1,50)),(F(1,4),F(1,4)+F(1,200))), 'diagonal':(F(2),F(1,2))}
  g={'branches':[b]};r=c.routing_schedule(g);point=(F(1,4)+F(1,200),F(1,4)+F(1,200))
  midpoint=c.restricted_branch_path(g,r,0,point,F(1,2));self.assertEqual(midpoint['determinant'],1)
  self.assertEqual(c.restricted_branch_path(g,r,0,point,F(1))['point'],(s.Rational(13,50),s.Rational(101,400)))

if __name__=='__main__':unittest.main()
