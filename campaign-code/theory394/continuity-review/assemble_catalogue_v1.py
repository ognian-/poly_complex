"""Normalize fresh Theory394 donors; never infer a current receiver from an old test."""
from common_v1 import *
scope=read('campaign-code/theory394/execution-scope-v1.json');pp=scope['complete_inputs']['portfolio'];P=read(pp);tests={t['ordinal']:t for t in P['tests']}
raw={};refs={};receiver_refs={};packets=[]
for lane in ['integral-history','analytic','geometry','root']:
 p=f'campaign-code/theory394/{lane}/per-test-results-v1.json';z=read(p);packets.append(pin(p));side=ROOT/f'campaign-code/theory394/{lane}/receiver-descriptions-v1.json';receivers={}
 if side.exists():
  side_key=next(k for k in ['rows','receivers','records']if k in read(side));side_rows=read(side)[side_key]
  for j,r in enumerate(side_rows):receivers[r['ordinal']]=r['actual_receiver'];receiver_refs[r['ordinal']]=ptr(side,'/'+side_key+'/'+str(j))
 key='records'if 'records'in z else'tests'
 for j,r in enumerate(z[key]):
  n=r['ordinal'];assert n not in raw
  raw[n]=(lane,r,receivers.get(n,r.get('actual_receiver')));refs[n]=[ptr(p,'/'+key+'/'+str(j))]
p='campaign-code/theory394/root/discovery-addendum-v1.json'
for j,r in enumerate(read(p)['records']):raw[r['ordinal']]=('root',r,r['actual_receiver']);refs[r['ordinal']]=[ptr(p,'/records/'+str(j))]
records=[]
for n,(lane,r,receiver)in sorted(raw.items()):
 t=tests.get(n,{});assert isinstance(receiver,str)and len(receiver)>25,(n,'missing current receiver')
 ev=r.get('evidence',[]);ev=ev if isinstance(ev,list)else[ev];ev+=r.get('additional_evidence',[])
 guards=r.get('guards',[]);guards=guards if isinstance(guards,list)else[guards]
 records.append(dict(id=r['id'],ordinal=n,test_ordinals=[n],lane=lane,title=r.get('title',r['id']),statement=r.get('statement',r.get('changed_result')),remaining_operand=r.get('remaining_operand',r['next_exact_test']),next_exact_test=r['next_exact_test'],parents=r.get('parents',r.get('missing_registered_producer',t.get('missing_registered_producer',{})).get('registered_commitment_ids',[])),guards=guards,historical_inherited_hostile_controls=t.get('inherited_hostile_controls',[]),historical_controls_not_reasserted_as_current=True,evidence=ev,full_original_record_refs=refs[n],current_receiver_ref=receiver_refs.get(n,refs[n][0]),full_inherited_test_ref=dict(manifest=pp,json_pointer='/tests/'+str(n-1),full_record_preserved=True)if t else None,consumes_record_ids=r.get('consumes_record_ids',t.get('consumes_record_ids',[])),source_action_ordinals=r.get('source_action_ordinals',t.get('source_action_ordinals',[])),actual_receiver=receiver,authority_class=r.get('authority_class',r.get('authority','advisory')),native_composable=False,automatic_promotions=0,full_parent_closed=False))
assert [r['ordinal']for r in records]==list(range(1,74));assert len({r['id']for r in records})==73
assert {x for r in records for x in r['consumes_record_ids']}>={x['record_id']for x in P['complete_consumption_mapping']}
cat=save('candidate-catalogue-v1.json',dict(schema='Theory394ContinuityCandidateCatalogue-v1',records=records,counts=dict(records=73,consumed_inherited_clauses=72,new_discovery_clauses=1),question_freeze=pin(OUT/'question-freeze-v1.json'),packets=packets,source_proposal=pin(p),authority='Advisory normalization of actual current receiver records; root qualification remains separate.',automatic_promotions=0))
save('candidate-freeze-v1.json',dict(schema='Theory394ExactProducerCandidateFreeze-v1',utc=utc(),question_freeze=pin(OUT/'question-freeze-v1.json'),catalogue=cat,counts=dict(candidates=73,current_services=188,new_candidate_contracts=2),search_has_run=False,automatic_promotions=0))
print('Frozen 73 current donors; each has an explicit current receiver and exact original provenance.')
