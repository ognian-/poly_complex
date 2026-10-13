"""Independent structural/semantic conservation checks on the current view."""
from common_v1 import *
import ast
S=read('campaign-code/theory397/execution-scope-v1.json');M=read(OUT/'current-role-map-v3.json');V=M['current_roles'];C=read(M['root_selected'])['records']
admission=read(M['binding_completion_admission']);added=admission['completed_bindings'];closed={r['binding_index']for r in added};assert closed=={195,1209}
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
 assert b['facet_closed']==(i in closed) and not b['broader_parent_closed'] and r['whole_binding_closed']==(i in closed)
 assert b['actual_primary_receiver_pass']and b['receiver_local_primary_argument']and b['registered_required_producer']
 assert b['exact_parent_investigation']['manifest']==V['current_parent_passes']
 assert b['original_literal_guard_executed']==(i in closed) and b['automatic_promotions']==0
 a=b['receiver_local_primary_argument'];ns=a['matched_primary_producer_test_ordinals']
 if not ns:
  policy+=1;assert a['current_policy_inputs']and a['remaining_operand']and a['next_exact_test'];continue
 assert len(a['current_changed_producers'])==len(ns)
 for d,n in zip(a['current_changed_producers'],ns):
  c=C[n-1];assert d['current_statement']==c['statement']and d['remaining_operand']==c['remaining_operand']and d['next_exact_test']==c['next_exact_test']and d['guards']==c['guards']
  assert d['current_selected_record']['manifest']==M['root_selected']and d['current_guard_ref']['manifest']==M['root_selected']
assert policy==13 and 2290-policy==2277
assert B['current_selected']==T['current_root_qualified_records']==M['root_selected']
assert L['completed_bindings']==oldL['completed_bindings']+added and len(L['completed_bindings'])==96
assert L['partial_completed_clauses']==oldL['partial_completed_clauses']and L['partial_transitions']==oldL['partial_transitions']
assert len(L['new_completed_scoped_clauses'])==74 and L['new_exact_local_discharges']==added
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

# Exact positive-discharge audit, independent of the view-generation hooks.
import sys
sys.path.insert(0,str(ROOT/'campaign-code/theory397/closure-extension'))
from whole_binding_closure_v1 import validate_admission,validate_lifecycle,validate_residuals,pairs
review=read(admission['independent_review'])
assert review['accepted_bindings']==added
assert read('campaign-code/theory397/root/selected-records-input-v1.json')['records'][:30]==C[:30]
assert read('campaign-code/theory397/root/selected-records-input-v1.json')['records'][31:]==C[31:]
def check_pin(p):
 actual=pin(p['path']);assert all(actual[k]==p[k]for k in ('path','bytes','sha256'))
checked=validate_admission(dict(new_whole_binding_closures=2,new_exact_local_discharges=2,binding_completion_admission=M['binding_completion_admission']),M['root_selected'],S['operative_binding_view'],read,check_pin)
assert checked==admission
validate_lifecycle(oldL['completed_bindings'],L['completed_bindings'],admission)
opening=read(S['operative_binding_view'])
closedpairs=pairs(added,'Accepted')
residual=read(V['residual_decisions'])
remaining=validate_residuals(residual,pairs(opening['operative_pairs'],'Opening',False),closedpairs)
assert len(remaining)==2288 and len({f for c,f in remaining})==555
active={n for b in B['rows']if(b['commitment_id'],b['facet_id'])in remaining for n in b['all_context_indices']}
assert len(active)==5211 and B['active_contexts']==5213 and B['completed_input_contexts']==94 and B['successor_active_contexts']==5211 and B['successor_completed_inputs']==96
assert B['historical_contexts']==5307 and B['new_whole_binding_closures']==2
assert B['pending_bindings']==2288 and B['pending_facets']==555
assert sum(b['facet_closed']for b in B['rows'])==2
assert sum(r['whole_binding_closed']for r in R['rows'])==2
for accepted in added:
 i=accepted['binding_index'];b=B['rows'][i];r=R['rows'][i]
 assert b['exact_literal_completion']['manifest']==M['binding_completion_admission']
 assert b['current_residual']['missing_literal_clauses']==[]
 assert r['full_original_predicate_supplied'] and all(c['full_original_operand_discharged']for c in r['literal_subclause_probes'])
 assert b['reopening_conditions']==accepted['reopening_conditions']
 assert b['original_completion_test']==accepted['literal_completion_test']
 assert b['original_question']==accepted['literal_facet_question']
 assert b['completed_literal_input']['replay_as_new_work']is False
 assert accepted['record_ids'][0]in b['current_completed_clause_inputs']
 parent=next(p for p in P['parents']if p['commitment_id']==accepted['commitment_id'])
 assert parent['completed_original_facet_inputs'] and i not in parent['pending_binding_indices']
 assert not parent['whole_parent_closed']
 assert 'mu2' in b['receiver_local_argument'] and 'ell0=3' in b['receiver_local_argument']
