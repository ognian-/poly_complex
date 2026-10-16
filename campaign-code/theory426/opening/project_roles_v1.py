#!/usr/bin/env python3
"""Compact role projections; recursive tests are materialized only in memory.
This is scheduling and provenance transport, with zero mathematical execution credit.
"""
from pathlib import Path
import argparse,copy,json,sys
ROOT=Path(__file__).resolve().parents[3]
from transport_v1 import write,OWN
sys.path.insert(0,str(ROOT/'campaign-code/theory425/publication-engineering'))
from common_v1 import Store,pin,need,ref,canonical
from materialize_successor_v1 import materialize_tests

def inherit_routing(row,s,depth=0):
 need(depth<64,'Recursive routing cycle/depth')
 inherited=row.get('inherited_full_routing')
 result=inherit_routing(s.resolve(inherited),s,depth+1)if inherited else {}
 result.update(copy.deepcopy(row))
 return result

def load_scope(path,s):
 scope=s.read(path);portfolio=s.checked(scope['current_execution_test_portfolio'])
 tests=materialize_tests(portfolio,s)
 need(len(tests)==scope['counts']['tests']==89,'Incomplete current portfolio')
 return scope,portfolio,tests

def project(scope_path,role,ordinals,version):
 s=Store();scope,portfolio,tests=load_scope(scope_path,s)
 need(role and all(c.isalnum()or c=='-'for c in role),'Invalid role')
 need(ordinals and len(ordinals)==len(set(ordinals))and all(type(i)is int and 1<=i<=len(tests)for i in ordinals),'Invalid ordinal set')
 ordinals=sorted(ordinals);wanted=set(ordinals);p=scope['current_execution_test_portfolio'];inputs=scope['complete_current_inputs']
 bindingpin=inputs['complete_binding_handoff'];bindings=s.checked(bindingpin)
 routingpin=inputs['complete_receiver_routing'];routing=s.checked(routingpin)
 need(len(bindings['rows'])==len(routing['rows'])==2272,'Complete pending inventory missing')
 bindmap={(b['commitment_id'],b['facet_id'],b['current_array_index']):i for i,b in enumerate(bindings['rows'])}
 literal=[]
 for i,row in enumerate(routing['rows']):
  current=inherit_routing(row,s)
  selected=wanted.intersection(row['current_changed_producer_test_ordinals'])
  if selected or current.get('execution_owner')==role:
   j=bindmap[(row['commitment_id'],row['facet_id'],row['current_array_index'])];b=bindings['rows'][j]
   literal.append(dict(binding_index=b['binding_index'],commitment_id=b['commitment_id'],facet_id=b['facet_id'],
    execution_owner=current.get('execution_owner'),current_changed_producer_test_ordinals=row['current_changed_producer_test_ordinals'],selected_producer_ordinals=sorted(selected),
    current_routing=ref(routingpin,'/rows/'+str(i)),current_binding=ref(bindingpin,'/rows/'+str(j)),
    exact_original_question=b['exact_original_question'],exact_original_completion=b['exact_original_completion']))
 discussionpin=inputs['mandatory_discussion_consumer_results'];discussion=s.checked(discussionpin)
 keys=[(r['persistent_question_id'],r['consumer_test_ordinal'])for r in discussion['rows']]
 need(len(keys)==len(set(keys))==54,'Discussion identities duplicate/missing')
 ds=[dict(persistent_question_id=r['persistent_question_id'],consumer_test_ordinal=r['consumer_test_ordinal'],current=ref(discussionpin,'/rows/'+str(i)))for i,r in enumerate(discussion['rows'])if r['consumer_test_ordinal']in wanted]
 addenda=[]
 for ap in scope['mandatory_successor_addenda']:
  a=s.checked(ap)
  for key in ['new_discovery_questions','source_adapter_followups']:
   for i,row in enumerate(a[key]):
    if wanted.intersection(row['consumer_test_ordinals']):addenda.append(dict(kind=key,row=copy.deepcopy(row),source=ref(ap,'/'+key+'/'+str(i))))
 result=dict(schema='Theory426CompactRoleView-v1',role=role,campaign=426,ordinals=ordinals,
  scope=pin(scope_path),portfolio=p,materializer=pin('campaign-code/theory425/publication-engineering/materialize_successor_v1.py'),
  tests=[dict(ordinal=i,id=tests[i-1]['id'],test=tests[i-1].get('test'),actual_receiver=tests[i-1].get('actual_receiver'),next_exact_test=tests[i-1].get('next_exact_test'),
    exact_current_occurrence=ref(p,'/test_occurrences/'+str(i-1)),original_test_source=tests[i-1].get('source'))for i in ordinals],
  literal_obligations=literal,current_discussion_consumers=ds,mandatory_addenda=addenda,
  completed_scoped_operands=scope['completed_scoped_operand_metadata'],current_complete_inputs=inputs,
  current_qualification_precedence='Retain inherited routing fields only when absent from current row; current changed producers and qualifications always take precedence. Resolve test occurrence via the recursive materializer; a reference is not a bare test.',
  all_other_scope_obligations_remain_mandatory=True,automatic_promotions=0,mathematical_execution_credit=0)
 s.finish();return write(OWN+f'{role}-view-v{version}.json',result)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--scope',default='planning/after-theory425/scope-v2.json');p.add_argument('--role',required=True);p.add_argument('--ordinals',required=True);p.add_argument('--version',type=int,default=1)
 a=p.parse_args();print(json.dumps(project(a.scope,a.role,[int(i)for i in a.ordinals.split(',')],a.version),indent=2))
