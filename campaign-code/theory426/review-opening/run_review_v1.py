#!/usr/bin/env python3
"""Bounded independent opening review; no authoritative writes or installation."""
from pathlib import Path
from hashlib import sha256
import copy,json,sys,time
ROOT=Path(__file__).resolve().parents[3]
OWN='campaign-code/theory426/review-opening/'
sys.path.insert(0,str(ROOT/'campaign-code/theory426/opening'))
import transport_v1 as T
import project_roles_v1 as P
from common_v1 import Store,pin,canonical,ref
from materialize_successor_v1 import materialize_tests

def main():
 start=time.monotonic(); checks={}; s=Store()
 scope,portfolio,tests=P.load_scope('planning/after-theory425/scope-v2.json',s)
 def original(reference):
  chain=[];v=s.resolve(reference)
  while 'exact_inherited_test' in v and 'overrides' in v:
   chain.append(v['overrides']);assert len(chain)<64;v=s.resolve(v['exact_inherited_test'])
  base=copy.deepcopy(v)
  for delta in reversed(chain):base.update(copy.deepcopy(delta))
  return base,len(chain)
 depths=[]
 for occurrence,actual in zip(portfolio['test_occurrences'],tests):
  expected,depth=original(occurrence['exact_inherited_test']);depths.append(depth)
  expected.update(copy.deepcopy(occurrence['overrides']));expected['source']=copy.deepcopy(occurrence['exact_inherited_test'])
  assert actual==expected
 checks['all_89_recursive_originals']={'status':'PASS','count':len(tests),'max_inherited_depth':max(depths),'method':'Independent iterative original/override fold; every full dictionary equal; no full portfolio emitted.'}
 bindings=s.checked(scope['complete_current_inputs']['complete_binding_handoff'])['rows']
 routing=s.checked(scope['complete_current_inputs']['complete_receiver_routing'])['rows']
 key=lambda b:(b['commitment_id'],b['facet_id'],b['current_array_index'])
 assert len(bindings)==len(routing)==len({key(b) for b in bindings})==len({key(b) for b in routing})==2272
 assert {key(b) for b in bindings}=={key(b) for b in routing}
 triples={(b['facet_id'],canonical(s.resolve(b['exact_original_question'])),canonical(s.resolve(b['exact_original_completion']))) for b in bindings}
 assert len(triples)==596
 checks['complete_routing_identity']={'status':'PASS','rows':2272,'distinct_original_facet_question_completion_triples':596}
 inherited={'execution_owner':'old','current_changed_producer_test_ordinals':[1],'qualification':'stale','only_inherited':'retained'}
 class RoutingStore:
  def resolve(self,_):return inherited
 current={'inherited_full_routing':{'synthetic':True},'execution_owner':'current','current_changed_producer_test_ordinals':[87],'qualification':'current'}
 folded=P.inherit_routing(current,RoutingStore())
 assert all(folded[k]==v for k,v in current.items()) and folded['only_inherited']=='retained' and inherited['execution_owner']=='old'
 for row in routing:
  folded=P.inherit_routing(row,s)
  assert all(folded[k]==v for k,v in row.items())
 checks['current_precedence']={'status':'PASS','synthetic_conflict_control':True,'all_current_routing_rows':2272}
 capture={}
 saved=P.write
 P.write=lambda path,value: capture.setdefault(path,value)
 try:view=P.project('planning/after-theory425/scope-v2.json','independent-review',list(range(1,90)),901)
 finally:P.write=saved
 assert len(view['tests'])==89 and len(view['literal_obligations'])==2272
 assert view['current_complete_inputs']==scope['complete_current_inputs'] and view['completed_scoped_operands']==scope['completed_scoped_operand_metadata']
 assert view['all_other_scope_obligations_remain_mandatory'] and view['mathematical_execution_credit']==view['automatic_promotions']==0
 assert len(view['current_discussion_consumers'])==54
 late=[a for a in view['mandatory_addenda'] if a['row'].get('id')=='t425-current-view-receiver-projection']
 assert len(late)==1 and late[0]['row']['consumer_test_ordinals']==[87]
 checks['compact_projection_scope_preservation']={'status':'PASS','tests':89,'literal_obligations':2272,'discussion_consumers':54,'late_question':'t425-current-view-receiver-projection','late_consumer':87,'all_other_obligations_mandatory':True,'write_redirected_to_memory':True}
 def rejected(label,fn):
  try:fn()
  except (ValueError,KeyError,TypeError) as e:checks[label]={'status':'PASS','rejection':str(e)}
  else:raise AssertionError('Accepted hostile '+label)
 rejected('minimal_unadjudicated_admission',lambda:T.admission(Store(),'campaign-code/theory426/opening/admission-template-v2.json'))
 class MemoryAdmission:
  def __init__(self,a):self.a=a
  def read(self,_):return self.a
 a={'schema':'Theory426OpeningAdmission-v1','root_adjudicated':True,'adjudicated_by':'root','automatic_promotions':0,'implementation':pin(T.SELF)}
 rejected('root_claim_without_complete_scope',lambda:T.admission(MemoryAdmission(a),'synthetic-only'))
 stale=copy.deepcopy(a);stale['implementation']['sha256']='0'*64
 rejected('stale_implementation_pin',lambda:T.admission(MemoryAdmission(stale),'synthetic-only'))
 stale_scope=pin('planning/after-theory425/scope-v2.json');stale_scope['sha256']='0'*64
 rejected('stale_exact_input_pin',lambda:Store().observe(stale_scope))
 rejected('root_installation_guard',lambda:T.install('not-read','not-read',False))
 rejected('routing_cycle_bound',lambda:P.inherit_routing({'inherited_full_routing':{}},RoutingStore(),64))
 rejected('escaping_write',lambda:T.write('../escape',{}))
 contract={k:copy.deepcopy(scope.get(k)) for k in T.CURRENT_CONTRACT_FIELDS}
 contract.update(campaign_goal_status='active',successor_campaign=427,successor_opened=False,complete_successor_freeze_pending=True,mathematical_scope='Synthetic reviewed opening scope',primary_frontier='Synthetic current frontier',goal_continuation={'review_fixture':True})
 new=copy.deepcopy(scope);contract_pin={'synthetic_only':True};T.current_headers(new,scope,contract,contract_pin)
 changed=set(T.CURRENT_CONTRACT_FIELDS)|{'historical_theory425_opening_metadata','prospective_research_contract','prospective_campaign_contract','campaign_opened'}
 assert all(new[k]==v for k,v in scope.items() if k not in changed)
 assert all(new[k]==v for k,v in contract.items())
 assert new['prospective_research_contract']==new['prospective_campaign_contract']==contract_pin
 assert all(new['historical_theory425_opening_metadata'][k]==scope.get(k) for k in T.CURRENT_CONTRACT_FIELDS)
 checks['current_headers_and_full_scope_preservation']={'status':'PASS','current_fields':len(T.CURRENT_CONTRACT_FIELDS),'untouched_top_level_fields':sum(k not in changed for k in scope),'historical_headers_preserved':True}
 for key,value in [('campaign_goal_status','complete'),('successor_campaign',426),('successor_opened',True),('complete_successor_freeze_pending',False)]:
  bad=copy.deepcopy(contract);bad[key]=value
  rejected('hostile_header_'+key,lambda:T.current_headers(copy.deepcopy(scope),scope,bad,contract_pin))
 missing=copy.deepcopy(contract);missing.pop('primary_frontier')
 rejected('missing_current_header',lambda:T.current_headers(copy.deepcopy(scope),scope,missing,contract_pin))
 s.finish()
 result={'schema':'Theory426IndependentOpeningChecks-v1','status':'PASS','checks':checks,'implementation':pin(T.SELF),'projection_implementation':pin('campaign-code/theory426/opening/project_roles_v1.py'),'materializer':pin('campaign-code/theory425/publication-engineering/materialize_successor_v1.py'),'scope':pin('planning/after-theory425/scope-v2.json'),'observed_input_count':len(s.pins),'observed_input_digest':sha256(canonical(sorted(s.pins.values(),key=lambda p:p['path']))).hexdigest(),'wall_seconds':round(time.monotonic()-start,3),'canonical_staged_validation':'Conditional root obligation: actual admitted prepare must PASS before installation. This run did not call prepare or install.','automatic_promotions':0,'mathematical_execution_credit':0,'source_execution_credit':0}
 (ROOT/OWN/'checks-v1.json').write_bytes(canonical(result));print(json.dumps(result,indent=2))
if __name__=='__main__':main()
