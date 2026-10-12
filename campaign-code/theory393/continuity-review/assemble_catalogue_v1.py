from common_v1 import *
scope=read('campaign-code/theory393/execution-scope-v1.json');pp=scope['complete_inputs']['portfolio'];P=read(pp);tests={t['ordinal']:t for t in P['tests']}
raw={};refs={}
paths=[('integral-history','per-test-results-v1.json'),('analytic','proposed-records-v1.json'),('geometry','per-test-results-v1.json'),('root','per-test-results-v1.json'),('root','discovery-addendum-v1.json')]
paths += [('root',Path(p['path']).name) for p in read('campaign-code/theory393/root/current-primary-packet-v3.json')['addenda']]
for lane,file in paths:
 p=f'campaign-code/theory393/{lane}/{file}'
 for i,r in enumerate(read(p)['records']):
  n=r['ordinal'];raw[n]=(lane,r);refs.setdefault(n,[]).append(ptr(p,'/records/'+str(i)))
records=[]
for n,(lane,r) in sorted(raw.items()):
 t=tests.get(n,{});ev=r.get('evidence',[]);ev=ev if isinstance(ev,list)else[ev];ev=ev+r.get('additional_evidence',[])
 guards=r.get('guards',r.get('inherited_guards',[]));guards=guards if isinstance(guards,list)else[guards];guards=guards+([t['inherited_hostile_controls']]if t else[])
 if n in [1,55]:guards.append('The exact Work2 objective is anisotropic max_j |x_j|/w_j with w_j=1+(j mod3)/5; a uniform l-infinity label would change the receiver.')
 if n==35:guards.append('Added bounded positive summands must be smooth or in the declared form domain with controlled energy; boundedness alone does not supply the entropy derivative formula.')
 if n in [24,32]:guards.append('A zero node is allowed only in the declared formal interpolation problem; it is not an analytic endpoint value.')
 records.append(dict(id=r['id'],ordinal=n,test_ordinals=[n],lane=lane,title=r.get('title',r['id']),statement=r.get('statement',r.get('changed_result')),remaining_operand=r.get('remaining_operand',r['next_exact_test']),next_exact_test=r['next_exact_test'],parents=r.get('parents',r.get('missing_registered_producer',t.get('missing_registered_producer',{})).get('registered_commitment_ids',[])),guards=guards,evidence=ev,full_original_record_refs=refs[n],full_inherited_test_ref=dict(manifest=pp,json_pointer='/tests/'+str(n-1),full_record_preserved=True)if t else None,consumes_record_ids=r.get('consumes_record_ids',t.get('consumes_record_ids',[])),source_action_ordinals=r.get('source_action_ordinals',t.get('source_action_ordinals',[])),actual_receiver=r.get('actual_receiver',t.get('actual_receiver')),authority_class=r.get('authority_class',r.get('authority','advisory')),native_composable=False,automatic_promotions=0,full_parent_closed=False))
assert [r['ordinal']for r in records]==list(range(1,73));assert len({r['id']for r in records})==72
assert {x for r in records for x in r['consumes_record_ids']} >= {x['record_id']for x in P['complete_consumption_mapping']}
assert records[71]['full_inherited_test_ref'] is None
cat=save('candidate-catalogue-v1.json',dict(schema='Theory393ContinuityCandidateCatalogue-v1',records=records,counts=dict(records=72,consumed_inherited_clauses=71,new_discovery_clauses=1),question_freeze=pin(OUT/'question-freeze-v1.json'),source_proposal=pin('campaign-code/theory393/root/source-discovery-addendum-v2.json'),current_root_packet=pin('campaign-code/theory393/root/current-primary-packet-v3.json'),authority='Advisory normalized catalogue; root selection and independent review pending.',automatic_promotions=0))
save('candidate-freeze-v1.json',dict(schema='Theory393ExactProducerCandidateFreeze-v1',utc=utc(),question_freeze=pin(OUT/'question-freeze-v1.json'),catalogue=cat,counts=dict(candidates=72,current_services=186),search_has_run=False,automatic_promotions=0))
print('Frozen72 mathematical candidates after literal questions; original71 ancestors plus genuine new DPP72.')
