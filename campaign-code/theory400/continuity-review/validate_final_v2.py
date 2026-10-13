"""Independent conservation/qualification gate over materialized advisory roles.

Validates original exact sets and fields against opening inputs rather than
accepting generated counters. No official commitment/atlas mutation or closure.
"""
from common_v1 import *
from collections import Counter
import ast

D='campaign-code/theory400/'
S=read(D+'execution-scope-v1.json');M=read(OUT/'current-role-map-v2.json');V=M['current_roles'];C=read(M['root_selected'])['records']
assert M['root_selected']==pin(D+'root/selected-records-input-v2.json')
assert M['mathematical_adjudication']==pin(D+'root/mathematical-adjudication-v2.md')
for r in M['operative_reviews']+[M['runtime']]:read(r)
assert M['runtime']==pin(D+'review-runtime/trajectory/evaluation-v1.json')
donors=read(OUT/'reviewed-donor-guard-decisions-v1.json')['records']
B=read(V['complete_binding_supplement']);oldB=read(S['complete_inputs']['current_coverage'])['rows'];P=read(V['current_parent_passes']);R=read(V['current_binding_probes']);T=read(V['successor_test_portfolio']);F=read(V['source_followups']);oldF=read(S['complete_inputs']['literal_and_supplemental_sources']);L=read(V['local_debt_lifecycle']);oldL=read(S['local_debt_lifecycle']);Dnew=read(V['new_discovery_handoff']);IC=read(V['inherited_discovery_complete_consumers']);ID=read(D+'continuity-opening/discovery-consumers-v1.json');SI=read(D+'continuity-opening/source-obligations-v1.json');SC=read(V['source_consumer_probes']);oldT=read(S['complete_inputs']['portfolio'])
pairs=lambda rr:{(r['commitment_id'],r['facet_id'])for r in rr}
expected=set(map(tuple,read(S['operative_binding_view'])['operative_pairs']))
assert len(C)==len(T['tests'])==len(donors)==75
assert [r['ordinal']for r in C]==list(range(1,76))
assert len(B['rows'])==len(pairs(B['rows']))==2288 and pairs(B['rows'])==expected
assert len({r['facet_id']for r in B['rows']})==555
assert len(P['parents'])==63 and {p['commitment_id']for p in P['parents']}==set(S['must_attempt_commitment_ids'])=={r['commitment_id']for r in B['rows']}
assert sum(len(r['all_context_indices'])for r in B['rows'])==len({i for r in B['rows']for i in r['all_context_indices']})==5211
assert set(range(2290))-{r['binding_index']for r in B['rows']}=={195,1209}
literal_fields=['binding_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','question_display_kind','completion_display_kind','registered_required_producer','prior_scoped_inputs','query_sha256']
for i,(old,b,probe)in enumerate(zip(oldB,B['rows'],R['rows'])):
 for k in literal_fields:
  if k in old:assert b[k]==old[k],(i,k)
 assert b['current_array_index']==probe['current_array_index']==i
 assert b['binding_index']==probe['binding_index']
 assert not b['facet_closed'] and not b['broader_parent_closed'] and not b['original_literal_guard_executed'] and not probe['whole_binding_closed']
 assert b['automatic_promotions']==0 and b['actual_primary_receiver_pass'] and b['registered_required_producer']
 assert b['exact_parent_investigation']['manifest']==V['current_parent_passes']
 a=b['receiver_local_primary_argument'];ns=a['matched_primary_producer_test_ordinals'];assert ns
 assert len(a['current_changed_producers'])==len(ns)
 for n,ref in zip(ns,a['current_changed_producers']):assert ref==dict(manifest=pin(OUT/'reviewed-donor-guard-decisions-v1.json'),json_pointer='/records/'+str(n-1),full_record_preserved=True)
 for ref in b['current_residual']['current_primary_remaining']:
  assert ref['root_record']['manifest']==ref['remaining_operand_ref']['manifest']==ref['next_exact_test_ref']['manifest']==M['root_selected']
 assert b['current_residual']['historical_residual_is_not_reasserted_as_current']
assert B['current_selected']==T['current_root_qualified_records']==M['root_selected']
for c,d,t,old in zip(C,donors,T['tests'],oldT['tests']):
 for key,dk in [('statement','current_statement'),('actual_receiver','actual_receiver'),('guards','guards'),('remaining_operand','remaining_operand'),('next_exact_test','next_exact_test')]:assert c[key]==d[dk]
 assert t['ordinal']==c['ordinal'] and t['consumes_record_ids']==[c['id']]
 assert t['current_exact_residuals']==[c['remaining_operand']] and t['next_exact_test']==c['next_exact_test'] and t['current_qualified_guards']==c['guards']
 assert t['actual_receiver']==c['actual_receiver']
 assert t['full_inherited_question_and_guards_ref']==dict(manifest=S['complete_inputs']['portfolio'],json_pointer='/tests/'+str(c['ordinal']-1),full_record_preserved=True)
 assert t['inherited_hostile_controls']==old['inherited_hostile_controls'] and t['cheapest_falsifier']==old['cheapest_falsifier']
 assert t['broader_parents_remain_open'] and not t['whole_binding_coverage_from_this_test_alone'] and t['completed_results_are_inputs']
