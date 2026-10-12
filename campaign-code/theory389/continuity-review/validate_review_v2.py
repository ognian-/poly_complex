"""Exact conservation, query chronology and authority-boundary validator.

This checks records and references, never proves the mathematics of an atlas
construction. No commitment ledger, alias or publication is mutated.
"""
from common_v1 import *
import collections,ast,sys
B='campaign-code/theory389/';local=B+'continuity-review/'
bp=local+'complete-binding-supplement-v3.json.gz'
doc=read(bp);rows=doc['rows'];Q=read(local+'literal-producer-questions-v1.json.gz')['rows']
OQ=read('campaign-code/theory388/continuity-review/literal-producer-questions-v4.json.gz')['rows']
OC=read('campaign-code/theory388/root/complete-receiver-coverage-v1.json')['rows']
view=read('campaign-code/theory388/root/operative-successor-view-v1.json')
W=read('campaign-code/theory387/successor-prep/whole-view-assignment-v2.json')
S=read(B+'root/selected-records-input-v2.json')['records']
R1=read(local+'producer-probe-results-v1.json.gz');R2=read(local+'producer-probe-results-v2.json.gz')
F1=read(local+'question-freeze-v1.json');F2=read(local+'question-freeze-v2.json')
assert F1['utc']<R1['utc_finished']<F2['utc']<R2['utc_finished']
for p in F1['input_pins']+F2['input_pins']:assert pin(p['path'])==p,p['path']
assert R2['candidate_pool']['path']==B+'root/selected-records-input-v1.json'
assert doc['current_root_selection']==pin(B+'root/selected-records-input-v2.json')
assert len(rows)==len(Q)==len(OQ)==len(OC)==2290
pairs={(r['commitment_id'],r['facet_id'])for r in rows}
assert len(pairs)==2290 and pairs=={tuple(x)for x in view['operative_pairs']}
assert len({r['commitment_id']for r in rows})==63 and len({r['facet_id']for r in rows})==556
assert len(view['completed_local_pairs'])==len(W['completed_whole_inputs']['assignments'])==94
assert not pairs.intersection(tuple(x)for x in view['completed_local_pairs'])
assert len(view['all_historical_pairs'])==2290+94
contexts=[n for r in rows for n in r['all_historical_context_indices']]
assert len(contexts)==len(set(contexts))==5213
assert read(local+'summary-v3.json')['counts']['historical_contexts']==len(contexts)+94==5307
original_fields=['binding_index','commitment_id','facet_id','all_historical_context_indices','literal_facet_question','literal_completion_test','question_display_kind','completion_display_kind','original_parent_question','original_parent_completion_test','original_question_ref','original_binding_ref','original_registered_test_payload','guards','guards_authority','registered_producer_obligation','prior_completed_clauses']
selected_by_pair=collections.defaultdict(list)
for j,s in enumerate(S):
    for b in s['existing_bindings']:selected_by_pair[(b['commitment_id'],b['facet_id'])].append(s['id'])
for i,(r,q,oq,oc,p1,p2) in enumerate(zip(rows,Q,OQ,OC,R1['rows'],R2['rows'])):
    for k in original_fields:assert r[k]==q[k]==oq[k],(i,k)
    assert r['inherited_complete_coverage']==oc
    assert r['incoming_current_residual']==r['exact_missing_input']==oc['current_residual']
    assert r['historical_question_query']==oq['query']
    assert r['query']==q['query']==p1['query']==p2['query']
    assert hashlib.sha256(r['query'].encode()).hexdigest()==r['full_query_sha256']==p1['question_sha256']==p2['question_sha256']
    assert r['literal_original_question'] and r['literal_completion_test'] and r['exact_missing_input']
    assert r['original_question_ref'] and r['literal_question_and_guard_input']
    assert p1['candidate_probe']['records_checked']==p2['candidate_probe']['records_checked']==74
    assert p1['contract_probe']['contracts_checked']==p2['contract_probe']['contracts_checked']==165
    assert p1['query_ran'] and p2['query_ran']
    assert r['prospective_bounded_probe']['manifest']==pin(local+'producer-probe-results-v2.json.gz')
    assert r['root_selected_binding_ids']==selected_by_pair[(r['commitment_id'],r['facet_id'])]
    for z in r['root_declared_changed_binding_context']:
        s=next(s for s in S if s['id']==z['record_id'])
        assert z['actual_scoped_statement']==s['statement'] and z['scoped_guards']==s['guards'] and z['precise_scoped_residual']==s['remaining_operand']
        assert not z['original_question_completed'] and not z['counts_as_new_independent_experiment']
    assert not r['original_guard_discharged'] and not r['original_facet_closed'] and not r['broader_parent_closed'] and not r['independent_mathematical_experiment']
    assert r['automatic_promotions']==0
    assert all(not x['original_binding_closed'] and not x['original_receiver_guard_executed'] for x in r['advisory_changed_binding_context'])
