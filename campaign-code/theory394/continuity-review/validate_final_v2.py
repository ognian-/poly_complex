"""Semantic pin/pointer and continuity audit, separate from the serializer."""
from common_v1 import *
import copy,collections
cache={};pins_checked={};resolved=0
def document(p):
 p=p if isinstance(p,dict)else pin(p)
 k=p['path'];actual=pins_checked.get(k)
 if actual is None:actual=pin(k);pins_checked[k]=actual
 assert all(actual[x]==p[x]for x in ['bytes','sha256']),k
 if k not in cache:cache[k]=read(p)
 return cache[k]
def at(doc,path):
 v=doc
 if path:
  assert path.startswith('/')
  for key in path[1:].split('/'):
   key=key.replace('~1','/').replace('~0','~');v=v[int(key)]if isinstance(v,list)else v[key]
 return v
def resolve(ref):
 global resolved
 resolved+=1
 return at(document(ref['manifest']),ref['json_pointer'])
scope=document('campaign-code/theory394/execution-scope-v1.json');qdoc=document(OUT/'literal-producer-questions-v1.json.gz');Q=qdoc['rows'];oldQ=document('campaign-code/theory393/continuity-review/literal-producer-questions-v1.json.gz')['rows'];oldB=document(scope['complete_inputs']['current_coverage'])['rows'];cov=document(OUT/'complete-binding-supplement-v1.json.gz');B=cov['rows'];sel=document(cov['current_selected']);C=sel['records'];D=document(OUT/'reviewed-donor-guard-decisions-v2.json')['records'];P=document(OUT/'successor-test-portfolio-v1.json');oldP=document(scope['complete_inputs']['portfolio']);S=document(OUT/'source-followups-v1.json');oldS=document(scope['complete_inputs']['literal_and_supplemental_sources']);A=document(OUT/'source-action-addenda-v1.json');L=document(OUT/'local-debt-lifecycle-advisory-v1.json');oldL=document(scope['local_debt_lifecycle']);V=document(scope['operative_binding_view']);G=document(OUT/'exact-shared-guard-groups-v1.json.gz')['groups'];contexts=document(scope['complete_inputs']['historical_contexts']);parents=document(OUT/'parent-substantive-passes-v2.json')['parents'];R=document(OUT/'producer-probe-results-v2.json.gz')['rows']
byid={r['id']:r for r in C}
def questions(qs):
 assert len(qs)==2290
 keys=['binding_index','commitment_id','facet_id','all_historical_context_indices','literal_facet_question','literal_completion_test','guards','original_parent_question','original_parent_completion_test','original_question_ref','original_registered_test_payload','registered_producer_obligation']
 for i,(q,o,b)in enumerate(zip(qs,oldQ,oldB)):
  assert all(q[k]==o[k]for k in keys),(i,'literal core')
  assert q['incoming_current_residual']==b['current_residual']
  assert q['all_historical_context_indices']==b['all_context_indices']
  assert digest(q['new_prospective_query_operands'])==q['query_sha256']
  original=resolve(q['original_question_ref']);assert isinstance(original,(dict,str,list))
def sources(s):
 assert s['source_actions']==oldS['source_actions']
 assert s['additional_source_followups'][:17]==oldS['additional_source_followups']
 assert len(s['additional_source_followups'])==18
 assert {r['id']for r in s['additional_source_followups'][17:]}=={'finite-transfer-2609.27799'}
 assert len({r['id']for r in s['additional_source_followups']})==18
 assert [r['candidate_successor_test_ordinals']for r in s['additional_source_followups'][17:]]==[[73]]
