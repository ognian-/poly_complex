"""Nativeguard regressions for the newadmission boundary, not generic math proofs."""
from pathlib import Path
from copy import deepcopy
import importlib.util,json,sys,unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'apoly')]
from theory358_mechanisms import ReviewedMechanismService
from mechanism_discovery import digest

class ReviewedNativeBoundary(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.service=ReviewedMechanismService();cls.states=json.loads((ROOT/'campaign-code/theory358/search/states-before-proposals.json').read_text())['states']
 def test_actual_9roles_no_math_mutation(self):
  for raw in self.states:
   state=self.service.pin_question(raw);before=deepcopy(state)
   run=self.service.run(state,round_id=state['id']+'-test')
   self.assertEqual(len(run['portfolio']),1)
   self.assertEqual(run['state']['objects'],before['objects']);self.assertEqual(run['state']['relations'],before['relations']);self.assertEqual(run['state']['guards'],before['guards'])
   self.assertEqual(run['automatic_promotions'],0);self.assertEqual(run['portfolio'][0]['capability'],'research-recipe')
   self.assertNotIn('local_check',run['portfolio'][0])
 def test_refuted_exact_guard_rejects(self):
  state=self.service.pin_question(self.states[0]);state['guards']['strict-real-log-domain']='refuted'
  r=self.service.run(state,round_id='refutedlog')
  self.assertEqual(r['portfolio'],[])
  self.assertTrue(any(row.get('reason')=='hard-guard-refuted' for row in r['reports'][0]['rejections']))
 def test_missing_role_not_automatically_supplied(self):
  state=self.service.pin_question(self.states[0]);state['objects']['request']['sort']='MissingNativePolyChain'
  r=self.service.run(state,round_id='wrong-request')
  self.assertEqual(r['portfolio'],[])
  a=self.service.run(state,round_id='wrong-request-abductive',allow_missing=True)
  self.assertEqual(a['state']['objects'],state['objects'])
  if a['portfolio']:self.assertTrue(a['portfolio'][0]['missing_roles'])
 def test_source_pin_change_rejected(self):
  state=self.service.pin_question(self.states[0]);path=next(iter(self.service.pins));state['source_versions'][path]='0'*64
  with self.assertRaises(ValueError):self.service.run(state,round_id='unpin')
 def test_feedback_changed_frozen_question_rejected(self):
  state=self.service.pin_question(self.states[0]);first=self.service.run(state,round_id='freeze')
  first['state']['question']='replaced original question'
  event={'id':'changed','candidate_id':first['portfolio'][0]['id'],'outcome':'narrowed-hypothesis','evidence':['testonly']}
  with self.assertRaises(ValueError):self.service.feedback(first,event,round_id='badfeedback')
 def test_principal_cos_native_cast_and_domains(self):
  sys.path.insert(0,str(ROOT/'campaign-code/theory358/search'))
  from cosine_constructor import fixture,receive_packet
  p=fixture();p['source_card_cast']=True
  with self.assertRaises(ValueError):receive_packet(p)
  p=fixture();p['automatic_promotions']=False
  with self.assertRaises(ValueError):receive_packet(p)
  p=fixture();p['nodes']=[['one'],['variable','x'],['S',0,1]];p['point']={'x':'6/5'}
  with self.assertRaises(ValueError):receive_packet(p)
 def test_odd_native_nonzero_constant_rejected(self):
  sys.path.insert(0,str(ROOT/'campaign-code/theory358/search'))
  from odd_inverse_constructor import fixture,receive_packet
  p=fixture();p['nodes'][0]=['one']
  with self.assertRaises(ValueError):receive_packet(p)

if __name__=='__main__':unittest.main()