assert collections.Counter(r['lane']for r in rows)==dict(analytic=950,geometry=590,**{'integral-history':750})
assert sum(r['question_display_kind'].startswith('registered-receiver-completion-request')for r in rows)==74
assert sum(r['completion_display_kind'].startswith('current-root-adjudicated-receiver-completion-operand')for r in rows)==54
assert sum(bool(r['root_declared_changed_binding_context'])for r in rows)==348
assert sum(len(r['root_declared_changed_binding_context'])for r in rows)==507
assert sum(bool(r['direct_successor_scoped_inputs'])for r in rows)==356
assert sum(bool(r['direct_successor_scoped_inputs']) and not r['root_declared_changed_binding_context']for r in rows)==8
source=read(local+'source-action-supplement-v3.json')
assert len(source['source_actions'])==46 and [r['source_action_ordinal']for r in source['source_actions']]==list(range(46))
oldsource={r['source_action_ordinal']:r for r in read('campaign-code/theory388/continuity-review/source-action-supplement-v3.json')['source_actions']}
for r in source['source_actions']:
    n=r['source_action_ordinal'];o=oldsource[n]
    assert r['literal_original_action']==r['next_action']==o['literal_original_action']
    assert r['literal_original_falsifier']==r['next_falsifier']==o['literal_original_falsifier']
    assert r['inherited_complete_source_record']==o and not r['whole_original_action_closed']
    assert r['current_review'] and r['current_review_ref'] and r['current_source_mechanism_application'] and r['reviewed_scope_residual']
    assert r['root_scoped_applications']
    for a in r['root_scoped_applications']:
        assert a['record_local_map_claimed']is False and a['literal_source_action_closed']is False
        assert a['source_result']['manifest']==pin(B+'root/selected-records-input-v2.json')
assert sum(len(r['root_scoped_applications'])for r in source['source_actions'])==100
assert len(source['supplemental_source_associations'])==9
assert source['current_owner_counts']==dict(analytic=12,geometry=12,**{'integral-history':22})
s31=source['source_actions'][31]['cross_owner_original_receiver_correction']
assert s31['required_integral_test_ordinals']==[3,39] and len(s31['actual_changed_inputs'])==2
assert 'pi1 injectivity' in source['source_actions'][11]['source_hypothesis_correction']
assert source['source_actions'][22]['same_event_probability_correction']['manifest']==pin(B+'review-integral/cylinder-probability-correction-v1.json')
pres=read(local+'successor-preservation-v3.json')
assert pres['binding_supplement']==pin(bp) and pres['source_action_supplement']==pin(local+'source-action-supplement-v3.json')
assert len(pres['parent_assignments'])==63 and len(pres['facet_assignments'])==556
assert pres['completed_whole_input_prefix']['canonical_sha256']==digest(W['completed_whole_inputs'])
assert pres['all5307_historical_contexts']==W['all5307_historical_contexts']
for collection,key in [('parent_assignments','commitment_id'),('facet_assignments','facet_id')]:
    assert sorted(i for r in pres[collection]for i in r['binding_indices'])==list(range(2290))
    for r in pres[collection]:assert all(rows[i][key]==r[key]for i in r['binding_indices'])
assert {n for s in S for n in s['test_ordinals']}==set(range(1,68))
prior=read('campaign-code/theory388/root/selected-records-input-v2.json')['records']
assert {x for s in S for x in s['consumes_record_ids']}=={r['id']for r in prior}
assert len(prior)==62
for p in P.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
if '--check-only' in sys.argv:
    print('PASS read-only verification of complete2290/63/556/46/5307/94 conservation and prospective audit')
    raise SystemExit(0)
save('validation-v2.json',dict(schema='Theory389ContinuityValidation-v2',status='PASS',utc=utc(),counts=read(local+'summary-v3.json')['counts'],checks=['All2290 original question/completion/guard records and all prior coverage records conserved exactly','Original74 question-display and54 completion fallbacks explicitly retained','All5213 active contexts plus94 completed inputs preserve5307 contexts; no completed pair reopened','Two actual prospective passes with strict freeze/query timestamp ordering; final detached root-v2 wording chronology preserved','All67 mandatory test ordinals consume exactly all62 predecessor record IDs','All348 final root scoped bindings and507 associations match the selected records exactly','All46 literal source actions/falsifiers and owner22/12/12 preserve100 classified associations;9 supplemental roles are separate','Source31 original3/39,source11 retraction/pi1,source22 probability correction verified','All63 parent and556 facet assignments cover all2290 rows without omissions','No whole closure, original guard execution, independent experiment or metadata-to-no-path assertion'],validator=pin(P/'validate_review_v2.py'),final_binding_supplement=pin(bp),final_source_supplement=pin(local+'source-action-supplement-v3.json'),final_preservation=pin(local+'successor-preservation-v3.json'),automatic_promotions=0,validation_is_not_mathematical_promotion=True))
print('PASS complete2290/63/556/46/5307/94 conservation and prospective audit; all67 tests consume62 predecessor inputs; no whole closure')
