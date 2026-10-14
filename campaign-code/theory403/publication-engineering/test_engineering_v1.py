#!/usr/bin/env python3
"""Bounded synthetic hostile fixtures plus read-only actual opening reconstruction."""
from pathlib import Path
from hashlib import sha256
import ast,copy,json,sys,tempfile,unittest
ROOT=Path(__file__).resolve().parents[3];D='campaign-code/theory403/'
sys.path[:0]=[str(ROOT/D/'publication-prep'),str(Path(__file__).resolve().parent)]
import campaign_context_v1 as context
from compact_questions_v1 import resolve_questions,current_contexts,context_inventory
from publication_evidence_v1 import service_contract_bridge,trajectory_v2_check
from review_count_view_v1 import review_count_view
from finish_campaign_v1 import final_state_assertions

class Tests(unittest.TestCase):
 def test_actual_context_prefix_and_discussion_partition(self):
  scope=json.loads((ROOT/D/'execution-scope-v2.json').read_bytes());questions=resolve_questions(scope);inventory=context_inventory(scope)
  old=json.loads((ROOT/scope['complete_inputs']['historical_contexts']['path']).read_bytes())['contexts']
  self.assertEqual(inventory['contexts'][:len(old)],old)
  view=json.loads((ROOT/scope['operative_binding_view']['path']).read_bytes())
  self.assertEqual({(r['commitment_id'],r['facet_id'])for r in inventory['contexts']},{tuple(p)for p in view['all_historical_pairs']})
  self.assertEqual(sum(len(current_contexts(q))for q in questions),len(inventory['contexts']))
  self.assertEqual(len(inventory['contexts'])-len(old),sum(len(q.get('root_theory403_discussion_contexts',[]))for q in questions))
  # Derived views do not mutate the frozen original question field.
  self.assertEqual(sum(len(q['current_facet_receiver_interpretations'])for q in questions),len(old))
 def test_support_requires_explicit_root_adoption_and_exact_implementation(self):
  with tempfile.TemporaryDirectory(prefix='t403-fixture-',dir=Path(__file__).resolve().parent)as directory:
   root=Path(directory);(root/D/'root').mkdir(parents=True);(root/D/'publication-prep').mkdir(parents=True)
   (root/'theory403-baseline.json').write_text('{}\n');(root/D/'publication-prep/campaign_context_v1.py').write_text('# fixture\n')
   s=dict(schema='Theory403PublicationSupport-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,baseline=context.exact_pin(root,'theory403-baseline.json'),implementation=context.exact_pin(root,D+'publication-prep/campaign_context_v1.py'))
   p=root/context.SUPPORT;p.write_text(json.dumps(s))
   with self.assertRaises(ValueError):context.load_support(root)
   s.update(root_adjudicated=True,adjudicated_by='root');p.write_text(json.dumps(s));self.assertEqual(context.load_support(root),s)
   (root/D/'publication-prep/campaign_context_v1.py').write_text('# changed\n')
   with self.assertRaises(ValueError):context.load_support(root)
 def test_fresh_capture_actual_pins_no_root_install(self):
  support=json.loads((ROOT/D/'publication-engineering/publication-support-proposal-v1.json').read_bytes())
  old=context.load_support
  # In-memory fixture substitution does not authorize or write any root role.
  context.load_support=lambda root=ROOT:dict(support,root_adjudicated=True,adjudicated_by='root')
  try:
   capture=context.load_capture()
   self.assertEqual(capture['campaign'],403);self.assertEqual(capture['successor_campaign'],404)
   self.assertGreater(capture['opening_ledger_suffix_events'],0)
   self.assertEqual(capture['current_search']['path'],'theory402-search-current-v1.json')
   self.assertEqual(capture['current_manual']['path'],'theory402-search-manual-v1.md')
  finally:context.load_support=old
 def test_zero_closure_independent_review_is_supported(self):
  docs={};pins={}
  def put(path,obj):
   raw=json.dumps(obj,sort_keys=True).encode();docs[path]=obj;pins[path]=dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest());return pins[path]
  opening=dict(schema='OperativeBindingView-v1',automatic_promotions=0,historical_contexts_preserved=True,scoped_results_are_inputs=True,completed_local_pairs=[['p','old']],operative_pairs=[['p','new']],all_historical_pairs=[['p','old'],['p','new']])
  op=put(D+'root/test-opening-v1.json',opening);selected=put(D+'root/selected-records-input-v1.json',{})
  review=dict(schema='Theory403IndependentExactBindingReview-v1',status='PASS-ADVISORY',automatic_promotions=0,opening_operative_view=op,selected_records=selected,recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',independent_of_primary=True,broad_parent_closures=0,completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,bindings=[],new_whole_binding_closures=0)
  rp=put(D+'review-publication/local-binding-review-v1.json',review)
  out,_=review_count_view(review,rp,op,selected,docs.__getitem__,pins.__getitem__)
  self.assertEqual((out['old_completed_inputs'],out['total_completed_inputs']),(1,1))
  bad=copy.deepcopy(review);bad['new_whole_binding_closures']=1;br=put(D+'review-publication/local-binding-review-v2.json',bad)
  with self.assertRaises(ValueError):review_count_view(bad,br,op,selected,docs.__getitem__,pins.__getitem__)
 def test_single_campaign_goal_eligibility_needs_actual_final_state(self):
  s=dict(campaign=403,successor_campaign=404,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0,**{k:True for k in ('clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor')})
  result=final_state_assertions(s);self.assertTrue(result['eligible_for_tool_goal_completion']);self.assertFalse(result['goal_complete'])
  for key,value in [('remote_head','b'*40),('complete_successor_verified',False),('clean_tree',False),('campaign',402)]:
   with self.assertRaises(ValueError):final_state_assertions(dict(s,**{key:value}))
 def test_service_counts_are_receiver_data(self):
  docs={};refs={}
  def put(path,x):
   raw=json.dumps(x,sort_keys=True).encode();docs[path]=x;refs[path]=dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest());return refs[path]
  services=[dict(id='new-'+str(i),native_source_port=False,native_composable=False,automatic_promotions=0)for i in range(3)]
  proposal=dict(schema='Theory403CandidateServiceContractProposals-v1',root_adjudicated=False,root_admission_pending=True,mathematics_changed=False,automatic_promotions=0,services=services)
  pp=put(D+'review-runtime/candidate-service-contract-proposals-v1.json',proposal)
  root=dict(schema='Theory403CandidateServiceContracts-v1',root_adjudicated=True,root_admission_pending=True,mathematics_changed=False,automatic_promotions=0,selection_input=pp,services=services);rp=put(D+'root/candidate-service-contracts-v1.json',root)
  reg=put(D+'review-runtime/proposed-service-registry-v1.json',dict(services=[{'id':'old-'+str(i)}for i in range(5)]+services))
  runtime=dict(schema='Theory403CandidateRuntimeAdmissionReview-v1',status='PASS',automatic_promotions=0,reviewed_contracts=pp,new_services=3,proposed_service_registry=reg,inherited_service_count=5,proposed_service_count=8,total_services=8,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0);run=put(D+'review-runtime/review-v1.json',runtime)
  adoption=dict(roles=dict(runtime=run,reviewed_contracts=pp,root_contracts=rp))
  self.assertTrue(service_contract_bridge(docs.__getitem__,refs.__getitem__,adoption,runtime,rp)['exact_services_preserved'])
  bad=copy.deepcopy(runtime);bad['total_services']=9;put(run['path'],bad);adoption['roles']['runtime']=refs[run['path']]
  with self.assertRaises(ValueError):service_contract_bridge(docs.__getitem__,refs.__getitem__,adoption,bad,rp)
 def test_trajectory_counts_and_budgets_are_current_data(self):
  docs={};refs={}
  def put(path,x):
   raw=json.dumps(x,sort_keys=True).encode();docs[path]=x;refs[path]=dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest());return refs[path]
  rows=[];policies={}
  for policy in ('order-one','order-two'):
   outcomes=[]
   for case,family,kind,calls,terminal in [('a','family-a','positive',1,'useful-partial'),('b','family-b','hostile',0,'invalid'),('c','family-c','temporal',0,'bounded-no-path')]:
    ref=put(D+'review-runtime/trajectory/'+policy+'-'+case+'.json',dict(schema='AtlasTrajectory-v1',automatic_promotions=0,checker_calls=calls,manual_mathematical_promotion=False,terminal_class=terminal,state_after={'terminal_class':terminal}))
    rows.append(dict(case=case,policy=policy,family=family,trace=ref));outcomes.append(dict(case=case,case_class=kind,checker_budget=1,checker_calls=calls,terminal_class=terminal,trace=ref))
   policies[policy]=dict(outcomes=outcomes,actual_checker_calls=1,allocated_checker_budget=3,terminal_classes={'validated':0,'useful-partial':1,'invalid':1,'bounded-no-path':1})
  index=put(D+'review-runtime/trajectory/canonical-trajectories-v1.json.gz',dict(schema='Theory403CanonicalTrajectoryIndex-v1',automatic_promotions=0,companion_receipts_grouped=True,training_effective_sample_size=0,records=rows,raw_records=6,canonical_typed_states=3,executed_families=1))
  t=dict(schema='Theory403TrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,training_effective_sample_size=0,canonical_metadata_complete=True,canonical_trajectories=index,raw_trajectory_records=6,canonical_cases=3,canonical_mathematical_families=3,executed_mathematical_families=1,actual_checker_calls=2,policy_results=policies,leakage_audit=dict(companions_one_family=True,no_fitting=True,no_target_or_output_features_in_selection=True,independent_generalization_claim=False),temporal_holdout=dict(unseen_research_claim=False),whole_lineage_holdout=dict(hidden_ancestry_complete_claim=False),bounded_no_path={k:'fixture-bound'for k in ('atlas','grammar','visible_slice','model','budget','reopening')},equal_budget_comparison='equal checker allocation',primitive_budget_limitation='fixture measures checker calls only',**{k:False for k in ('training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed')})
  result=trajectory_v2_check(t,docs.__getitem__,refs.__getitem__);self.assertEqual(result['executed_mathematical_families'],1)
  bad=copy.deepcopy(t);bad['policy_results']['order-two']['outcomes'][0]['checker_budget']=2;bad['policy_results']['order-two']['allocated_checker_budget']=4
  with self.assertRaises(ValueError):trajectory_v2_check(bad,docs.__getitem__,refs.__getitem__)
 def test_all_new_modules_parse(self):
  for path in [*(ROOT/D/'publication-prep').glob('*.py'),*(ROOT/D/'publication-engineering').glob('*.py')]:ast.parse(path.read_text(),filename=str(path))

if __name__=='__main__':unittest.main(verbosity=2)
