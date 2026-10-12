"""Meaningful conservation and authority checks, with hostile mutant controls."""
from common_v1 import *
import copy,collections
scope=read('campaign-code/theory390/execution-scope-v1.json');qfile=read(OUT/'literal-producer-questions-v1.json.gz');Q=qfile['rows'];C=read(OUT/'candidate-catalogue-v1.json')['records'];R=read(OUT/'producer-probe-results-v1.json.gz')['rows'];B=read(OUT/'complete-binding-supplement-v1.json.gz')['rows'];P=read(OUT/'successor-test-portfolio-v1.json');S=read(OUT/'source-followups-v1.json');A=read(OUT/'source-action-addenda-v1.json');G=read(OUT/'exact-shared-guard-groups-v1.json.gz')['groups'];V=read(OUT/'successor-preservation-v1.json')
oldq=read('campaign-code/theory389/continuity-review/literal-producer-questions-v1.json.gz')['rows'];oldc=read(scope['complete_inputs']['current_coverage'])['rows'];olds=read(scope['complete_inputs']['literal_and_supplemental_sources']);oldp=read(scope['complete_inputs']['portfolio']);oldlife=read(scope['local_debt_lifecycle']);view=read(scope['operative_binding_view'])
def validate_questions(qs):
 assert len(qs)==2290
 for i,(q,o,c)in enumerate(zip(qs,oldq,oldc)):
  assert q['binding_index']==i and (q['commitment_id'],q['facet_id'])==(c['commitment_id'],c['facet_id'])
  assert all(q[k]==o[k]for k in ('literal_facet_question','literal_completion_test','guards','original_parent_question','original_parent_completion_test','original_question_ref'))
  assert q['all_historical_context_indices']==c['all_context_indices'] and q['incoming_current_residual']==c['current_residual']
  assert digest(q['new_prospective_query_operands'])==q['query_sha256']
def validate_sources(s):
 assert s['source_actions']==olds['source_actions'] and s['additional_source_followups']==olds['additional_source_followups']
def validate_bindings(bs):
 assert len(bs)==2290
 assert {(r['commitment_id'],r['facet_id'])for r in bs}==set(map(tuple,view['operative_pairs']))
 assert not any(r['facet_closed']or r['broader_parent_closed']or r['original_literal_guard_executed']or r['independent_experiment_per_binding']or r['automatic_promotions']for r in bs)
 for i,(b,q,r)in enumerate(zip(bs,Q,R)):
  assert b['binding_index']==i and b['all_context_indices']==q['all_historical_context_indices']
  assert b['original_question']==q['literal_facet_question'] and b['original_completion_test']==q['literal_completion_test']
  assert b['current_residual']==q['incoming_current_residual'] and b['current_scoped_candidate_inputs']==r['direct_successor_scoped_inputs']
  g=G[b['exact_shared_guard_group']];assert i in g['binding_indices'];assert digest(g['exact_receiver_predicate_tuple'])==b['exact_shared_guard_group']
  assert g['exact_receiver_predicate_tuple']=={k:q[k]for k in ('literal_facet_question','literal_completion_test','original_parent_question','original_parent_completion_test','guards','incoming_current_residual')}
validate_questions(Q);validate_sources(S);validate_bindings(B)
assert len(C)==68 and [c['ordinal']for c in C]==list(range(1,69))
assert {x for c in C for x in c['consumes_record_ids']}=={m['record_id']for m in oldp['complete_consumption_mapping']}
assert len({x for c in C for x in c['consumes_record_ids']})==74
assert len(P['tests'])==68 and {x for t in P['tests']for x in t['predecessor_test_ids']}=={t['id']for t in oldp['tests']}
assert {x for t in P['tests']for x in t['consumes_record_ids']}=={c['id']for c in C}
assert all(t['next_exact_test']!=oldp['tests'][t['ordinal']-1]['next_exact_test']for t in P['tests'])
assert V['completed_bindings']==oldlife['completed_bindings'] and len(V['completed_bindings'])==94 and V['new_completed_bindings']==[]
assert len(read(scope['complete_inputs']['historical_contexts'])['contexts'])==5307
assert {x for q in Q for x in q['all_historical_context_indices']} and sum(len(q['all_historical_context_indices'])for q in Q)==5213
assert len(A['rows'])==46 and len(A['supplemental_source_actions'])==9
assert sum(len(r['current_reviews'])for r in A['rows'])==47 and len(A['rows'][13]['current_reviews'])==2
assert A['source31_cross_owner_tests']==[3,39]
assert collections.Counter(q['current_campaign_owner']for q in Q)=={'integral-history':750,'analytic':950,'geometry':590}
assert len(read(OUT/'parent-substantive-passes-v1.json')['parents'])==63 and len({q['facet_id']for q in Q})==556
assert all(r['query_ran']and r['candidate_probe']['records_checked']==68 and r['contract_probe']['contracts_checked']==177 and not r['receiver_construction_executed']for r in R)
freeze=read(OUT/'candidate-freeze-v1.json');reg=read(freeze['registry']);assert len(reg['services'])==177 and reg['services'][:165]==read(freeze['current_services'])['services']
# Mutants are in memory only. Every failure corresponds to an actual continuity risk.
hostiles=[]
def reject(name,fn):
 try:fn()
 except (AssertionError,KeyError,IndexError):hostiles.append(dict(name=name,result='rejected'))
 else:raise AssertionError('Accepted hostile '+name)
bad=copy.deepcopy(Q);bad[0]['literal_completion_test']='different predicate';reject('changed literal completion predicate',lambda:validate_questions(bad))
badq=copy.deepcopy(Q);badq[0]['guards']={};reject('dropped original receiver guards',lambda:validate_questions(badq))
bads=copy.deepcopy(S);bads['source_actions'][13]['original_literal_falsifier']='weaker';reject('changed cross-lane source13 falsifier',lambda:validate_sources(bads))
badb=copy.deepcopy(B);badb[0]['facet_closed']=True;reject('scoped example promoted to whole binding closure',lambda:validate_bindings(badb))
reject('omitted geometry binding',lambda:validate_bindings([b for b in B if b['binding_index']!=next(x['binding_index']for x in B if x['lane']=='geometry')]))
badb2=copy.deepcopy(B);badb2[0]['original_literal_guard_executed']=True;reject('query mislabeled literal mathematical execution',lambda:validate_bindings(badb2))
out=save('validation-v1.json',dict(schema='Theory390ContinuityValidation-v1',status='PASS-ADVISORY',counts=dict(parents=63,facets=556,bindings=2290,active_contexts=5213,historical_contexts=5307,completed_inputs=94,literal_sources=46,supplements=9,old_clauses_consumed=74,new_candidate_records=68,current_contracts=165,candidate_contracts=12,exact_guard_groups=len(G),geometry_bindings=590),all_original_predicates_retained=True,all_parent_source_and_context_records_preserved=True,all68_successor_tests_changed=True,source13_deduplicated=True,source31_cross_owner_original_tests_retained=True,metadata_no_path_claims=0,mathematical_executions_per_binding_claimed=0,whole_binding_closures=0,hostile_controls=hostiles,root_adjudication_required=True,automatic_promotions=0,script=pin(OUT/'validate_review_v1.py')))
print(out)
