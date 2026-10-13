"""Explicit additive current-view qualification for two reviewed literal closures.

This module never establishes a mathematical result. It consumes root's exact
admission and its independent full-predicate review, preserves all opening
investigations, and removes only the admitted pairs from pending target lists.
The original v1 role bytes and original literal predicates remain untouched.
"""
from common_v1 import *
from copy import deepcopy

STATE = {}
SUMMARY = (
    'The original good-prime/saturated-stabilizer predicate is complete on the actual '
    'CM11 Jacobian reductions at p=23,67. Full integral Frobenius valuation relations '
    'and normalized rank five exclude every nonzero root-of-unity character. Thus '
    'the reduced Frobenius and Lefschetz groups coincide, and the exact integral '
    'even relation kernel is zero, including the index-two parity lattice and finite '
    'mu2 question. The rational principal theta supplies the nonempty common '
    'stabilizer certificate. Divisor-generated balanced Tate spaces on every power '
    'have nondegenerate complementary pairings, proving numerical=homological '
    'equivalence and faithful realization for every ell distinct from p; ell0=3 '
    'is common to both reductions. The proof uses the reopened Theory379-380 '
    'all-power producer, not rationally vanishing finite-field torsion translates.'
)
BOUNDARY = (
    'This literal facet has no remaining clause on the two declared reductions. '
    'Its broader parents remain open: the characteristic-3 geometric crystalline '
    'eigenbasis and Frobenius unit cocycle, integral cycle-lattice saturation, '
    'finite-level Tate lifting, characteristic-zero period marking, CM15 original '
    'H1 maps and prescribed cubic/Kuga-Satake correspondences are separate obligations. '
    'A new reduction or changed dependency requires a new exact check, not routine '
    'replay of this completed input.'
)

def configure_closure(request, questions, life, scope):
    admission = read(request['binding_completion_admission'])
    review = read(admission['independent_review'])
    rows = admission['completed_bindings']
    assert rows == review['accepted_bindings'] and len(rows) == 2
    assert admission['selected_records'] == review['selected_records'] == request['root_selected']
    assert admission['root_adjudicated'] and admission['adjudicated_by'] == 'root'
    assert not admission['full_parent_closed'] and review['broad_parent_closures'] == 0
    assert review['status'] == 'PASS-ADVISORY' and review['independent_of_primary']
    assert review['recommendation'] == 'ACCEPT-EXACT-LITERAL-BINDINGS'
    assert admission['opening_operative_view'] == scope['operative_binding_view']
    assert admission['literal_questions'] == pin(OUT/'literal-producer-questions-v1.json.gz')
    assert {r['binding_index'] for r in rows} == {195,1209}
    for r in rows:
        q = questions[r['binding_index']]
        assert (r['commitment_id'],r['facet_id']) == (q['commitment_id'],q['facet_id'])
        assert r['literal_facet_question'] == q['literal_facet_question']
        assert r['literal_completion_test'] == q['literal_completion_test']
        assert r['literal_guards'] == q['guards']
        assert r['full_literal_predicate_proved'] and not r['full_parent_closed']
        for evidence in r['proof_evidence'] + r['dependency_evidence']:
            actual = pin(evidence['path'])
            assert actual == evidence
    closed = {(r['commitment_id'],r['facet_id']) for r in rows}
    pending = [q for q in questions if (q['commitment_id'],q['facet_id']) not in closed]
    assert len(pending)==2288 and len({q['facet_id'] for q in pending})==555
    active_contexts = {n for q in pending for n in q['all_historical_context_indices']}
    assert len(active_contexts)==5211
    assert len(life['completed_bindings'])==94
    STATE.update(request=request,admission=admission,review=review,rows=rows,closed=closed,
                 byindex={r['binding_index']:r for r in rows},questions=questions,scope=scope,
                 old_life=life,pending=pending,active_contexts=active_contexts)


def completion_ref(index):
    j = next(i for i,r in enumerate(STATE['rows']) if r['binding_index']==index)
    return dict(manifest=STATE['request']['binding_completion_admission'],
                json_pointer='/completed_bindings/'+str(j),full_record_preserved=True)


def completed_input():
    return dict(facet_id=STATE['rows'][0]['facet_id'],binding_indices=[195,1209],
                completed_literal_bindings=[dict(commitment_id=r['commitment_id'],facet_id=r['facet_id']) for r in STATE['rows']],
                producer_record_ids=STATE['rows'][0]['record_ids'],
                root_admission=STATE['request']['binding_completion_admission'],
                independent_review=STATE['admission']['independent_review'],
                completed_receiver_certificate=SUMMARY,remaining_broader_obligations=BOUNDARY,
                current_root_selected=STATE['request']['root_selected'],
                replay_as_new_work=False,full_parent_closed=False,automatic_promotions=0)


def closed_pair(row):
    return (row['commitment_id'],row['facet_id']) in STATE['closed']


