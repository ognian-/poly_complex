"""Additive qualification refresh; original frozen v1 files are preserved."""
"""Validate coverage conservation, current evidence routing and explicit debt.
This validates records; root mathematical adjudication remains independent.
"""
from common_v1 import *
import collections
s=read('campaign-code/theory395/execution-scope-v1.json');cv=read(OUT/'complete-binding-supplement-v3.json.gz');Q=read(OUT/'literal-producer-questions-v1.json.gz')['rows'];pr=read(OUT/'producer-probe-results-v3.json.gz');pa=read(OUT/'parent-substantive-passes-v4.json');port=read(OUT/'successor-test-portfolio-v3.json');sf=read(OUT/'source-followups-v3.json');oldsf=read(s['complete_inputs']['literal_and_supplemental_sources']);life=read(OUT/'local-debt-lifecycle-advisory-v3.json');oldlife=read(s['local_debt_lifecycle']);res=read(OUT/'residual-decisions-advisory-v3.json');C=read(cv['current_selected'])['records'];checks=0

def require(b,msg):
 global checks
 assert b,msg
 checks+=1
require(len(cv['rows'])==2290,'2290 bindings')
require(len(pa['parents'])==63,'63 parents')
require(len({r['facet_id']for r in cv['rows']})==556,'556 facets')
require({r['commitment_id']for r in cv['rows']}==set(s['carried_commitment_ids']),'all original parents')
require({(r['commitment_id'],r['facet_id'])for r in cv['rows']}=={tuple(p)for p in read(s['operative_binding_view'])['operative_pairs']},'exact operative pairs')
require(sum(len(r['literal_subclause_probes'])for r in pr['rows'])==3311,'3311 literal clauses')
require(cv['historical_contexts']==5307 and cv['active_contexts']==5213 and cv['completed_input_contexts']==94,'context counts')
for i,(r,q,p)in enumerate(zip(cv['rows'],Q,pr['rows'])):
 require(r['binding_index']==q['binding_index']==p['binding_index']==i,'binding index')
 require((r['commitment_id'],r['facet_id'])==(q['commitment_id'],q['facet_id'])==(p['commitment_id'],p['facet_id']),'binding pair')
 require(r['original_question']==q['literal_facet_question'] and r['original_completion_test']==q['literal_completion_test'],'literal question/completion retained')
 require(r['all_context_indices']==q['all_historical_context_indices'],'contexts retained')
 require(r['original_parent_question']==q['original_parent_question'] and r['original_parent_completion_test']==q['original_parent_completion_test'],'parent original retained')
 require(r['registered_required_producer']==q['registered_producer_obligation'],'producer registered')
 require(bool(r['actual_primary_receiver_pass']) and bool(r['receiver_local_primary_argument']) and bool(r['receiver_local_argument']),'new mathematical comparisons')
 require(r['query_sha256']==q['query_sha256']==p['question_sha256'],'question digest')
 require(not r['facet_closed'] and not r['broader_parent_closed'] and not r['original_literal_guard_executed'] and not r['independent_experiment_per_binding'],'honest authority boundary')
 require(not p['whole_binding_closed'] and not p['full_original_predicate_supplied'],'no unsupported closure')
 require(r['automatic_promotions']==0 and p['automatic_promotions']==0,'no automatic promotions')
 require(all(x in {c['id']for c in C}for x in r['current_completed_clause_inputs']),'current record identity')
 require(bool(r['reopening_conditions']),'explicit reopening')
 require(r['current_residual']['historical_residual_is_not_reasserted_as_current'],'historical missing-input distinction')
require(sf['source_actions']==oldsf['source_actions'],'46 source array exact')
require(sf['additional_source_followups'][:18]==oldsf['additional_source_followups'],'18 supplement prefix exact')
require(len(sf['source_actions'])==46 and len(sf['additional_source_followups'])==20,'46+20 current sources')
require(len({x['id']for x in sf['additional_source_followups']})==20,'unique supplements')
add=read(sf['current_source_addenda']);require({r['source_action_ordinal']for r in add['rows']}==set(range(46)),'source ordinals0..45')
require(all(r['current_reviews'] and r['current_test_ordinals'] and not r['literal_source_action_closed']for r in add['rows']),'fresh source passes and exact debt')
require(life['completed_bindings']==oldlife['completed_bindings'],'exact94 completed whole inputs')
require(life['partial_completed_clauses']==oldlife['partial_completed_clauses'] and life['partial_transitions']==oldlife['partial_transitions'],'exact historical partials')
require(not life['new_exact_local_discharges'] and not life['current_precise_facet_discharges'],'no invented whole discharge')
require(len(port['tests'])==len(C) and [t['ordinal']for t in port['tests']]==list(range(1,len(C)+1)),'complete current tests')
require(set(res['residual_targets'])=={c['id']for c in C},'residual target exact')
oldport=read(s['complete_inputs']['portfolio']);require({x for c in C for x in c['consumes_record_ids']}>={r['record_id']for r in oldport['complete_consumption_mapping']},'all73 inherited clauses consumed')
require({x['record_id']for x in port['complete_consumption_mapping']}=={c['id']for c in C},'every new result has successor')
require(all(t['next_exact_test'] and t['missing_registered_producer']['exact_required_input'] and t['current_qualified_guards'] for t in port['tests']),'actual next operands and guards')
newq=read(OUT/'new-discovery-handoff-v3.json')['questions'];covered={q['id']for t in port['tests']for q in t['additional_discovery_questions']};require(covered=={q['id']for q in newq},'all new discoveries enter next scope')
require(all(not p['broader_parent_closed']and p['receiver_local_argument']for p in pa['parents']),'all original parent passes pending')
for cid in ['compiler-definable-algebraization','compiler-general-five-fillers','eml-generator-completeness-invariant','poly-affine-period-compactification','t356-affine-native-chain','t356-source-affine-preimage','t356-source-filtration','t356-true-recorder']:
 require(any(p['commitment_id']==cid and p['reviewed_changed_candidate_ordinals']for p in pa['parents']),'unregistered parent '+cid)
# Exact nonauthority evidence is still pinned after current cross-line changes.
read(read(OUT/'intermediate-af-repair-v1.json')['input']) if False else None
repair=read(OUT/'intermediate-af-repair-v1.json');require(repair['all_paths_partitioned'] and repair['actual_next_paths']==11052 and repair['PF_weight_checks']==11052,'actual AF embedding receipt')
require(repair['A0_dimension']==104436 and repair['B0_dimension']==419004 and repair['finite_kernel_correction_rank']==314568,'finite-base correction')
require('beta=4' in repair['comparison']['markov_repair'],'CP-compatible correction')
for p in OUT.rglob('*'):
 if p.is_file()and '__pycache__'not in p.parts:require(p.stat().st_size<100000000,'GitHub file cap '+str(p))
save('validation-v3.json',dict(schema='Theory395ContinuityValidation-v1',status='PASS-ADVISORY',checks=checks,counts=dict(parents=63,facets=556,bindings=2290,literal_clauses=3311,historical_contexts=5307,completed_inputs=94,inherited_tests=73,current_tests=len(C),literal_sources=46,inherited_supplements=18,current_supplements=20),original_predicates_rewritten=False,independent_experiments_per_binding=0,whole_binding_closures=0,root_mathematical_adjudication_required=True,automatic_promotions=0))
print('PASS',checks,'continuity checks; authority remains with root.')