def bindings(bs):
 assert len(bs)==2290
 assert [(r['commitment_id'],r['facet_id'])for r in bs]==[tuple(x)for x in V['operative_pairs']]
 for i,(b,q,r)in enumerate(zip(bs,Q,R)):
  assert b['binding_index']==i and b['all_context_indices']==q['all_historical_context_indices']
  assert b['original_question']==q['literal_facet_question'] and b['original_completion_test']==q['literal_completion_test']
  assert all(b[k]is False for k in ['facet_closed','broader_parent_closed','original_literal_guard_executed','independent_experiment_per_binding']) and b['automatic_promotions']==0
  assert resolve(b['literal_question_and_guard_input'])==q
  assert resolve(b['prospective_bounded_probe'])==r
  assert resolve(b['current_residual']['literal_receiver_completion_ref'])==q['literal_completion_test']
  assert resolve(b['current_residual']['literal_guard_ref'])==q['guards']
  assert resolve(b['current_residual']['historical_residual_ref'])==q['incoming_current_residual']
  assert b['current_residual']['historical_residual_is_not_reasserted_as_current']
  g=G[b['exact_shared_guard_group']];assert i in g['binding_indices'];assert digest(g['exact_receiver_predicate_tuple'])==b['exact_shared_guard_group']
  assert g['exact_receiver_predicate_tuple']=={k:q[k]for k in ['literal_facet_question','literal_completion_test','original_parent_question','original_parent_completion_test','guards']}
  for d in b['changed_binding_context']:
   donor=resolve(d['donor_boundary']);assert donor['id']==d['candidate_id'] and donor['ordinal']==d['ordinal']
   chosen=resolve(donor['root_qualified_record']);assert chosen['id']==d['candidate_id']
   assert donor['manual_receiver_boundary']==chosen['remaining_operand'] and donor['actual_scoped_statement']==chosen['statement'] and donor['actual_receiver']==chosen['actual_receiver']
   assert not d['whole_binding_closed'] and not d['original_receiver_execution_claimed']
  for rr in b['reopening_conditions']:
   assert resolve(rr['exact_missing_input_ref'])==q['literal_completion_test']
   for dr in rr['current_donor_next_probe_refs']:assert isinstance(resolve(dr),str) and len(resolve(dr))>30
def completion_clauses(payload,pointer=''):
 if isinstance(payload,str):return [(pointer,payload)]
 if isinstance(payload,list):return [x for i,v in enumerate(payload)for x in completion_clauses(v,pointer+'/'+str(i))]
 if isinstance(payload,dict):return [x for k,v in payload.items()for x in completion_clauses(v,pointer+'/'+k)]
 return [(pointer,payload)]
initial_probes=document(OUT/'producer-probe-results-v1.json.gz')['rows']
assert sum(len(r['literal_subclause_probes'])for r in initial_probes)==3311
for q,r in zip(Q,initial_probes):
 assert [(p['literal_completion_pointer'],p['required_original_operand'])for p in r['literal_subclause_probes']]==completion_clauses(q['literal_completion_test'])
 assert all(p['original_operand_discharged'] is False for p in r['literal_subclause_probes'])
 assert r['precise_remaining_original_operand']['registered_producer']==q['registered_producer_obligation']
 assert r['precise_remaining_original_operand']['active_guards']==q['guards']
questions(Q);sources(S);bindings(B)
assert document(OUT/'full-parent-resolution-audit-v1.json')['all_core_predicates_unchanged'] is True
assert len(C)==73 and [r['ordinal']for r in C]==list(range(1,74))
assert {x for c in C for x in c.get('consumes_record_ids',[])}>={x['record_id']for x in oldP['complete_consumption_mapping']}
assert len(P['tests'])==73 and [t['ordinal']for t in P['tests']]==list(range(1,74))
assert {x for t in P['tests']for x in t['predecessor_test_ids']}=={t['id']for t in oldP['tests']}
assert {x for t in P['tests']for x in t['consumes_record_ids']}==set(byid)
assert [m['record_id']for m in P['complete_consumption_mapping']]==[c['id']for c in C]
for t in P['tests']:
 c=resolve(t['current_scoped_input_ref']);assert t['consumes_record_ids']==[c['id']]
 assert t['current_exact_residuals']==[c['remaining_operand']]
 assert t['missing_registered_producer']['registered_commitment_ids']==c['parents']
 assert t['missing_registered_producer']['exact_required_input']==c['remaining_operand']
 assert t['next_exact_test']==c.get('next_exact_test',c['remaining_operand'])
 assert t['current_qualified_guards']==c['guards']
