"""Append the six-service and terminal-qualified publication views.

The 72 underlying executions and all v1/v2 files remain untouched. New Witt
calls are independently recorded by check_witt_service_v3.py, not inserted
retrospectively into the frozen trajectory experiment.
"""
from common_v1 import *
import copy

T=ROOT/'campaign-code/theory416/trajectory'

def save_t(name,obj):return put(str(T/name),obj)
def projection(previous,purpose):return dict(previous=pin(previous),arithmetic_unchanged=True,execution_repeated=False,purpose=purpose)

def main():
    cap=read('campaign-code/theory416/publication-engineering/opening-capture-advisory-v1.json')
    qualification_path='campaign-code/theory416/review-runtime/terminal-authority-qualification-v1.json'
    qualification=read(qualification_path);qpin=pin(qualification_path)
    assert qualification['mapping'].keys()=={'validated','invalid','useful-partial','bounded-no-path'}
    nr=read(D/'native-api-review-v2.json')
    for key,source in [('frozen_configuration','current_search'),('frozen_manual','current_manual')]:
        old=nr[key];new=cap[source]
        assert (old['bytes'],old['sha256'])==(new['bytes'],new['sha256']);checked(new);nr[key]=new
    nr['metadata_projection']=projection(D/'native-api-review-v2.json','Opening-capture addresses replace byte-identical local snapshots; actual18 callbacks and native receipts unchanged.')
    nr['terminal_authority_qualification']=qpin
    native=put('native-api-review-v3.json',nr)

    previous_eval=read(T/'evaluation-v2.json');previous_index=read(T/'canonical-trajectories-v2.json.gz')
    assert qualification['sealed_evaluation']==pin(T/'evaluation-v2.json') and qualification['sealed_canonical']==pin(T/'canonical-trajectories-v2.json.gz')
    suite=read(T/'frozen-suite-v1.json');cases={x['id']:x for x in suite['cases']}
    raw=[];trace_by={};old_traces={}
    for group in previous_index['records']:
        for previous in group['policy_companions']:
            checked(previous);trace=read(previous['path']);old_traces[(group['canonical_id'],trace['policy'])]=trace
            assert trace['terminal_class']==trace['state_after']['terminal_class']
            trace['authority_after']=qualification['mapping'][trace['terminal_class']]
            trace['terminal_authority_qualification']=qpin
            trace['manual_mathematical_promotion']=False
            trace['native_api_review']=native
            trace['metadata_projection']=dict(previous=previous,arithmetic_unchanged=True,execution_repeated=False,
                purpose='Terminal-specific authority display overrides the sealed generic label; exact action steps, state hashes, budgets, outputs and mathematical scope preserved.')
            path=T/'traces'/(trace['trajectory_id']+'-v3.json.gz')
            target=put(str(path),trace)
            row=dict(case=group['canonical_id'],policy=trace['policy'],family=group['family'],ancestry=group['ancestry'],trace=target)
            raw.append(row);trace_by[(row['case'],row['policy'])]=row
    assert len(raw)==72 and len({(r['case'],r['family'])for r in raw})==36
    families={r['family']for r in raw};executed={r['family']for r in raw if read(r['trace']['path'])['checker_calls']>0}
    index=dict(schema='Theory416CanonicalTrajectoryIndex-v1',records=raw,raw_records=72,canonical_records=36,canonical_typed_states=36,
        executed_families=len(executed),operational_families=6,coarse_ancestry_groups=3,training_effective_sample_size=0,
        companion_receipts_grouped=True,independent_sample_claim=False,automatic_promotions=0,
        family_quotient='Flattened trace index exposes both actual policy companions;36 typed cases and dependent producer families remain grouped, not72 independent samples.',
        previous_grouped_index=pin(T/'canonical-trajectories-v2.json.gz'),terminal_authority_qualification=qpin,native_api_review=native,
        action_steps=previous_index['action_steps'],metadata_projection=projection(T/'canonical-trajectories-v2.json.gz','Publication-schema projection of the same72 executed traces and36 typed states.'))
    canonical=save_t('canonical-trajectories-v3.json.gz',index)
    evaluation=copy.deepcopy(previous_eval);evaluation['canonical_trajectories']=canonical
    evaluation.update(training_performed=False,canonical_metadata_complete=True,canonical_mathematical_families=len(families),
        executed_mathematical_families=len(executed),native_api_review=native,terminal_authority_qualification=qpin,
        mathematics_changed=False,execution_repeated=False)
    total=0
    for policy,summary in evaluation['policy_results'].items():
        outcomes=[]
        for original in previous_eval['policy_results'][policy]['rows']:
            case=cases[original['case']];trace_ref=trace_by[(case['id'],policy)]['trace']
            trace=read(trace_ref['path'])
            assert trace['checker_calls']==original['checker_calls']and trace['terminal_class']==original['terminal_class']
            assert trace['primitive_costs']==original['primitive_costs'] and trace['action_steps']==original['action_steps']
            outcomes.append(dict(case=case['id'],case_class=case['kind'],family=case['family'],checker_budget=case['checker_budget'],
                checker_calls=trace['checker_calls'],terminal_class=trace['terminal_class'],primitive_costs=trace['primitive_costs'],trace=trace_ref,
                authority_after=trace['authority_after']))
        summary['outcomes']=outcomes;summary['actual_checker_calls']=sum(o['checker_calls']for o in outcomes)
        summary['allocated_checker_budget']=sum(o['checker_budget']for o in outcomes);total+=summary['actual_checker_calls']
    evaluation['actual_checker_calls']=total
    evaluation['leakage_audit'].update(companions_one_family=True,no_fitting=True,no_target_or_output_features_in_selection=True,independent_generalization_claim=False)
    evaluation['temporal_holdout']=dict(description=previous_eval['temporal_holdout'],unseen_research_claim=False)
    evaluation['whole_lineage_holdout']=dict(description=previous_eval['whole_lineage_holdout'],hidden_ancestry_complete_claim=False)
    evaluation['primitive_budget_limitation']='Equal checker allocation and measured primitive costs hold for the frozen five-service plus native experiment. Source calls, seven-rule transitions, constructor calls and quadrature attempts are distinct units. The sixth Witt service is checked separately and is not an added trajectory or independent holdout sample.'
    cfg=read(cap['current_search']['path'])
    evaluation['bounded_no_path']=dict(atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],
        visible_slice=pin(T/'frozen-suite-v1.json'),model=None,budget='Frozen per-case0,1,2 callback budgets and declared local recorder budget.',
        reopening=qualification['reopening'])
    evaluation['metadata_projection']=projection(T/'evaluation-v2.json','Exact publication outcome/index fields and independent terminal authority qualification;72 executions,36 states, checker counts and primitive arithmetic unchanged.')
    evaluation['sixth_service_excluded_from_frozen_experiment']=dict(service_id='t416-witt-fvr-finite-q1-checked-v3',separate_runtime_checks=pin(D/'witt-runtime-audit-v3.json'),extra_trajectory_count=0)
    e=save_t('evaluation-v3.json',evaluation)

    model=read(T/'model-card-v2.json');model.update(evaluation=e,trace_index=canonical,native_api_review=native,
        terminal_authority_qualification=qpin,executed_mathematical_families=len(executed),readiness_failure=evaluation['readiness_failure'])
    for key in ['temporal_holdout','whole_lineage_holdout','leakage_audit','primitive_budget_limitation']:model[key]=evaluation[key]
    model['metadata_projection']=projection(T/'model-card-v2.json','Publication-field projection with terminal authority and native v3 pins; model/training and experiment unchanged.')
    modelpin=save_t('model-card-v3.json',model)
    scope=read(T/'scope-qualification-v2.json');scope.update(evaluation=e,native_api_review=native,terminal_authority_qualification=qpin,
        independent_positive_mathematical_families_claim=False,
        current_receiver_scope='The frozen72 traces evaluate five detached services plus the two-rule native candidate. Sixth Witt service has separate fresh checked-instance execution; it adds no native rule, policy episode or generalization claim.')
    scope['metadata_projection']=projection(T/'scope-qualification-v2.json','Exact current native/trajectory role pins and separate sixth-service scope; arithmetic and frozen experiment unchanged.')
    scopepin=save_t('scope-qualification-v3.json',scope)
    pubqual=read(T/'publication-qualification-v2.json');pubqual.update(raw_evaluation=e,scope_qualification=scopepin,native_api_review=native,terminal_authority_qualification=qpin)
    pubqual['metadata_projection']=projection(T/'publication-qualification-v2.json','Terminal authority/role links; original evaluation/execution files remain unchanged.')
    pubqual['evaluation_and_traces_unchanged_interpretation']='Original v1/v2 execution and arithmetic remain byte-identical;v3 contains explicit metadata and authority-display corrections only.'
    pubpin=save_t('publication-qualification-v3.json',pubqual)

    review=read(D/'review-v2.json');review.update(frozen_configuration=cap['current_search'],frozen_manual=cap['current_manual'],
        reviewed_contracts=pin(D/'candidate-service-contract-proposals-v3.json'),proposed_service_registry=pin(D/'proposed-service-registry-v3.json'),
        new_services=6,proposed_service_count=276,total_services=276,separate_native_candidate=native,runtime_results=e,
        sixth_service_audit=pin(D/'witt-runtime-audit-v3.json'),terminal_authority_qualification=qpin,
        initial_independent_runtime_review=pin('campaign-code/theory416/review-runtime/advisory-review-v1.json'),
        final_role_map_independent_review_required=True)
    review['metadata_projection']=projection(D/'review-v2.json','Sixth separately checked service plus exact opening pins/proposed count; earlier service/native mathematics and trajectory execution unchanged.')
    review['parser_scope']+=' Sixth Witt service adds16 standalone calls (two valid, eight semantic hostiles,six parser hostiles),four actual backend calls and two copied-dependency refusals.'
    reviewpin=put('review-v3.json',review)

    contracts=read(D/'candidate-service-contract-proposals-v3.json');witt=contracts['services'][-1]
    new_evidence=[pin(D/'witt-runtime-audit-v3.json'),qpin,pin(D/'candidate-service-contract-proposals-v3.json'),e,native]
    recorddoc=read(D/'proposed-records-v2.json');record=recorddoc['records'][0]
    old_statement=record['statement']
    statement=old_statement.replace('Five strict detached candidates','Six strict detached candidates').replace('propose275 total','propose276 total')
    statement+=' The sixth guarded service executes the actual t-free q1 FVR module map on fresh mixed coefficients and valid operator words, retaining the selected source closure/chosen target-envelope and source-dependent initiality guards. The fixed72-trace experiment is unchanged; terminal-specific authority qualifications replace its generic display label.'
    for key in ['statement','changed_receiver_local_result']:record[key]=statement
    record['actual_receiver']='Six strict standalone request contracts plus the unchanged isolated two-rule full-history recorder/principal114 component. The earlier five-service/native policy experiment retains36 canonical states.'
    record['callable_services']=[s['id']for s in contracts['services']]
    record['callable_service_admission']='Six checked-instance candidates. The first five received independent review; the sixth and exact final role map require fresh review and root admission.'
    record['guards']+=witt['guards'];record['evidence']+=new_evidence
    record['separate_native_candidate']=native;record['terminal_authority_qualification']=qpin
    record['witt_source_authority']=dict(producer=pin('campaign-code/theory416/witt-execution/advisory-v1.json'),source_implementation_credit_here=0,native_composable=False)
    record['remaining_operand']+=' Witt: dt and polynomial multiplication, full differential/comparison complex, seven negative cotangent classes, filtered PD/Nygaard, actual integral AS3 comparison and solid inverse limits remain.'
    record['next_exact_test']+=' Preserve the separately checked Witt q1 receiver while pursuing its exact full-complex/integral/solid missing producers; do not infer them from FVR closure.'
    recorddoc['metadata_projection']=projection(D/'proposed-records-v2.json','Sixth service and source/terminal scope added; no predecessor result or actual trajectory rewritten.')
    recordpin=put('proposed-records-v3.json',recorddoc)

    coverage_paths={}
    for stem in ['runtime-literal-coverage','literal-variant-passes','source-consumer-passes','discovery-consumer-passes']:
        obj=read(D/(stem+'-v2.json'))
        for row in obj['rows']:
            row['evidence']+=new_evidence
            row['terminal_authority_qualification']=qpin
            facet=row.get('facet_id')
            if facet in ['t370-exact-source-action-integral-hostiles','t403-discussion-source-execution-and-retrieval']:
                field='changed_receiver_attempt'if'changed_receiver_attempt'in row else'receiver_local_attempt'
                row[field]+=' A sixth standalone service now actually executes the original finite t-free q1 Witt ring-map FVR action on changed mixed coefficients; full differential/derived/solid comparisons remain separate.'
            if row.get('discovery_id')=='t405-explicit-residual-contract-version-lifecycle':
                row['receiver_local_statement']+=' The sixth Witt contract preserves the previous270+5 rows exactly and retains an explicit source-dependent finite-q1 authority boundary.'
        obj['metadata_projection']=projection(D/(stem+'-v2.json'),'New sixth-service evidence and terminal-authority scope; all complete original predicates and pending parents retained.')
        coverage_paths[stem]=put(stem+'-v3.json',obj)
    handoff=read(D/'consumer-handoff-v2.json');handoff['proposed_records']=recordpin
    handoff['evidence']=[coverage_paths.get(Path(x['path']).name.replace('-v2.json',''),x)for x in handoff['evidence']]
    handoff['evidence']+=new_evidence;handoff['next_exact_test']=record['next_exact_test']
    handoff['metadata_projection']=projection(D/'consumer-handoff-v2.json','Sixth-service receiver evidence appended;23bindings,10variants,4source and8discovery consumers unchanged.')
    handoffpin=put('consumer-handoff-v3.json',handoff)
    effort=read(D/'effort-v1.json');effort['previous_effort']=pin(D/'effort-v1.json');effort['actual_total']=64
    effort['rows']+= [dict(task='Sixth strict Witt contract, fresh changed/hostile backend execution and publication-schema validation',total_units=8,protected_source_to_execution_units=0)]
    effort['followup_source_implementation_credit']=0;effort['Witt_producer_22_source_units_not_counted_here']=True
    effort['actual_protected']=18;effort['administrative_serialization_units']=0
    effortpin=put('effort-v3.json',effort)
    roles=dict(runtime=reviewpin,reviewed_contracts=pin(D/'candidate-service-contract-proposals-v3.json'),native=native,
        evaluation=e,qualification=pubpin,scope=scopepin,model_card=modelpin,canonical=canonical)
    advisory=read(D/'advisory-packet-v2.json');advisory.update(roles=roles,proposed_records=recordpin,consumer_handoff=handoffpin,
        effort=effortpin,scope=statement,remaining=record['remaining_operand'],new_services=6,proposed_service_count=276,
        terminal_authority_qualification=qpin,final_role_map_independent_review_required=True)
    advisory['metadata_projection']=projection(D/'advisory-packet-v2.json','Final six-service advisory with exact publication roles; root alone admits.')
    advisorypin=put('advisory-packet-v3.json',advisory)
    mapping=read(D/'publication-role-map-v2.json');mapping.update(roles=roles,advisory=advisorypin,consumer_handoff=handoffpin,operative_proposed_records=recordpin)
    mapping['metadata_projection']=projection(D/'publication-role-map-v2.json','Explicit final v3 roles for independent review and root adoption.')
    mapping['validation']=dict(status='PASS-SELF-TESTED; final exact-role independent review and root adoption pending')
    put('publication-role-map-v3.json',mapping)
    put('publication-projection-provenance-v3.json',dict(schema='Theory416RuntimePublicationProjection-v1',status='PASS',automatic_promotions=0,
        prior_seal=pin(D/'seal-v1.json'),opening_capture=pin('campaign-code/theory416/publication-engineering/opening-capture-advisory-v1.json'),
        terminal_authority_qualification=qpin,actual_execution_repeated=False,new_Witt_execution=pin(D/'witt-runtime-audit-v3.json'),
        native_callbacks=18,raw_policy_traces=72,canonical_policy_cases=36,actual_policy_checker_calls=total,
        exact_initial_five_services_retained=True,proposed_total_services=276,new_native_rules_added_this_followup=0,
        new_native_interfaces_added_this_followup=0,new_training_samples=0,root_admission_performed=False))
    print('Projected six-service runtime and72 terminal-qualified traces into finalv3 roles; native18, policy',total,'callbacks unchanged')

if __name__=='__main__':main()