oldres=read(OUT/'residual-decisions-advisory-v1.json');new_watch_pairs=[]
for rid,target in residual['residual_targets'].items():
 oldtarget=oldres['residual_targets'][rid]
 oldpairs={(r['commitment_id'],r['facet_id'])for field in ('existing_bindings','cross_line_guard_bindings')for r in oldtarget[field]}
 newpairs={(r['commitment_id'],r['facet_id'])for field in ('existing_bindings','cross_line_guard_bindings')for r in target[field]}
 assert oldpairs-newpairs==oldpairs & closedpairs
 added_watch=newpairs-oldpairs
 if added_watch:
  assert rid==C[30]['id'] and all(cid=='hodge-kuga-satake-tensor'for cid,fid in added_watch)
  before=read('campaign-code/theory397/root/selected-records-input-v1.json')['records'][30]
  assert set(C[30]['parents'])-set(before['parents'])=={'hodge-kuga-satake-tensor'}
  new_watch_pairs.extend(sorted(added_watch))
assert len(new_watch_pairs)==33
save('qualification-delta-audit-v3.json',dict(schema='Theory397CurrentQualificationDeltaAudit-v2',root_selected=M['root_selected'],exact_removed_binding_pairs=sorted(closedpairs),no_other_binding_removed=True,new_record31_Hodge_watch_pairs=new_watch_pairs,new_watches_reason='The root-selected v2 record31 adds the Hodge parent and consumes the historical Theory380 all-power producer. These are association watches on still-pending obligations, not additional completion claims.',automatic_promotions=0))
handoff=read(V['residual_handoff'])
assert handoff['rows']==[dict(record_id=c['id'],**residual['residual_targets'][c['id']])for c in C]
assert handoff['exact_completed_inputs']==added
for n in (31,50,57):
 inputs=T['tests'][n-1]['reusable_completed_literal_inputs']
 assert len(inputs)==1 and inputs[0]['binding_indices']==[195,1209]
 assert not inputs[0]['replay_as_new_work']and inputs[0]['root_admission']==M['binding_completion_admission']
for row in SA['rows']:
 ns={n for app in row['current_changed_applications']for n in app['test_ordinals']}
 if ns & {31,50,57}:assert row['reusable_completed_literal_inputs']
for row in SA['supplemental_source_actions']:
 if set(row['test_ordinals']) & {31,50,57}:assert row['reusable_completed_literal_inputs']
assert T['counts']['bindings']==2288 and T['counts']['facets']==555 and T['counts']['completed_inputs']==96
SP=read(V['successor_preservation']);view=read(SP['whole_binding_partition'])
assert view['all_historical_pairs']==opening['all_historical_pairs']
assert pairs(view['operative_pairs'],'Next',False)==remaining
assert view['completed_local_pairs']==opening['completed_local_pairs']+[[r['commitment_id'],r['facet_id']]for r in added]
assert SP['completed_binding_canonical_sha256']==digest(L['completed_bindings'])
assert SP['inherited_completed_prefix_sha256']==digest(oldL['completed_bindings'])
assert SP['new_completed_bindings']==added and SP['all2290_bindings_probed']
assert len(D['questions'])==51 and sum(len(d['tests'])for d in D['questions'])==287
# The selected change did not alter discovery ontology or consumer identities.
oldD=read(OUT/'new-discovery-handoff-v1.json')
assert [(d['id'],d['tests'])for d in D['questions']]==[(d['id'],d['tests'])for d in oldD['questions']]
assert T['counts']['historical_contexts']==5307
# V1 is frozen evidence, including its then-current all-open verdict.
seal=read(OUT/'seal-v1.json')
for p in seal['files']:check_pin(p)
assert read(OUT/'advisory-packet-v1.json')['new_whole_binding_closures']==0

compactbytes=len(canonical(B));assert compactbytes<100000000
save('validation-v3.json',dict(schema='Theory397ContinuityAdvisoryValidation-v3',status='PASS-ADVISORY',current_selected=M['root_selected'],parents=63,facets=555,bindings=2288,opening_facets=556,opening_bindings=2290,current_binding_investigations=2290,literal_subclauses=3311,active_contexts=5213,opening_completed_input_contexts=94,successor_active_contexts=5211,completed_inputs=96,historical_contexts=5307,tests=74,literal_sources=46,supplemental_sources=25,new_supplements=2,new_discovery_questions=len(D['questions']),current_discovery_consumer_pairs=sum(len(d['tests'])for d in D['questions']),inherited_discovery_groups=30,inherited_discovery_consumer_pairs=189,older_inherited_discovery_groups=4,older_inherited_consumer_pairs=77,whole_binding_closures=2,independent_binding_experiment_claims=0,all_current_qualifications_retained=True,operative_stale_geometry_strings=0,current_mathematical_association_bindings=2277,current_source_policy_bindings=13,canonical_completed_inputs_sha256=digest(L['completed_bindings']),projected_compact_coverage_bytes=compactbytes,automatic_promotions=0,root_adoption_required=True))
print('PASS-ADVISORY exact two reviewed bindings closed; all original predicates, current investigations, sources and discovery consumers conserved; compact coverage',compactbytes,'bytes.')