assert L['completed_bindings']==oldL['completed_bindings'] and len(L['completed_bindings'])==94
assert L['partial_completed_clauses']==oldL['partial_completed_clauses'] and L['partial_transitions']==oldL['partial_transitions']
assert L['new_exact_local_discharges']==[] and len(L['new_completed_scoped_clauses'])==73
assert len(parents)==63 and {p['commitment_id']for p in parents}==set(scope['carried_commitment_ids'])
assert len({q['facet_id']for q in Q})==556
assert collections.Counter(q['current_campaign_owner']for q in Q)=={'integral-history':750,'analytic':950,'geometry':590}
# Resolve every actual context and test its original canonical bytes, not only the containing file pin.
assert len(contexts['contexts'])==5307
for ctx in contexts['contexts']:
 item=at(document(contexts['documents'][ctx['document']]),ctx['json_pointer'])
 raw=json.dumps(item,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
 assert len(raw)==ctx['canonical_bytes'] and hashlib.sha256(raw).hexdigest()==ctx['canonical_sha256']
active=[j for b in B for j in b['all_context_indices']];assert len(active)==5213 and len(set(active))==5213
oldpairs={(b['commitment_id'],b['facet_id'])for b in oldL['completed_bindings']};complete=[i for i,c in enumerate(contexts['contexts'])if(c['commitment_id'],c['facet_id'])in oldpairs]
assert len(complete)==94 and not set(active)&set(complete) and set(active)|set(complete)==set(range(5307))
for b in B:
 assert all((contexts['contexts'][j]['commitment_id'],contexts['contexts'][j]['facet_id'])==(b['commitment_id'],b['facet_id'])for j in b['all_context_indices'])
assert len(A['rows'])==46 and len(A['supplemental_source_actions'])==18
assert [r['source_action_ordinal']for r in A['rows']]==list(range(46))
for r,original in zip(A['rows'],oldS['source_actions']):
 assert r['literal_original_action']==original['original_literal_next_action'] and r['literal_original_falsifier']==original['original_literal_falsifier']
 assert resolve(r['full_inherited_source_ref'])==original and r['current_source_action_accounted_once']
 for rr in r['current_reviews']:assert isinstance(resolve(rr['full_review']),dict)
assert A['rows'][13]['primary_effort_owner']=='integral-history' and A['rows'][23]['primary_effort_owner']=='integral-history' and A['source31_cross_owner_tests']==[3,39,46]
document(A['root_source23_receipt'])
res=document(OUT/'residual-decisions-advisory-v1.json');assert set(res['residual_targets'])==set(byid)
for rid,d in res['residual_targets'].items():
 assert d['remaining_operand']==byid[rid]['remaining_operand'] and d['completed_subtests']==[byid[rid]['statement']]
 assert not d['full_parent_closed'] and not d['new_pending_records']
 for b in d['existing_bindings']+d['cross_line_guard_bindings']:
  lit=resolve(b['literal_receiver_ref']);assert(lit['commitment_id'],lit['facet_id'])==(b['commitment_id'],b['facet_id'])
assert A['rows'][20]['exact_source_followup']['mandatory_successor_test_ordinals']==[4]
assert P['tests'][3]['additional_exact_source_followup']==A['rows'][20]['exact_source_followup']
from check_current_semantics_v1 import assert_corrected_current
assert_corrected_current(C,parents,R,A,P,D)
assert 'd2' in C[3]['remaining_operand']
for q,r in zip(Q,R):
 assert [(p['literal_completion_pointer'],p['required_original_operand'])for p in r['literal_subclause_probes']]==completion_clauses(q['literal_completion_test'])
 assert all(p['original_operand_discharged']is False for p in r['literal_subclause_probes'])
assert not read(OUT/'candidate-catalogue-v1.json')['records'][72]['full_inherited_test_ref']
assert P['tests'][72]['predecessor_test_ids']==[] and P['tests'][72]['new_discovery_test']
assert {56,60,61,72}<=set(P['tests'][72]['cross_test_consumers'])
assert A['rows'][23]['accepted_search_diagnostic']['mandatory_successor_test_ordinals']==[14,64,72,73]
assert all('accepted_relevance_diagnostic_handoff'in P['tests'][n-1]for n in [14,64,72,73])
assert all('full_marked_binary_input'in P['tests'][n-1]for n in [7,46,55,60])
assert all('new_crossline_guard_investigation'in P['tests'][n-1]for n in [56,61,72,73])
# Hostile in-memory changes exercise current correction and pointer/prefix storage.
hostiles=[]
def reject(name,fn):
 try:fn()
 except(AssertionError,KeyError,IndexError):hostiles.append(dict(name=name,result='rejected'))
 else:raise AssertionError('Accepted hostile '+name)
qbad=copy.deepcopy(Q[:1])+Q[1:];qbad[0]['literal_completion_test']='weaker';reject('rewritten literal completion',lambda:questions(qbad))
sbad=copy.deepcopy(S);sbad['additional_source_followups'][0]['id']='replacement';reject('rewritten old supplement',lambda:sources(sbad))
sbad2=copy.deepcopy(S);sbad2['additional_source_followups'][0],sbad2['additional_source_followups'][1]=sbad2['additional_source_followups'][1],sbad2['additional_source_followups'][0];reject('reordered old supplement prefix',lambda:sources(sbad2))
sbad3=copy.deepcopy(S);sbad3['additional_source_followups'].pop(0);reject('removed old supplement',lambda:sources(sbad3))
sbad4=copy.deepcopy(S);sbad4['source_actions'][13]['original_literal_falsifier']='weakened';reject('changed source13 falsifier',lambda:sources(sbad4))
bbad=copy.deepcopy(B[:1])+B[1:];bbad[0]['facet_closed']=True;reject('scoped result closes whole facet',lambda:bindings(bbad))
bbad2=copy.deepcopy(B[:1])+B[1:];bbad2[0]['changed_binding_context'][0]['donor_boundary']['json_pointer']='/records/70';reject('valid file pin but wrong donor pointer',lambda:bindings(bbad2))
bbad3=copy.deepcopy(B[:1])+B[1:];bbad3[0]['original_literal_guard_executed']=True;reject('prospective guard inspection relabeled receiver execution',lambda:bindings(bbad3))
reject('missing binding',lambda:bindings(B[:-1]))
pbad=copy.deepcopy(parents);pbad[11]['receiver_local_argument']='Actual endpoint map Z/10 to Z/20 has cokernel Z/2.'
reject('stale current endpoint obstruction',lambda:assert_corrected_current(C,pbad,R,A,P,D))
ab=copy.deepcopy(A);ab['rows'][20]['current_reviews'][0]['actual_receiver_pass']='Actual target H1 is Z/20.'
reject('source20 current summary keeps withdrawn result',lambda:assert_corrected_current(C,parents,R,ab,P,D))
rb=copy.deepcopy(R[:1])+R[1:];rb[0]['current_output_candidates'][0]['changed_output']='Missing current Galois producer.'
reject('current probe silently substitutes old missing input',lambda:assert_corrected_current(C,parents,rb,A,P,D))
cb=copy.deepcopy(C);cb[7]['statement']='No positive-volume producer exists.';cb[7]['actual_receiver']='Missing original volume construction.'
reject('supplied baker producer dropped from current semantics',lambda:assert_corrected_current(cb,parents,R,A,P,D))

save('validation-v1.json',dict(schema='Theory394ContinuitySemanticValidation-v1',status='PASS-ADVISORY',counts=dict(parents=63,facets=556,bindings=2290,active_contexts=5213,historical_contexts=5307,completed_inputs=94,literal_sources=46,inherited_supplements=17,appended_supplements=1,successor_supplements=18,inherited_clauses_consumed=72,current_records=73,successor_tests=73,current_contracts=188,candidate_contracts=2,literal_subclauses=3311,exact_guard_groups=len(G),geometry_bindings=590,semantic_json_pointers_resolved=resolved,pinned_documents_checked=len(pins_checked)),all_original_predicates_retained=True,all_context_canonical_payloads_verified=True,complete_context_partition_verified=True,completed_prefix_evidence_exact=True,current_residuals_do_not_reassert_obsolete_guards=True,root_qualified_donor_pointer_identity_verified=True,source13_deduplicated=True,source31_cross_owner_original_tests_retained=True,mathematical_executions_per_binding_claimed=0,whole_binding_closures=0,hostile_controls=hostiles,root_adjudication_required=True,automatic_promotions=0,source20_corrected_integral_iso_propagated=True,source23_current_runtime_qualifications_preserved=True,postreview_correction=pin(OUT/'postreview-correction-v1.json'),script=pin(OUT/'validate_final_v2.py')))
print('PASS: full semantic pointer/core/context conservation, current donor feedback,73 successor tests,46+18 sources,13 hostile rejections.')
