"""Independent structural/semantic conservation checks on the current view."""
from common_v1 import *
import ast
S=read('campaign-code/theory397/execution-scope-v1.json');M=read(OUT/'current-role-map-v1.json');V=M['current_roles'];C=read(M['root_selected'])['records']
Q=read(OUT/'literal-producer-questions-v1.json.gz')['rows'];B=read(V['complete_binding_supplement']);R=read(V['current_binding_probes']);P=read(V['current_parent_passes']);T=read(V['successor_test_portfolio']);F=read(V['source_followups']);oldF=read(S['complete_inputs']['literal_and_supplemental_sources']);L=read(V['local_debt_lifecycle']);oldL=read(S['local_debt_lifecycle']);D=read(V['new_discovery_handoff']);IC=read(V['inherited_discovery_complete_consumers']);ID=read('campaign-code/theory397/scope-inventory/discovery-consumers-v1.json')
assert len(C)==len(T['tests'])==74
assert [r['binding_index']for r in B['rows']]==list(range(2290))
assert len({r['facet_id']for r in B['rows']})==556 and len({r['commitment_id']for r in B['rows']})==63
assert len(P['parents'])==63 and all(p['receiver_local_argument']for p in P['parents'])
assert len({i for r in B['rows']for i in r['all_context_indices']})==5213
assert sum(len(r['literal_subclause_probes'])for r in R['rows'])==3311
policy=0
for i,(q,b,r)in enumerate(zip(Q,B['rows'],R['rows'])):
 assert(b['commitment_id'],b['facet_id'],b['all_context_indices'])==(q['commitment_id'],q['facet_id'],q['all_historical_context_indices'])
 assert b['original_question']==q['literal_facet_question']and b['original_completion_test']==q['literal_completion_test']
 assert b['original_parent_question']==q['original_parent_question']and b['original_parent_completion_test']==q['original_parent_completion_test']
 assert b['query_sha256']==r['question_sha256']==q['query_sha256']
 assert not b['facet_closed']and not b['broader_parent_closed']and not r['whole_binding_closed']
 assert b['actual_primary_receiver_pass']and b['receiver_local_primary_argument']and b['registered_required_producer']
 assert b['exact_parent_investigation']['manifest']==V['current_parent_passes']
 assert not b['original_literal_guard_executed']and b['automatic_promotions']==0
 a=b['receiver_local_primary_argument'];ns=a['matched_primary_producer_test_ordinals']
 if not ns:
  policy+=1;assert a['current_policy_inputs']and a['remaining_operand']and a['next_exact_test'];continue
 assert len(a['current_changed_producers'])==len(ns)
 for d,n in zip(a['current_changed_producers'],ns):
  c=C[n-1];assert d['current_statement']==c['statement']and d['remaining_operand']==c['remaining_operand']and d['next_exact_test']==c['next_exact_test']and d['guards']==c['guards']
  assert d['current_selected_record']['manifest']==M['root_selected']and d['current_guard_ref']['manifest']==M['root_selected']
assert policy==13 and 2290-policy==2277
assert B['current_selected']==T['current_root_qualified_records']==M['root_selected']
assert L['completed_bindings']==oldL['completed_bindings']and len(L['completed_bindings'])==94
assert L['partial_completed_clauses']==oldL['partial_completed_clauses']and L['partial_transitions']==oldL['partial_transitions']
assert len(L['new_completed_scoped_clauses'])==74 and not L['new_exact_local_discharges']
assert F['source_actions']==oldF['source_actions']and len(F['source_actions'])==46
assert F['additional_source_followups'][:23]==oldF['additional_source_followups']and len(F['additional_source_followups'])==25
assert {x['id']for x in F['additional_source_followups'][23:]}=={'kerz-saito-2015-finitefield-chow-modulus','gardella-tracial-amenability-2024'}
assert len({x['id']for x in F['additional_source_followups']})==25
for c,t in zip(C,T['tests']):
 assert c['ordinal']==t['ordinal']and t['consumes_record_ids']==[c['id']]
 assert t['next_exact_test']==c['next_exact_test']and t['current_exact_residuals']==[c['remaining_operand']]
 assert t['current_qualified_guards']==c['guards']and t['full_inherited_question_and_guards_ref']['manifest']==S['complete_inputs']['portfolio']
 assert not t['whole_binding_coverage_from_this_test_alone']and t['broader_parents_remain_open']
