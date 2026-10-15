#!/usr/bin/env python3
"""Read-only projection of exact Theory417 final consumers; no research credit."""
import gzip,hashlib,json
from functools import lru_cache
from pathlib import Path
BASE=Path('campaign-code/theory418/opening-continuity')
def load(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def sha(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
@lru_cache(maxsize=None)
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def ref(p,ptr):return {'manifest':pin(p),'json_pointer':ptr,'full_record_preserved':True}
def put(name,v):
 p=BASE/name;p.write_text(json.dumps(v,indent=2,ensure_ascii=False,sort_keys=True)+'\n');return pin(p)
scope_path='planning/after-theory417/scope-v1.json';scope=load(scope_path)
portfolio_path=scope['complete_current_inputs']['portfolio']['path'];p=load(portfolio_path)
view_path=scope['operative_view']['path'];view=load(view_path)
binding_path=p['complete_binding_handoff']['path'];bindings=load(binding_path)['rows']
discovery_path=p['new_discovery_handoff']['path'];discoveries=load(discovery_path)['questions']
source_path=p['source_followups']['path'];sources=load(source_path)
lifecycle_path=scope['complete_current_inputs']['local_debt_lifecycle']['path'];lifecycle=load(lifecycle_path)
source_pairs=[];discovery_pairs=[];test_rows=[]
for i,t in enumerate(p['tests']):
 n=t['ordinal']; assert n==i+1
 for s in t['source_specific_consumer_followups']:source_pairs.append([s['source_kind'],str(s['source_id']),n])
 for d in t['additional_discovery_questions']:discovery_pairs.append([d['id'],n])
 test_rows.append({'ordinal':n,'id':t['id'],'full_test':ref(portfolio_path,f'/tests/{i}'),'full_test_canonical_sha256':sha(t),'field_sha256':{k:sha(v) for k,v in sorted(t.items())},'inherited_primary_role':next(k for k,v in scope['assignments'].items() if n in v['ordinal_list'])})
source_pairs.sort();discovery_pairs.sort()
assert len(source_pairs)==len(set(map(tuple,source_pairs)))==992
assert len(discovery_pairs)==len(set(map(tuple,discovery_pairs)))==4824
expected_d=sorted([q['id'],n] for q in discoveries for n in q['tests']);assert expected_d==discovery_pairs
assert len(discoveries)==905
source_ids=sorted(set((k,s) for k,s,n in source_pairs));assert len(source_ids)==165
assert len(sources['source_actions'])==46 and len(sources['additional_source_followups'])==119
assert sorted([r['commitment_id'],r['facet_id']] for r in bindings)==sorted(view['operative_pairs'])
assert len(bindings)==2272 and len(view['completed_local_pairs'])==158 and len(view['all_historical_pairs'])==2430
assert set(map(tuple,view['operative_pairs'])).isdisjoint(set(map(tuple,view['completed_local_pairs'])))
assert set(map(tuple,view['operative_pairs']))|set(map(tuple,view['completed_local_pairs']))==set(map(tuple,view['all_historical_pairs']))
contexts=sorted(set(j for r in bindings for j in r['all_context_indices']));assert len(contexts)==5067
assert len(set(r['facet_id'] for r in bindings))==557 and len(set(r['commitment_id'] for r in bindings))==63
rows=[]
for i,r in enumerate(bindings):
 rows.append({'commitment_id':r['commitment_id'],'facet_id':r['facet_id'],'binding_index':r['binding_index'],'current_array_index':i,'all_context_indices':r['all_context_indices'],'test_ordinals':r['current_changed_producer_test_ordinals'],'full_binding':ref(binding_path,f'/rows/{i}'),'full_binding_sha256':sha(r),'literal_question_sha256':sha(r['literal_question_and_guard_input']),'completion_test_sha256':sha(r['original_completion_test'])})
identity={'schema':'Theory418OpeningExactConsumers-v1','authority':'advisory-identity-projection-not-research','automatic_promotions':0,'root_adjudicated':False,'source_execution_credit':0,'mathematical_execution_credit':0,'source_pairs':source_pairs,'source_pairs_sha256':sha(source_pairs),'discovery_pairs':discovery_pairs,'discovery_pairs_sha256':sha(discovery_pairs),'test_rows':test_rows,'pending_binding_rows':rows,'completed_pairs':view['completed_local_pairs'],'all_historical_pairs':view['all_historical_pairs'],'discovery_identity_rows':[{'id':q['id'],'tests':q['tests'],'full_question':ref(discovery_path,f'/questions/{i}'),'canonical_sha256':sha(q),'per_consumer_sha256':{n:sha(v) for n,v in q['declared_primary_next_questions_by_consumer'].items()}} for i,q in enumerate(discoveries)],'source_identity_rows':[{'kind':'literal','id':str(q['source_action_ordinal']),'full_source':ref(source_path,f'/source_actions/{i}'),'canonical_sha256':sha(q)} for i,q in enumerate(sources['source_actions'])]+[{'kind':'supplemental','id':q['id'],'full_source':ref(source_path,f'/additional_source_followups/{i}'),'canonical_sha256':sha(q)} for i,q in enumerate(sources['additional_source_followups'])]}
assert set((q['kind'],q['id']) for q in identity['source_identity_rows'])==set((k,s) for k,s,n in source_pairs)
identity['completed_binding_rows']=[{'commitment_id':q['commitment_id'],'facet_id':q['facet_id'],'full_binding':ref(lifecycle_path,f'/completed_bindings/{i}'),'canonical_sha256':sha(q),'field_sha256':{k:sha(v) for k,v in q.items()}} for i,q in enumerate(lifecycle['completed_bindings'])]
assert sorted([q['commitment_id'],q['facet_id']] for q in lifecycle['completed_bindings'])==sorted(view['completed_local_pairs'])
identity['parent_question_rows']=[{'commitment_id':q['commitment_id'],'full_current_question_core':ref(scope_path,f'/questions/{i}'),'canonical_sha256':sha(q),'full_historical_question':q['full_question_ref']} for i,q in enumerate(scope['questions'])]
assert len(identity['parent_question_rows'])==63
identity_pin=put('exact-consumers-v1.json',identity)
counts={'tests':89,'pending_bindings':2272,'completed_bindings':158,'historical_bindings':2430,'pending_facets':557,'pending_parents':63,'historical_contexts':5353,'pending_contexts':5067,'completed_contexts':286,'discovery_ids':905,'discovery_consumers':4824,'literal_source_ids':46,'supplemental_source_ids':119,'source_ids':165,'source_consumers':992}
inv={'schema':'Theory418OpeningCompleteConsumerInventory-v1','baseline_commit':'29ea7331d07a737bbf9f784f8464263b10a11704','authority':'advisory-field-identity-check-only','automatic_promotions':0,'root_adjudicated':False,'root_adoption_required':True,'source_execution_credit':0,'mathematical_execution_credit':0,'counts':counts,'pins':{'scope':pin(scope_path),'operative_final_portfolio':pin(portfolio_path),'operative_view':pin(view_path),'pending_bindings':pin(binding_path),'discovery_handoff':pin(discovery_path),'source_followups':pin(source_path)},'identities':identity_pin,'canonical_hashes':{'all_tests':sha(p['tests']),'all_pending_bindings':sha(bindings),'all_completed_binding_records':sha(lifecycle['completed_bindings']),'all_parent_question_cores':sha(scope['questions']),'all_completed_pairs':sha(view['completed_local_pairs']),'all_historical_pairs':sha(view['all_historical_pairs']),'all_discoveries':sha(discoveries),'source_literal_array':sha(sources['source_actions']),'source_supplemental_array':sha(sources['additional_source_followups']),'source_consumers':sha(source_pairs),'discovery_consumers':sha(discovery_pairs)},'inherited_field_identity_policy':'Preserve every full original test/consumer field by pinned reference and per-field canonical SHA256; appended discussion requirements never replace these fields. Integer test ordinals are routing keys, not ontology or closure predicates.','known_historical_header_anomalies':['after417 scope counts and mathematical_scope are pre417 historical opening values; operative final portfolio and operative view are final417 authority.','current_execution_test_portfolio in after417 scope refers to417 opening/execution, not complete_current_inputs.portfolio final417 successor.','Source followup static candidate/consumer arrays sum766; actual current test source_specific_consumer_followups give992. Never truncate to old source-array routing.'],'recommended_roles':{k:v['ordinal_list'] for k,v in scope['assignments'].items()},'recommended_octic_role':{'mode':'fresh distinct sequenced construction role; root controls authoritative integration','primary_test_ordinals':[29,77,82],'support_tests':[76,79,84,88],'preserve_primary_existing_owner_until_root_reassignment':True,'predicate':'Actual source divisor equations, resolved proper image ideals, retained exceptional corrections and multiplicities, and at least one full requested marked octic class. Finite jet/8-correction metadata alone cannot fulfill the explicit-cycle request.'},'verification':'PASS: exact905/4824 discovery pairs independently reconstructed from both question and test arrays;992 source consumers from actual final test arrays;2272/158 disjoint complete partition of2430;5067 pending contexts; all89 full field hashes. This is inventory, not a substantive campaign pass.'}
put('inventory-v1.json',inv)
print(json.dumps({'status':'PASS','counts':counts,'inventory':pin(BASE/'inventory-v1.json'),'identities':identity_pin}))