def qualify_closed_probe(row):
    index=row['binding_index']
    if index not in STATE['byindex']:return
    row.update(full_original_predicate_supplied=True,whole_binding_closed=True,
               exact_literal_completion=completion_ref(index),
               receiver_local_completed_predicate=SUMMARY,remaining_broader_obligations=BOUNDARY,
               authority='Root-admitted reviewed written proof with exact arithmetic reconstruction; no native constructor, callable service or formal theorem inferred.')
    arg=row['receiver_local_primary_argument']
    arg.update(full_original_predicate_supplied=True,exact_literal_completion=completion_ref(index),
               receiver_local_completed_predicate=SUMMARY,
               nonclosing_donor_residuals_are_separate_obligations=True)
    for clause in row['literal_subclause_probes']:
        clause.update(full_original_operand_discharged=True,feedback=SUMMARY+' '+BOUNDARY,
                      exact_literal_completion=completion_ref(index))


def qualify_closed_coverage(row):
    index=row['binding_index']
    if index not in STATE['byindex']:return
    accepted=STATE['byindex'][index]
    row.update(facet_closed=True,broader_parent_closed=False,original_literal_guard_executed=True,
               original_literal_guard_authority='Reviewed written proof, named mathematical imports and independent exact arithmetic; not a native execution claim.',
               receiver_local_argument=SUMMARY+' '+BOUNDARY,
               exact_literal_completion=completion_ref(index),completed_literal_input=completed_input())
    row['receiver_local_primary_argument'].update(full_original_predicate_supplied=True,
               exact_literal_completion=completion_ref(index),receiver_local_completed_predicate=SUMMARY,
               nonclosing_donor_residuals_are_separate_obligations=True)
    row['current_residual']=dict(status='completed-exact-literal-predicate-on-declared-reductions',
               literal_receiver_completion_ref=ptr(OUT/'literal-producer-questions-v1.json.gz','/rows/'+str(index)+'/literal_completion_test'),
               literal_guard_ref=ptr(OUT/'literal-producer-questions-v1.json.gz','/rows/'+str(index)+'/guards'),
               missing_literal_clauses=[],exact_literal_completion=completion_ref(index),
               current_receiver_argument=SUMMARY,remaining_broader_obligations=BOUNDARY,
               historical_residual_ref=ptr(OUT/'literal-producer-questions-v1.json.gz','/rows/'+str(index)+'/incoming_current_residual'),
               historical_residual_is_not_reasserted_as_current=True)
    for key in ('current_scoped_candidate_inputs','current_completed_clause_inputs'):
        row[key]=sorted(set(row[key]+accepted['record_ids']))
    for d in row['changed_binding_context']:
        d['whole_binding_closed']=True
        d['decision']=('The full original literal predicate is completed by the independently reviewed record31 ordinary-prime certificate. '
                       'Other candidate boundaries remain separate scoped inputs and cannot reopen this unchanged completed predicate.')
        d['original_receiver_execution_claimed']=False
        d['exact_literal_completion']=completion_ref(index)
    row['reopening_conditions']=deepcopy(accepted['reopening_conditions'])