expected={(d['id'],n)for d in ID['discoveries']for n in d['consumer_test_ordinals']}
expected|={(d['discovery_id'],d['consumer_test_ordinal'])for d in ID['inherited_consumer_pairs']}
actual={(r['discovery_id'],r['consumer_test_ordinal'])for r in IC['rows']};assert actual==expected and len(actual)==189
assert set(d['id']for d in ID['discoveries'])<={d['id']for d in D['questions']}
for d,n in expected:assert any(r['discovery_id']==d for r in T['tests'][n-1]['inherited_discovery_consumer_followups'])
for j,d in enumerate(D['questions']):
 assert d['tests']and d['next_exact_test']and d['mandatory_successor_consumers']
 for n in d['tests']:
  matches=[q for q in T['tests'][n-1]['additional_discovery_questions']if q['id']==d['id']]
  assert len(matches)==1 and matches[0]['next_exact_test']==d['next_exact_test']and matches[0]['question']['manifest']==V['new_discovery_handoff']
for src in F['additional_source_followups'][23:]:
 for n in src['candidate_successor_test_ordinals']:assert src['id']in T['tests'][n-1]['new_source_co_consumers']
SA=read(V['source_action_addenda']);assert len(SA['rows'])==46 and len(SA['supplemental_source_actions'])==25
assert T['source_followups']==V['source_followups']
assert next(d for d in D['questions']if d['id']=='literal-k3-periods-to-gamma-foxh')['current_execution_credit']==0
SL=read(OUT/'sl2-pf-modular-quotient-v1.json');assert SL['status']=='EXACT-PASS'and SL['quotient_rank']==3 and SL['kernel_dimension']==213 and SL['all120_equivariance_checks']and not SL['equivariant_section_exists']
assert SL['source_cyclic_jordan_blocks']=={'5':24,'1':96}and SL['target_cyclic_jordan_blocks']=={'3':1}

# Only operative fields are audited for withdrawn geometry claims. Exact old
# source arrays, literal predicates and pinned primary receipts stay immutable.
withdrawn=read('campaign-code/theory397/review-geometry/required-correction-v1.json')['exact_affected_JSON_fields']
withdrawn_strings={r['old_text']for r in withdrawn}
def clean(v):
 text=json.dumps(v,ensure_ascii=False)
 for old in withdrawn_strings:
  assert old not in text,old[:100]
for c in C:clean({k:c[k]for k in['statement','guards','remaining_operand','next_exact_test']})
for b in B['rows']:clean(b['receiver_local_primary_argument'])
for r in SA['rows']:clean(r['current_changed_applications']);clean(r['current_source_next_actions'])
for r in SA['supplemental_source_actions']:clean(r['current_application']);clean(r['missing_producer']);clean(r['next_exact_tests'])
for r in IC['rows']:clean({k:r[k]for k in['actual_current_result','receiver_specific_guards','remaining_consumer_operand','next_exact_test']})
for d in D['questions']:clean(d['next_exact_test']);clean(d['current_qualified_consumer_operands'])
request=read(M['input_request']);assert request['root_selected']==M['root_selected']
assert any('review-analytic/advisory-packet' in r['path']for r in request['operative_reviews'])
assert any('review-geometry/advisory-packet' in r['path']for r in request['operative_reviews'])
assert 'phase' in json.dumps(C[8]['guards']).lower()
assert any('review-analytic' in json.dumps(c)for c in[C[12],C[34],C[63]])
for p in OUT.glob('*.py'):ast.parse(p.read_text())
assert all(p.stat().st_size<100000000 for p in OUT.iterdir()if p.is_file())
compactbytes=len(canonical(B));assert compactbytes<100000000
save('validation-v1.json',dict(schema='Theory397ContinuityAdvisoryValidation-v1',status='PASS-ADVISORY',current_selected=M['root_selected'],parents=63,facets=556,bindings=2290,literal_subclauses=3311,active_contexts=5213,completed_inputs=94,historical_contexts=5307,tests=74,literal_sources=46,supplemental_sources=25,new_supplements=2,new_discovery_questions=len(D['questions']),current_discovery_consumer_pairs=sum(len(d['tests'])for d in D['questions']),inherited_discovery_groups=30,inherited_discovery_consumer_pairs=189,older_inherited_discovery_groups=4,older_inherited_consumer_pairs=77,whole_binding_closures=0,independent_binding_experiment_claims=0,all_current_qualifications_retained=True,operative_stale_geometry_strings=0,current_mathematical_association_bindings=2277,current_source_policy_bindings=13,canonical_completed_inputs_sha256=digest(L['completed_bindings']),projected_compact_coverage_bytes=compactbytes,automatic_promotions=0,root_adoption_required=True))
print('PASS-ADVISORY all original predicates, current selected guards, sources and discovery consumers conserved; compact coverage',compactbytes,'bytes.')