assert L['completed_bindings']==oldL['completed_bindings'] and len(L['completed_bindings'])==96
assert L['partial_completed_clauses']==oldL['partial_completed_clauses'] and L['partial_transitions']==oldL['partial_transitions']
assert len(L['new_completed_scoped_clauses'])==75 and not L['new_exact_local_discharges'] and not L['current_precise_facet_discharges']
assert F['source_actions']==oldF['source_actions'] and len(F['source_actions'])==46
assert F['additional_source_followups'][:27]==oldF['additional_source_followups'] and len(F['additional_source_followups'])==29
assert len({r['id']for r in F['additional_source_followups']})==29
news={r['id']:r for r in F['additional_source_followups'][27:]}
assert set(news)=={'puchta-2002-fabry-gap','lipman-1969-rational-singularities'}
assert news['puchta-2002-fabry-gap']['candidate_successor_test_ordinals']==[64,71,74]
assert news['lipman-1969-rational-singularities']['candidate_successor_test_ordinals']==[23,24,32,33]
expected_source={(r['kind'],r['source_id'],r['consumer_test_ordinal'])for r in SI['consumer_pairs']}
assert len(SC['rows'])==204 and {(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in SC['rows']}==expected_source
for r in SC['rows']:
 n=r['consumer_test_ordinal'];c=C[n-1];a=r['fresh_gap_source_receiver_comparison']
 assert r['source_completion_predicate_preserved'] and r['original_source_next_application'] and r['original_source_falsifier']
 assert r['explicit_primary_source_consumer_passes'] and r['primary_source_mechanism_before_current_qualification']
 assert a['source_guard_decision'] and a['actual_receiver']==c['actual_receiver'] and a['current_completed_producer']==c['statement'] and a['remaining_marked_source_receiver_input']==c['remaining_operand'] and a['current_receiver_guard']==c['guards']
 assert not r['new_implementation_claim_from_association'] and not r['full_original_source_predicate_closed'] and r['independent_implementation_credit']==0
 assert r['current_root_record']['manifest']==M['root_selected']
 if r['source_kind']=='literal'and r['source_id']==23:assert r['source23_heldout_equal_budget_action_preserved'] and r['current_runtime_watch']==M['runtime']
assert len(SC['new_appended_source_consumer_probes'])==7
assert {(r['source_id'],r['consumer_test_ordinal'])for r in SC['new_appended_source_consumer_probes']}=={(sid,n)for sid,r in news.items()for n in r['candidate_successor_test_ordinals']}
for sid,r in news.items():
 for n in r['candidate_successor_test_ordinals']:assert sid in T['tests'][n-1]['new_source_co_consumers']
SA=read(V['source_action_addenda']);assert len(SA['rows'])==46 and len(SA['supplemental_source_actions'])==29
assert [r['source_action_ordinal']for r in SA['rows']]==list(range(46))
expected_discovery={(r['discovery_id'],r['consumer_test_ordinal'])for r in ID['consumer_pairs']}
assert len(IC['rows'])==755 and {(r['discovery_id'],r['consumer_test_ordinal'])for r in IC['rows']}==expected_discovery
groups={d['id']:d for d in Dnew['questions']};assert len(groups)==len(Dnew['questions'])==200
assert len(ID['discoveries'])==158 and {d['id']for d in ID['discoveries']}<=set(groups)
for inherited in ID['discoveries']:assert groups[inherited['id']]['tests']==inherited['consumer_test_ordinals']
primary=[('analytic/discovery-handoff-v1.json','discoveries',9),('integral-history/new-discoveries-and-consumers-v1.json','groups',14),('geometry/discovery-feedback-v1.json','rows',9),('root/cantor-new-discoveries-v1.json','discoveries',8)]
for path,key,count in primary:
 arr=read(D+path)[key];assert len(arr)==count
 for r in arr:assert groups[r['id']]['tests']==r['consumer_test_ordinals']
assert set(groups['t400-boundary-rn-entropy-clock-witness']['tests'])=={62,70,71,74}
assert set(groups['t400-positive-DPP-metric-identity81-refinement']['tests'])=={1,46,53,56,61,72,75}
assert sum(len(d['tests'])for d in groups.values())==968
candidate=pin('campaign-code/theory400/root/successor-six-factor-candidate-v1.json')
pic=groups['actual-12factor-adjoint-Picard']
assert pic['additional_candidate_successor_question']['candidate']==candidate
assert pic['additional_candidate_successor_question']['consumer_test_ordinals']==[66,73]
assert not pic['additional_candidate_successor_question']['current_campaign_result']
for n in (66,73):
 assert T['tests'][n-1]['additional_successor_candidates'][0]['candidate']==candidate
 assert T['tests'][n-1]['additional_successor_candidates'][0]['mandatory_next_campaign_attempt']
 assert not T['tests'][n-1]['additional_successor_candidates'][0]['current_campaign_result']
 assert pic['current_consumer_probes'][str(n)]['additional_candidate_experiment']['candidate']==candidate

for j,d in enumerate(Dnew['questions']):
 assert d['tests'] and d['next_exact_test'] and d['mandatory_successor_consumers'] and not d['whole_parent_closed']
 for n in d['tests']:
  matches=[x for x in T['tests'][n-1]['additional_discovery_questions']if x['id']==d['id']]
  assert len(matches)==1 and matches[0]['next_exact_test']==d['next_exact_test'] and matches[0]['question']==dict(manifest=V['new_discovery_handoff'],json_pointer='/questions/'+str(j),full_record_preserved=True)
for r in IC['rows']:
 p=r['explicit_receiver_probe'];assert p['literal_discovery_requirement'] and p['explicit_changed_producer_comparison'] and p['falsifier'] and p['later_receiver_local_probe']
 assert p['current_map_constructed_by_this_comparison']is False and p['independent_experiment_credit']==0
 n=r['consumer_test_ordinal'];assert r['actual_current_result']==C[n-1]['statement'] and r['remaining_consumer_operand']==C[n-1]['remaining_operand'] and r['receiver_specific_guards']==C[n-1]['guards']
for did,n in expected_discovery:assert sum(r['discovery_id']==did for r in T['tests'][n-1]['inherited_discovery_consumer_followups'])==1
for kind,sid,n in expected_source:assert sum((r['source_kind'],r['source_id'])==(kind,sid)for r in T['tests'][n-1]['source_specific_consumer_followups'])==1
RR=read(V['residual_decisions'])['residual_targets'];assert set(RR)=={c['id']for c in C}
actualpairs=set()
for c in C:
 r=RR[c['id']];assert not r['new_pending_records'] and not r['full_parent_closed'] and r['remaining_operand']==c['remaining_operand'] and r['next_action']==c['next_exact_test']
 for key in ['existing_bindings','cross_line_guard_bindings']:actualpairs|=pairs(r[key])
assert actualpairs==expected
H=read(V['residual_handoff']);assert H['rows']==[dict(record_id=c['id'],**RR[c['id']])for c in C] and not H['standalone_pending']
SP=read(V['successor_preservation']);assert SP['completed_binding_canonical_sha256']==digest(oldL['completed_bindings']) and SP['new_completed_bindings']==[]
assert B['active_contexts']+B['completed_input_contexts']==B['historical_contexts']==5307
assert T['successor_campaign']==SP['successor_campaign']==401 and not T['successor_opened'] and not SP['successor_opened']
assert T['source_followups']==V['source_followups'] and B['new_whole_binding_closures']==0
for p in OUT.glob('*.py'):ast.parse(p.read_text())
raw=(ROOT/V['complete_binding_supplement']['path']).read_bytes();decoded=canonical(B)
assert len(raw)<100_000_000 and len(decoded)<512_000_000 and gzip.decompress(raw)==decoded and json.loads(decoded)==B
# Pin every directly referenced artifact once; this verifies immutable evidence,
# not mathematical replay or transitive historical theorem reconstruction.
refs={}
def collect(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):
   ref={k:x[k]for k in ('path','bytes','sha256')};key=(ref['path'],ref['bytes'],ref['sha256']);refs[key]=ref
  for v in x.values():collect(v)
 elif isinstance(x,list):
  for v in x:collect(v)
for ref in V.values():collect(read(ref));collect(ref)
collect(M)
for ref in refs.values():
 p=Path(ref['path']);p=p if p.is_absolute()else ROOT/p
 raw=p.read_bytes();assert len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256'],ref['path']
validation=dict(schema='Theory400ContinuityAdvisoryValidation-v1',status='PASS-ADVISORY',current_selected=M['root_selected'],parents=63,facets=555,bindings=2288,current_binding_investigations=2288,active_contexts=5211,completed_inputs=96,historical_contexts=5307,tests=75,literal_sources=46,supplemental_sources=29,new_supplements=2,original_source_consumer_pairs=204,new_source_consumer_pairs=7,inherited_discovery_groups=158,inherited_discovery_consumer_pairs=755,new_primary_groups=40,new_review_groups=2,new_discovery_questions=200,current_discovery_consumer_pairs=968,whole_binding_closures=0,independent_binding_experiment_claims=0,all_current_qualifications_retained=True,canonical_completed_inputs_sha256=digest(L['completed_bindings']),projected_compact_coverage_bytes=len(decoded),stored_coverage_bytes=(ROOT/V['complete_binding_supplement']['path']).stat().st_size,decoded_cap_bytes=512_000_000,stored_cap_bytes=100_000_000,exact_gzip_roundtrip=True,direct_evidence_pins_checked=len(refs),operative_role_map=pin(OUT/'current-role-map-v2.json'),automatic_promotions=0,root_adoption_required=True)
save('validation-v2.json',validation)
print('PASS-ADVISORY: exact original sets/prefixes,75 current v2 receivers,all source/discovery consumers;',len(refs),'direct pins.')