def save_current(name,data):
    """Qualify each newly generated v2 role before immutable serialization."""
    assert STATE and '-v3.' in name,name
    if isinstance(data.get('schema'),str) and data['schema'].endswith('-v1'):
        data['schema']=data['schema'][:-3]+'-v3'
    if name=='parent-substantive-passes-v3.json':
        for p in data['parents']:
            bindings=[r for r in STATE['rows'] if r['commitment_id']==p['commitment_id']]
            if bindings:
                p['receiver_local_argument'] += ' '+SUMMARY+' '+BOUNDARY
                p['completed_original_facet_inputs']=[completion_ref(r['binding_index']) for r in bindings]
                p['pending_binding_indices']=[i for i in p['all_binding_indices'] if i not in STATE['byindex']]
                p['status']='substantive-current-receiver-comparison-with-exact-local-completion-and-separate-parent-debt'
    elif name=='reviewed-donor-guard-decisions-v3.json':
        r=data['records'][30]
        r.update(whole_binding_completion_recommended=True,exact_completed_inputs=completed_input())
    elif name=='post-discovery-question-feedback-v3.json':
        data.update(exact_literal_reopening_and_completion=completed_input(),
                    prior_all_open_view_historical=pin(OUT/'post-discovery-question-feedback-v1.json'))
    elif name=='producer-probe-results-v3.json.gz':
        for r in data['rows']:qualify_closed_probe(r)
        data.update(whole_binding_closures=2,pending_bindings=2288,completed_inputs=96,
                    binding_completion_admission=STATE['request']['binding_completion_admission'])
    elif name=='complete-binding-supplement-v3.json.gz':
        for r in data['rows']:qualify_closed_coverage(r)
        data.update(new_whole_binding_closures=2,active_contexts=5213,completed_input_contexts=94,
                    successor_active_contexts=5211,successor_completed_inputs=96,
                    pending_bindings=2288,pending_facets=555,opening_bindings=2290,opening_facets=556,
                    retained_current_investigations=2290,binding_completion_admission=STATE['request']['binding_completion_admission'])
    elif name=='residual-decisions-advisory-v3.json':
        removed=[]
        for rid,target in data['residual_targets'].items():
            for field in ('existing_bindings','cross_line_guard_bindings'):
                old=target[field]
                removed.extend(dict(record_id=rid,target_field=field,commitment_id=r['commitment_id'],facet_id=r['facet_id'],binding_index=r['binding_index']) for r in old if closed_pair(r))
                target[field]=[r for r in old if not closed_pair(r)]
            if rid==STATE['rows'][0]['record_ids'][0]:target['reusable_completed_literal_inputs']=[completed_input()]
        data.update(new_whole_binding_closures=2,removed_only_exact_completed_target_occurrences=removed,
                    binding_completion_admission=STATE['request']['binding_completion_admission'])
    elif name=='source-action-addenda-v3.json':
        for r in data['rows']:
            ns={n for a in r['current_changed_applications'] for n in a['test_ordinals']}
            if ns & {31,50,57}:r['reusable_completed_literal_inputs']=[completed_input()]
        for r in data['supplemental_source_actions']:
            if set(r['test_ordinals']) & {31,50,57}:r['reusable_completed_literal_inputs']=[completed_input()]
        data['source_specific_completion_boundary']='The two completed original CM11 bindings are reusable source inputs; broader original source predicates and other receiver adapters retain their exact separate status.'
    elif name=='successor-test-portfolio-v3.json':
        data['counts'].update(facets=555,bindings=2288,opening_facets=556,opening_bindings=2290,
                              active_contexts=5211,completed_inputs=96,new_exact_completed_bindings=2)
        for n in (31,50,57):data['tests'][n-1]['reusable_completed_literal_inputs']=[completed_input()]
        data['completed_literal_inputs']=deepcopy(STATE['rows'])
        data['strongest_successor_frontier'] += ' Consume the completed CM11 p23/67 good-prime and saturated-stabilizer certificate as a reusable input, retaining the distinct characteristic-3 crystalline marking and characteristic-zero target obligations.'
    elif name=='residual-handoff-advisory-v3.json':
        assert all(not closed_pair(b) for r in data['rows'] for k in ('existing_bindings','cross_line_guard_bindings') for b in r[k])
        data.update(exact_completed_inputs=deepcopy(STATE['rows']),new_whole_binding_closures=2)
    elif name=='local-debt-lifecycle-advisory-v3.json':
        data.update(completed_bindings=deepcopy(STATE['old_life']['completed_bindings'])+deepcopy(STATE['rows']),
                    new_exact_local_discharges=deepcopy(STATE['rows']),
                    current_precise_facet_discharges=deepcopy(STATE['rows']),
                    binding_completion_admission=STATE['request']['binding_completion_admission'],
                    new_whole_binding_closures=2,opening_binding_investigations=2290,
                    pending_bindings=2288,pending_facets=555,completed_inputs=96,
                    root_admitted_exact_completions=True,
                    independent_literal_review=STATE['admission']['independent_review'])
        data['new_completed_scoped_clauses'][30].update(whole_binding_completed=True,
                    exact_completed_bindings=deepcopy(STATE['rows']),full_parent_closed=False)
        for p in data['parent_lifecycle']:
            bindings=[r for r in STATE['rows'] if r['commitment_id']==p['commitment_id']]
            if bindings:p['completed_facet_inputs']=[completion_ref(r['binding_index']) for r in bindings]
    elif name=='successor-preservation-v3.json':
        life_pin=pin(OUT/'local-debt-lifecycle-advisory-v3.json')
        life=read(life_pin)
        view=deepcopy(read(STATE['scope']['operative_binding_view']))
        view.update(schema='Theory397AdvisoryOperativeBindingView-v2',
                    previous=STATE['scope']['operative_binding_view'],local_lifecycle=life_pin,
                    residual_handoff=pin(OUT/'residual-handoff-advisory-v3.json'),
                    operative_pairs=[p for p in view['operative_pairs'] if tuple(p) not in STATE['closed']],
                    completed_local_pairs=view['completed_local_pairs']+[[r['commitment_id'],r['facet_id']] for r in STATE['rows']],
                    root_adoption_required=True,binding_completion_admission=STATE['request']['binding_completion_admission'])
        vp=save('operative-binding-view-advisory-v3.json',view)
        data.update(whole_binding_partition=vp,opening_whole_binding_partition=STATE['scope']['operative_binding_view'],
                    local_debt_lifecycle=life_pin,completed_binding_canonical_sha256=digest(life['completed_bindings']),
                    inherited_completed_prefix_sha256=digest(STATE['old_life']['completed_bindings']),
                    new_completed_bindings=deepcopy(STATE['rows']),completed_inputs=96,
                    successor_pending_bindings=2288,successor_pending_facets=555,
                    successor_active_contexts=5211,historical_context_count=5307,
                    new_whole_binding_closures=2,binding_completion_admission=STATE['request']['binding_completion_admission'])
    elif name=='current-role-map-v3.json':
        data['binding_completion_admission']=STATE['request']['binding_completion_admission']
    return save(name,data)
