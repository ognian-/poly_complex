"""Freeze exact inherited consumer keys. Structural preparation earns no research credit."""
from common_v1 import *
from materialize_successor_v1 import materialize_tests
import argparse

def prepare(scope_path,version):
 s=Store();sp=pin(scope_path);scope=s.checked(sp);inputs=scope['complete_current_inputs'];counts=scope['counts']
 tests=materialize_tests(s.checked(scope['current_execution_test_portfolio']),s)
 need(len(tests)==89,'Inherited portfolio must retain all89 tests')
 bindings=s.checked(inputs['complete_binding_handoff'])['rows'];routing=s.checked(inputs['complete_receiver_routing'])['rows']
 need(len(bindings)==len(routing)==counts['pending_bindings']==2272,'Inherited literal coverage changed')
 need([pair(b)for b in bindings]==[pair(b)for b in routing],'Literal routing order changed')
 contexts=s.checked(scope['current_context_projection']['original_complete_context_inventory'])['contexts'];bycontext=defaultdict(list)
 for i,c in enumerate(contexts):bycontext[pair(c)].append(i)
 need(len(contexts)==5353 and sum(len(bycontext[pair(b)])for b in bindings)==5067,'Historical contexts changed')
 variants=s.checked(inputs['complete_literal_variants'])['rows'];need(len(variants)==601,'Literal variants lost')
 consumers={}
 consumers['literal']=[dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],exact_inherited_row=ref(inputs['complete_binding_handoff'],'/rows/'+str(i)),exact_routing=ref(inputs['complete_receiver_routing'],'/rows/'+str(i)),test_ordinals=t['current_changed_producer_test_ordinals'],all_context_indices=bycontext[pair(b)])for i,(b,t)in enumerate(zip(bindings,routing))]
 for kind,key in [('source','source_consumer_probes'),('discussion','mandatory_discussion_consumer_results')]:
  consumers[kind]=[dict(exact_inherited_row=ref(inputs[key],'/rows/'+str(i)),test_ordinals=[r['consumer_test_ordinal']])for i,r in enumerate(s.checked(inputs[key])['rows'])]
 questions=s.checked(inputs['new_discovery_handoff'])['questions'];consumers['discovery']=[]
 for i,q in enumerate(questions):
  for n in q['tests']:consumers['discovery'].append(dict(discovery_id=q['id'],exact_inherited_question=ref(inputs['new_discovery_handoff'],'/questions/'+str(i)),test_ordinals=[n],question_closed=q.get('question_closed',False)))
 for ap in scope.get('mandatory_successor_addenda',[]):s.observe(ap)
 inventory=s.checked(scope['wave46_registration']['inventory']);need(len(inventory['facets'])==270,'Paper facets changed')
 carried=scope['carried_commitment_ids'];need(len(carried)==len(set(carried))==314,'Full314 opening commitments required')
 out=OWN+f'inherited-v{version}/'
 pins={kind:write_owned(out+kind+'-consumer-map.json.gz',dict(schema='Theory434InheritedConsumerMap-v1',kind=kind,rows=rows,structural_only=True,automatic_promotions=0))for kind,rows in consumers.items()}
 report=dict(schema='Theory434InheritedContinuityInventory-v1',opening_scope=sp,consumer_maps=pins,counts=dict(tests=len(tests),pending_bindings=len(bindings),pending_facets=counts['pending_facets'],historical_contexts=len(contexts),active_contexts=5067,literal_variants=len(variants),current_source_consumers=len(consumers['source']),current_discovery_consumers=len(consumers['discovery']),discussion_consumers=len(consumers['discussion']),carried_commitments=len(carried),historical_broad_pending_parents=63,new_paper_children=251,paper_facets=len(inventory['facets'])),original_inputs=inputs,all_seven_addenda=scope['mandatory_successor_addenda'],full_original_completion_predicates_retained=True,prior_completed_operands=scope['completed_scoped_operand_metadata'],structural_only=True,root_receiver_adjudication_required=True,automatic_promotions=0)
 s.finish();return write_owned(out+'inventory-report.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--scope',required=True);p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.scope,a.version),indent=2))
