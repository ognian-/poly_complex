#!/usr/bin/env python3
"""Fresh independent Theory383 input and published-artifact review.

No authoritative writes, promotion, mathematical service invocation or historical
replay. The predecessor and current adopted role maps govern version selection.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import serializer_audit_v1 as a

D=a.D
_literal_pin=a.literal_pin

def historical_literal_pin(path,prefix_bytes=None):
    if path=='research-frontier-current.json':
        import subprocess
        capture=json.loads((a.ROOT/D/'continuity-prep/predecessor-capture-v1.json').read_bytes())
        raw=subprocess.run(['git','show',capture['repository_commit']+':'+path],cwd=a.ROOT,check=True,stdout=subprocess.PIPE).stdout
        return dict(path=path,bytes=len(raw),sha256=a.sha256(raw).hexdigest())
    return _literal_pin(path,prefix_bytes)

a.literal_pin=historical_literal_pin

def role(name,previous=False):
    return a.read(f'campaign-code/theory{382 if previous else 383}/root/input-versions-v1.json')['inputs'][name]['path']

def resolve(ref,cache):
    path=ref.get('manifest',ref)['path']
    if path not in cache:cache[path]=a.read(path)
    value=cache[path]
    for token in ref.get('json_pointer','').split('/')[1:]:
        token=token.replace('~1','/').replace('~0','~')
        value=value[int(token)] if isinstance(value,list) else value[token]
    return value

def qualifications(report):
    records=a.read(role('selected_records'))['records']; byid={r['id']:r for r in records}
    expected={}
    for lane in ['geometry','integral','analytic','prismatic']:
        path=D+'review-'+lane+'/review-v1.json'
        for q in a.read(path)['records']:
            rid=q.get('id',q.get('record_id'))
            gs=[q['qualification']] if lane=='geometry' else [q['mandatory_qualification']] if lane in ['integral','analytic'] else [q['required_qualification'],*q['guards']]
            if lane=='analytic':gs+=q['guards'] if isinstance(q['guards'],list) else [q['guards']]
            expected[rid]=(path,gs)
        report.pins(a.read(path),path)
    report.check('four_fresh_reviews_cover_all28_exactly',set(expected)==set(byid) and len(byid)==28)
    report.check('every_mandatory_review_qualification_is_retained',all(set(gs)<=set(byid[rid]['guards']) for rid,(_,gs) in expected.items()))
    report.check('every_selected_record_pins_its_review_and_root_decision',all(a.pin(p) in byid[rid]['evidence'] and byid[rid]['root_mathematical_adjudication']==a.pin(D+'root/mathematical-adjudication-v1.md') for rid,(p,_) in expected.items()))
    dec=a.read(D+'root/scoped-math-admission-v1.json')
    report.check('explicit_root_decision_covers_all28_no_auto_or_whole_closure',dec['root_adjudicated'] and dec['adjudicated_by']=='root' and dec['automatic_promotions']==dec['new_whole_binding_closures']==0 and set(dec['record_decisions'])==set(byid))
    revision=a.read(D+'root/publication-qualification-revision-v1.json')
    old_selected=json.loads((a.ROOT/revision['previous_selected']['path']).read_bytes())['records']
    changed=[(x,y) for x,y in zip(old_selected,records) if x!=y]
    report.check('finite_adapter_statement_revision_preserves_original_guarded_evidence',revision['root_adjudicated'] and revision['adjudicated_by']=='root' and revision['automatic_promotions']==0 and len(changed)==1 and changed[0][0]['id']==revision['record_id'] and {k for k in changed[0][0].keys()|changed[0][1].keys() if changed[0][0].get(k)!=changed[0][1].get(k)}=={'statement','evidence'} and changed[0][0]['statement']==revision['old_statement'] and changed[0][1]['statement']==revision['new_statement'] and changed[0][1]['evidence'][:-1]==changed[0][0]['evidence'] and changed[0][1]['evidence'][-1]==a.pin(D+'root/publication-qualification-revision-v1.json'))
    report.pins(revision,'explicit_statement_revision')
    report.check('each_root_decision_exact_selected_statement_authority_service_and_guard',all(
        q['authority']==byid[rid]['authority_class'] and q['callable_services']==byid[rid]['callable_services'] and set(q['qualifications'])<=set(byid[rid]['guards']) and (not q.get('statement') or q['statement']==byid[rid]['statement'] or (rid==revision['record_id'] and byid[rid]['statement']==revision['new_statement'])) and (not q.get('remaining_operand') or q['remaining_operand']==byid[rid]['remaining_operand']) for rid,q in dec['record_decisions'].items()))
    coverage=a.read(D+'root/complete-receiver-coverage-v1.json')['rows']; pairs={(r['commitment_id'],r['facet_id']):r for r in coverage}
    history=a.read(D+'review-integral/later-history-analytic-recheck-v1.json')
    changed=[pairs[q['commitment_id'],q['facet_id']] for q in history['affected_bindings']]
    report.check('all70_analytic_bindings_reopened_after_new_history_producer',len(changed)==70 and all(r['current_residual']==history['refined_remaining_operand'] and r['root_postchange_receiver_application']==history['new_constructed_local_operand'] for r in changed))
    coverage_doc=a.read(D+'root/complete-receiver-coverage-v2.json')
    old_coverage=json.loads((a.ROOT/D/'root/complete-receiver-coverage-v1.json').read_bytes())
    changed_coverage=[(i,x,y) for i,(x,y) in enumerate(zip(old_coverage['rows'],coverage_doc['rows'])) if x!=y]
    report.check('exact21_prismatic_residuals_updated_append_only',len(changed_coverage)==21 and [i for i,_,_ in changed_coverage]==coverage_doc['publication_qualification']['changed_rows'] and all(x['shared_mathematical_family']=='new-unspecialized-CM-source-limit-guard' and y['superseded_current_residual']==x['current_residual'] and {k for k in x.keys()|y.keys() if x.get(k)!=y.get(k)}=={'current_residual','superseded_current_residual','supplemental_receiver_evidence'} and y['supplemental_receiver_evidence'][:-1]==x['supplemental_receiver_evidence'] and 'completed source-dependent written inputs' in y['current_residual'] and 'R1lim' in y['current_residual'] for _,x,y in changed_coverage))
    finite=a.pin(D+'review-prismatic/review.md')
    touched=[r for r in coverage if r['facet_id'] in {'t369-nonsplit-finite-filtered-minor-specialization','t371-finite-DVR-to-actual-prismatic-tower'}]
    report.check('finite_prismatic_adapter_accepted_in_cross_line_coverage',bool(touched) and all(finite in r['supplemental_receiver_evidence'] and 'R1lim' in r['root_supplemental_next_action'] for r in touched))
    lean=a.read(D+'root/lean/receipt-v1.json')
    report.check('Lean_authority_is_selective_algebra_not_native_geometric',lean['returncode']==0 and not lean['native_decide'] and not lean['sorry'] and lean['automatic_promotions']==0 and lean['authority']=='kernel-checked algebraic semantics only' and len(lean['scope_guards'])==3)
    source376=byid['t383-projective-EML-arithmetic-and-actual376-branches']
    report.check('source376_full_instruction_table_validation_remains_pending','seven-rule' in source376['remaining_operand'] and any('membership' in g for g in source376['guards']))
    report.pins(dec,'root_decision');report.pins(lean,'selective_Lean')

def input_checks(report):
    versions=a.read(D+'root/input-versions-v1.json')
    names={'selected_records','residual_decisions','residual_handoff','reviewed_mathematics','local_debt_lifecycle','record_assembly','successor_portfolio'}
    report.check('adopted_version_map_exact_seven_root_roles',versions['root_adjudicated'] and versions['automatic_promotions']==0 and set(versions['inputs'])==names)
    report.pins(versions,'adopted_version_map')
    previous=a.read('campaign-code/theory382/root/input-versions-v1.json');report.pins(previous,'actual_predecessor_versions')
    report.check('actual382_lifecycle_v2_and_assembly_v3_used',role('local_debt_lifecycle',True).endswith('-v2.json') and role('record_assembly',True).endswith('-v3.json'))
    records=a.read(role('selected_records'))['records'];ids={r['id'] for r in records}
    contract=a.read(D+'root/publication-contract-v1.json')
    report.check('root_contract_28records_28coords_9works_14services',contract==dict(automatic_promotions=0,coordinate_count=28,first_work_number=41986,new_checked_services=14,new_native_interfaces=0,new_native_rules=0,record_count=28,root_adjudicated=True,work_count=9))
    report.check('selected_records_guarded_scoped_authority',len(ids)==len(records)==28 and all(r['root_adjudicated'] and not r['root_adjudication_required'] and not r['full_parent_closed'] and not r['semantic_executable'] and r['native_ports']==r['automatic_promotions']==0 and r['record_kind']=='scoped-result' and r['original_completion_tests_pending'] for r in records))
    inv=a.read(D+'continuity-prep/generated/operative-inventory-v1.json')['incidences'];wanted={(r['commitment_id'],r['facet_id']) for r in inv if r['operative_assignment_required']}
    cover=a.read(D+'root/complete-receiver-coverage-v1.json');rows=cover['rows']
    report.check('complete63_557_2298_46_coverage',len(rows)==len(wanted)==cover['bindings']==2298 and {(r['commitment_id'],r['facet_id']) for r in rows}==wanted and len({f for _,f in wanted})==cover['facets']==557 and len({c for c,_ in wanted})==cover['parents']==63 and cover['source_actions']==46)
    report.check('every_binding_has_review_guard_residual',all(r['root_adjudicated'] and not r['facet_closed'] and not r['broader_parent_closed'] and r['literal_original_and_all_current_contexts_retained'] and r['review_qualifications'] and r['current_residual'] and r['automatic_promotions']==0 and not r['independent_experiment_per_binding'] for r in rows))
    cache={}
    report.check('all_binding_review_pointers_resolve',all(resolve(q,cache) is not None for r in rows for q in r['review_qualifications']))
    draft=a.read(D+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz')['rows'];by={(r['commitment_id'],r['facet_id']):r for r in draft}
    keep=('all_context_indices','context_index_document','inventory_index','inventory_ref','lane','primary_binding_pass','primary_facet_pass','shared_mathematical_family')
    report.check('all_primary_binding_context_evidence_preserved',all(all(r[k]==by[r['commitment_id'],r['facet_id']][k] for k in keep) for r in rows))
    literal=a.read(D+'continuity-prep/generated/all-literal-source-actions-v1.json')['source_actions'];src=a.read(D+'continuity-integration/source-action-coverage-draft-v1.json')['rows']
    report.check('all46_exact_literal_source_actions_have_actual_probes',len(src)==len(literal)==46 and {r['inventory_ordinal'] for r in src}==set(range(46)) and all(resolve(r['exact_action_and_probe'],cache).get('literal_action',resolve(r['exact_action_and_probe'],cache).get('literal_source_action'))==dict(literal[r['inventory_ordinal']],inventory_ordinal=r['inventory_ordinal']) for r in src))
    source_reviews=[a.read(D+'review-geometry/source-review-v1.json')['actions'],a.read(D+'review-analytic/source-action-review-v1.json')['actions'],a.read(D+'review-integral/source-action-review-v1.json')['source_actions']]
    action_reviews=[x for lane in source_reviews for x in lane]
    report.check('three_fresh_source_reviews_cover_all46_exact_ordinals',len(action_reviews)==46 and {x['inventory_ordinal'] for x in action_reviews}==set(range(46)) and all(x['commitment_id']==literal[x['inventory_ordinal']]['commitment_id'] and x['automatic_promotions']==0 for x in action_reviews))
    oldlife=a.read(role('local_debt_lifecycle',True));life=a.read(role('local_debt_lifecycle'))
    report.check('86_whole_inputs_and143_prior_partial_clauses_retained_exactly',life['completed_bindings']==oldlife['completed_bindings'] and len(life['completed_bindings'])==86 and len(oldlife['partial_completed_clauses'])==143 and life['partial_completed_clauses'][:143]==oldlife['partial_completed_clauses'] and len(life['partial_completed_clauses'])==171 and life['new_exact_local_discharges']==0 and life['new_completed_scoped_clauses']==28 and life['parent_lifecycle']==a.pin(role('local_debt_lifecycle',True)))
    asm=a.read(role('record_assembly'));groups=asm['work_groups']
    report.check('works41986_through41994_partition_all28',len(groups)==9 and sorted(g['number'] for g in groups)==list(range(41986,41995)) and sorted(r for g in groups for r in g['record_ids'])==sorted(ids))
    families=asm['families']
    report.check('28_clauses_have25_conservative_families',set(families)==ids and len(set(families.values()))==25)
    paired=[['t383-integral-CM-Ainf-window-and-twisted-Nygaard-divisors','t383-CM-Nygaard-nonzero-ordinary-source-limit'],['t383-integral-binomial-bar-degree3-and-DGA-guard','t383-binomial-to-actual-X3-integral-DGA-map'],['t383-analytic-original-u2-Stieltjes-central-Mellin-density','t383-analytic-independent-original-Stein-producer-countable-ID']]
    report.check('correlated_companion_clauses_are_not_independent_families',all(families[x]==families[y] for x,y in paired))
    coords=a.read(D+'root/coordinate-specs-v1.json')['coordinates']
    report.check('28_unique_coordinates_cover_exact_selected',len(coords)==len({r[0] for r in coords})==28 and {r[1] for r in coords}==ids)
    registry=a.read('atlas-deltas/theory383/checked-source-services-v1.json')['services'];old=a.read('atlas-deltas/theory382/checked-source-services-v1.json')['services']
    report.check('55_services_preserve_exact41_predecessor_prefix',len(registry)==len({r['id'] for r in registry})==55 and len(old)==41 and registry[:41]==old)
    report.check('all14_new_services_link_to_scoped_clauses',{r['id'] for r in registry[41:]}=={a.ref_id(s) for r in records for s in r['callable_services']})
    for r in registry:report.pins(r,'service/'+r['id'])
    runtime=a.read(D+'review-runtime/review-v1.json')
    report.check('fresh_runtime160_calls_14_services_no_old_replay',runtime['status']=='PASS' and runtime['actual_public_invocations']==160 and runtime['all_services_discovered']==55 and runtime['new_services_tested']==14 and runtime['inherited_service_records_unchanged']==41 and runtime['inherited_service_replays']==runtime['automatic_promotions']==0)
    ev=a.read(D+'review-runtime/trajectory/evaluation-v1.json');ps=ev['policy_results']
    report.check('trajectory_equal_checker_budgets_hostile_abstention_useful_partials',ev['status']=='PASS' and len(ps)>=2 and len({p['checker_budget_per_question'] for p in ps.values()})==1 and all(p['checker_calls']>0 and p['hostile_abstentions']>0 and p['useful_partials']==4 for p in ps.values()))
    report.check('trajectory_holdouts_unscored_no_training_or_gain',not ev['training_performed'] and not ev['learned_model_used'] and not ev['ranking_gain_claimed'] and not ev['reinforcement_readiness'] and ev['training_effective_sample_size']==0 and ev['temporal_holdout']['status']==ev['whole_lineage_holdout']['status']=='UNSCORED' and ev['bounded_no_path']['reopen_on'])
    report.check('nested_child_partial_status_is_explicit', 'outer status checked' in ev['useful_partial_constructions']['transport'])
    epath=D+'root/paper-execution-effort-reconciliation-v1.json';eff=a.read(epath)
    total=sum(Fraction(str(r['substantive_units'])) for r in eff['rows']);protected=sum(Fraction(str(r['protected_paper_implementation_units'])) for r in eff['rows'])
    report.check('at_least25_percent_substantive_paper_implementation',eff['status']=='PASS' and total==Fraction(str(eff['total_substantive_units'])) and protected==Fraction(str(eff['protected_implementation_units'])) and total>0 and protected/total==Fraction(eff['protected_fraction'])>=Fraction(1,4) and all(0<=Fraction(str(r['protected_paper_implementation_units']))<=Fraction(str(r['substantive_units'])) for r in eff['rows']))
    report.check('root_source_input_names_current_effort_receipt',asm['source_context']['paper_execution_effort_receipt']==epath and a.pin(epath)['bytes']>0)
    excluded=' '.join(eff['excluded_credit']).lower()
    report.check('retrieval_administration_publication_unchanged_replay_no_credit',all(s in excluded for s in ['retrieval','administrative','publication','unchanged replay']))
    report.check('four_benchmark_clients15_open_gates',set(asm['halo']['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'} and asm['halo']['hard_gates']==15 and asm['halo']['hard_gates_closed']==0)
    blind=a.read(D+'blind/advisory-v1.json');rootblind=a.read(D+'blind/root-adjudication-v1.json')
    report.check('fresh_blind_packet_frozen_before_literature', {r['client_id'] for r in blind['decisions']}==set(asm['halo']['clients']) and blind['automatic_promotions']==blind['hard_discharges']==0 and blind['hard_gates_open']==15 and not blind['literature_exposure'] and not blind['conditioned_exposure'] and rootblind['literature_exposure_authorized_after_frozen_packet'] and rootblind['packet']==a.pin(D+'blind/advisory-v1.json') and rootblind['seal']==a.pin(D+'blind/complete-seal-v1.json') and rootblind['scientific_seal']==a.pin(D+'blind/seal-v1.json'))
    for path in [*map(role,names),D+'root/complete-receiver-coverage-v1.json',D+'review-runtime/review-v1.json',D+'review-runtime/trajectory/evaluation-v1.json',epath,'theory383-baseline.json',D+'continuity-prep/predecessor-capture-v1.json']:report.pins(a.read(path),path)


def successor_checks(report,published=False):
    portfolio=a.read(role('successor_portfolio'));tests=portfolio['tests'];old=a.read(role('successor_portfolio',True))['tests'];selected=a.read(role('selected_records'))['records'];ids={r['id'] for r in selected}
    report.check('successor33_tests_consume28_clauses_and_carry_all28_prior_tests',len(tests)==33 and {rid for t in tests for rid in t['consumes_record_ids']}==ids and len(old)==28 and {rid for t in tests for rid in t['predecessor_test_ids']}=={t['id'] for t in old})
    report.check('successor_root_exact_selected_residual_inputs',portfolio['root_adjudicated'] and portfolio['adjudicated_by']=='root' and portfolio['automatic_promotions']==0 and portfolio['current_admitted_records']==a.pin(role('selected_records')) and portfolio['current_residual_decisions']==a.pin(role('residual_decisions')))
    report.check('successor_guarded_unexecuted_attempts_preserve_all_obligations',portfolio['all_other_literal_obligations_remain_mandatory'] and portfolio['sequencing_is_not_scope_reduction'] and portfolio['whole_binding_closures']==0 and portfolio['new_facet_ids']==portfolio['new_parent_ids']==[] and all(t['status']=='advisory-next-attempt-not-executed' and t['automatic_promotions']==0 and t['broader_parents_remain_open'] and t['completed_clauses_are_inputs'] and t['review_qualifications_override_unqualified_primary_or_draft_wording'] and t['experiment'] and t['hostile_controls'] and t['missing_producer_and_reopening_trigger'] for t in tests))
    cache={}
    report.check('all_successor_clause_pointers_resolve_exact_ids',all({resolve(q,cache)['id'] for q in t['original_selected_clause_refs']}==set(t['consumes_record_ids']) and all(q['manifest']==a.pin(role('selected_records')) for q in t['original_selected_clause_refs']) for t in tests))
    report.check('all_predecessor_test_pointers_resolve_exact_ids',all([resolve(q,cache)['id'] for q in t['predecessor_tests']]==t['predecessor_test_ids'] and all(q['manifest']==a.pin(role('successor_portfolio',True)) for q in t['predecessor_tests']) for t in tests))
    assignment=a.read(portfolio['whole_view_assignments']['path']);inventory=a.read(assignment['inventory']['path'])['incidences'];assigned=[(p['commitment_id'],i) for p in assignment['parent_assignments'] for i in p['complete_operative_incidence_indices']];wanted={(r['commitment_id'],i) for i,r in enumerate(inventory) if r['operative_assignment_required']}
    report.check('successor_assigns_every2298_binding_and63_parents',len(assigned)==len(set(assigned))==len(wanted)==2298 and set(assigned)==wanted and len(assignment['parent_assignments'])==63 and all(p['every_operative_binding_requires_substantive_receiver_pass'] and p['no_contextual_test_drops_the_literal_question'] and p['context_is_not_a_binding_application'] for p in assignment['parent_assignments']))
    report.check('successor_assigns_all46_literal_source_actions',len(assignment['source_action_assignments'])==46 and {x['inventory_ordinal'] for x in assignment['source_action_assignments']}==set(range(46)) and all(x['source_hypotheses_and_exact_literal_action_remain_mandatory'] for x in assignment['source_action_assignments']))
    report.pins(portfolio,'successor_portfolio');report.pins(assignment,'successor_assignment')
    if published:
        nxt=a.read('planning/after-theory383/scope-v1.json')
        report.check('published_successor_pins_current_map_and_portfolio',nxt['theory383_root_input_versions']==a.pin(D+'root/input-versions-v1.json') and nxt['root_theory383_successor_test_portfolio']==a.pin(role('successor_portfolio')))
        report.check('campaign383_preserves_five_campaign_active_goal',not nxt['goal_complete'] and not nxt['goal_scope_achieved'] and nxt['multi_campaign_goal_status']=='active-through-Theory385' and not a.read('theory383-goal-v1.json')['complete_enclosing_goal_on_this_campaign'])


def publication_extra(report):
    cfg=a.read('theory383-search-current-v1.json');pub=a.read('theory383-scoped-math-publication-v1.json')
    report.check('published_configuration_and_report_pin_actual_root_versions',cfg['root_input_versions']==pub['root_input_versions']==a.pin(D+'root/input-versions-v1.json'))
    dec=D+'root/scoped-math-admission-v1.json';pa=a.read(D+'root/scoped-math-publication-admission-v1.json')
    report.check('publication_admission_retains_original_mathematical_decision',pa['root_decision']==a.pin(dec) and a.read(role('reviewed_mathematics'))['root_decision']==a.pin(dec))
    source=a.read('theory383-source-context-manifest-v1.json');asm=a.read(role('record_assembly'))
    report.check('published_source_context_exact_root_values',all(source[k]==v for k,v in asm['source_context'].items()))
    report.check('published_source_context_pins_exact_effort_receipt',source['paper_execution_effort_evidence']==a.pin(source['paper_execution_effort_receipt']))
    report.check('source_mirror_readonly_and_prospective_feedback',source['mirrors_read_only'] and source['after_feedback_retained'] and source['automatic_promotions']==0 and source['phase_evidence'] and source['source_before_constructor_qualification'])
    manual=(a.ROOT/'theory383-search-manual-v1.md').read_text()
    report.check('manual_documents_nested_partial_boundary',all(s in manual for s in ['attempt-budget-stop','partial-no-certified-descent','partial-tail-unresolved']))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--stage',choices=['inputs','published'],default='inputs');parser.add_argument('--output');args=parser.parse_args()
    report=a.Audit()
    for name,fn in [('qualifications',qualifications),('inputs',input_checks),('successor',lambda r:successor_checks(r,args.stage=='published'))]:report.section(name,lambda f=fn:f(report))
    if args.stage=='published':
        for name,fn in [('publication',a.publication_checks),('deltas',a.delta_checks),('services',a.service_and_manifest_checks),('continuity',a.continuity_checks),('publication_extra',publication_extra)]:report.section(name,lambda f=fn:f(report))
    status='PASS' if report.checks and all(report.checks.values()) and not report.errors else 'FAIL'
    output=(a.OUT/(args.output or ('input-review-v1.json' if args.stage=='inputs' else 'published-audit-v1.json'))).resolve()
    assert output.is_relative_to(a.OUT)
    result=dict(schema='Theory383IndependentPublicationReview-v1',status=status,stage=args.stage,automatic_promotions=0,authoritative_files_mutated=False,mathematical_admission=False,mathematical_services_replayed=0,checks=report.checks,errors=report.errors,verified_unique_pins=len(report.seen),code=[a.literal_pin(str(Path(__file__).relative_to(a.ROOT))),a.literal_pin(str(Path(a.__file__).relative_to(a.ROOT)))],boundary='Independent publication integrity, receiver guards, conserved commitments and evidence review. No new mathematical promotion; official closure remains root responsibility.')
    output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=status,checks=len(report.checks),failed=[k for k,v in report.checks.items() if not v],errors=report.errors,unique_pins=len(report.seen),receipt=str(output.relative_to(a.ROOT))),indent=2))
    return 0 if status=='PASS' else 1
if __name__=='__main__':raise SystemExit(main())
