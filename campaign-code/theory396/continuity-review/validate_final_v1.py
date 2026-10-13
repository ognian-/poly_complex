from common_v1 import *
import collections,ast
S=read('campaign-code/theory396/execution-scope-v1.json');cp='campaign-code/theory396/root/selected-records-input-v3.json';C=read(cp)['records'];Q=read(OUT/'literal-producer-questions-v1.json.gz')['rows'];B=read(OUT/'complete-binding-supplement-v3.json.gz');R=read(OUT/'producer-probe-results-v3.json.gz');P=read(OUT/'parent-substantive-passes-v3.json');T=read(OUT/'successor-test-portfolio-v5.json');F=read(OUT/'source-followups-v3.json');oldF=read(S['complete_inputs']['literal_and_supplemental_sources']);L=read(OUT/'local-debt-lifecycle-advisory-v3.json');oldL=read(S['local_debt_lifecycle']);D=read(OUT/'new-discovery-handoff-v3.json');IC=read(OUT/'inherited-discovery-consumer-results-v1.json');ID=read('campaign-code/theory396/scope-inventory/discovery-consumers-v1.json')
assert len(C)==len(T['tests'])==74
assert [r['binding_index']for r in B['rows']]==list(range(2290))
assert len({r['facet_id']for r in B['rows']})==556
assert len({r['commitment_id']for r in B['rows']})==63
assert len(P['parents'])==63 and all(p['receiver_local_argument']for p in P['parents'])
assert len({i for r in B['rows']for i in r['all_context_indices']})==5213
assert sum(len(r['literal_subclause_probes'])for r in R['rows'])==3311
for i,(q,b,r)in enumerate(zip(Q,B['rows'],R['rows'])):
 assert(b['commitment_id'],b['facet_id'],b['all_context_indices'])==(q['commitment_id'],q['facet_id'],q['all_historical_context_indices'])
 assert b['original_question']==q['literal_facet_question'] and b['original_completion_test']==q['literal_completion_test']
 assert b['query_sha256']==r['question_sha256']==q['query_sha256']
 assert not b['facet_closed']and not b['broader_parent_closed']and not r['whole_binding_closed']
 assert b['actual_primary_receiver_pass']and b['receiver_local_primary_argument']and b['registered_required_producer']
 assert b['exact_parent_investigation']['manifest']==pin(OUT/'parent-substantive-passes-v3.json')
 assert not b['original_literal_guard_executed']and b['automatic_promotions']==0
assert 'BOTH' in P['parents'][41]['receiver_local_argument']
assert B['current_selected']==T['current_root_qualified_records']==pin(cp)
assert L['completed_bindings']==oldL['completed_bindings'] and len(L['completed_bindings'])==94
assert L['partial_completed_clauses']==oldL['partial_completed_clauses'] and L['partial_transitions']==oldL['partial_transitions']
assert len(L['new_completed_scoped_clauses'])==74 and not L['new_exact_local_discharges']
assert F['source_actions']==oldF['source_actions'] and len(F['source_actions'])==46
assert F['additional_source_followups'][:20]==oldF['additional_source_followups'] and len(F['additional_source_followups'])==23
assert {x['id']for x in F['additional_source_followups'][20:]}=={'pham-explicit-cycles-2609.27301','insertion-tower-2609.36089v1','oai-conditional-coordinate-memory-2026-09-26'}
assert len({x['id']for x in F['additional_source_followups']})==23
for c,t in zip(C,T['tests']):
 assert c['ordinal']==t['ordinal'] and t['consumes_record_ids']==[c['id']]
 assert t['next_exact_test']==c['next_exact_test'] and t['current_exact_residuals']==[c['remaining_operand']]
 assert t['current_qualified_guards']==c['guards']
 assert t['full_inherited_question_and_guards_ref']['manifest']==S['complete_inputs']['portfolio']
 assert not t['whole_binding_coverage_from_this_test_alone'] and t['broader_parents_remain_open']
for j,d in enumerate(D['questions']):
 assert d['tests']and d['next_exact_test']and d['mandatory_successor_consumers']
 for n in d['tests']:
  matches=[q for q in T['tests'][n-1]['additional_discovery_questions']if q['id']==d['id']]
  assert len(matches)==1 and matches[0]['next_exact_test']==d['next_exact_test']
  assert matches[0]['question']['manifest']==pin(OUT/'new-discovery-handoff-v3.json')
expected={(d['id'],n)for d in ID['discoveries']for n in d['consumer_test_ordinals']}
actual={(r['discovery_id'],r['consumer_test_ordinal'])for r in IC['rows']};assert actual==expected and len(actual)==77
for d,n in expected:assert any(r['discovery_id']==d for r in T['tests'][n-1]['inherited_discovery_consumer_followups'])
for src in F['additional_source_followups'][20:]:
 for n in src['candidate_successor_test_ordinals']:assert src['id']in T['tests'][n-1]['new_source_co_consumers']
assert len(read(OUT/'source-action-addenda-v3.json')['rows'])==46
assert len(read(OUT/'source-action-addenda-v3.json')['supplemental_source_actions'])==23
assert T['source_followups']==pin(OUT/'source-followups-v3.json')
assert len(D['questions'])==26 and D['questions'][-1]['id']=='same-output-AF-zeta-producer-ranking'
for p in OUT.glob('*.py'):ast.parse(p.read_text())
files=[p for p in OUT.iterdir()if p.is_file()];assert all(p.stat().st_size<100000000 for p in files)
prettybytes=len((json.dumps(B,indent=2,ensure_ascii=False)+'\n').encode());assert prettybytes<100000000
assert read(OUT/'weighted-translation-probe-v1.json')['status']=='EXACT-PASS'
save('validation-v1.json',dict(schema='Theory396ContinuityAdvisoryValidation-v1',status='PASS-ADVISORY',current_selected=pin(cp),parents=63,facets=556,bindings=2290,literal_subclauses=3311,active_contexts=5213,completed_inputs=94,historical_contexts=5307,tests=74,literal_sources=46,supplemental_sources=23,new_supplements=3,new_discovery_questions=26,inherited_discovery_consumer_pairs=77,whole_binding_closures=0,independent_binding_experiment_claims=0,all_current_qualifications_retained=True,canonical_completed_inputs_sha256=digest(L['completed_bindings']),projected_pretty_coverage_bytes=prettybytes,automatic_promotions=0,root_adoption_required=True))
print('PASS-ADVISORY: full original predicates, current root v3, sources and all discovery consumers conserved; projected root coverage',prettybytes,'bytes.')
