"""Frozen, evaluation-only typed symbolic orders with exact local checker gates."""
from support_v1 import *
from fractions import Fraction as F

def H(value):return sha256(core.canonical(value)).hexdigest()

def freeze():
    contracts=read('candidate-service-contract-proposals-v1.json')['services']
    names=['k3-full40','actual-af','shared-machine','original-pham'];tokens=['rho18','AF','machine','Pham']
    current=read('proposed-service-registry-v1.json')['services'];cfg=json.loads((R/CFG).read_bytes());cases=[];masks={}
    partials=[
      'Full40 equations require the supplied geometric marking; original Betti recognition and integral generation remain missing.',
      'Exact finite full AF resolvent does not identify the original scalar cylinder clock, infinite state/core or F2 action.',
      'The fixed shared arithmetic DAG executes in source FiniteMachine; original seven-rule recorder, force and physical clock remain missing.',
      'Certified original Pham period retains an unresolved rational4x16 Betti correspondence, algebraic kernel and saturation.']
    for ix,(row,family,token,residual)in enumerate(zip(contracts,names,tokens,partials)):
        q=json.loads(core.read_pin(row['changed_example']))
        if ix==0:
            q['coordinates']=['0']*134;q['coordinates'][0]='17/31';q['coordinates'][22]='-29/37';q['coordinates'][37]='5/41'
            for i in range(4):q['coordinates'][118+5*i]='-7/43'
        elif ix==1:q.update(depth=3,rates=['2/7','19/11','113/13'],s='17/23')
        elif ix==2:q.update(x=[3,2,3],y=[1,3,2])
        else:q['coefficients']=[(-1)**i*(i+1)for i in range(16)]
        held=save('trajectory/inputs/'+family+'-heldout.json',q)
        need(held['sha256']not in {row[k+'_example']['sha256']for k in ('positive','changed','hostile')},'New holdout bytes')
        masks[family]=[r['id']for r in current if token.casefold()in core.canonical(r).decode().casefold()or r['input_schema']==row['input_schema']]
        for kind in ('positive','changed','heldout','hostile','partial','temporal','whole-lineage','zero-budget'):
            inp=held if kind in ('heldout','temporal','whole-lineage')else row[(kind if kind in ('positive','changed','hostile')else'positive')+'_example']
            cases.append(dict(id=family+'-'+kind,case_class=kind,family=family,lineage_token=token,input=inp,source_schema=row['input_schema'],target=residual if kind=='partial'else row['output_schema'],checker_budget=0 if kind=='zero-budget'else 1,visibility=kind if kind in ('temporal','whole-lineage')else'all',partial_residual=residual if kind=='partial'else None))
    for client in ('classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'):
        cases.append(dict(id='benchmark-'+client,case_class='benchmark-sentinel',family=client,lineage_token=client,input=None,source_schema='UnsuppliedNativeBenchmarkReceiver-'+client,target='Complete native '+client+' benchmark',checker_budget=1,visibility='all',partial_residual=None))
    save('trajectory/frozen-suite-v1.json',dict(schema='Theory404TypedTrajectorySuite-v1',cases=cases,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),proposed_registry=pin(D/'proposed-service-registry-v1.json'),predecessor_registry=cfg['checked_source_services']['manifest'],configuration=pin(CFG),manual=pin(MANUAL),atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'],benchmark=pin('benchmark-clients/manifest.json'),environment=pin(__file__),core=pin('apoly/checked_source_service.py'),strict_parser=pin('apoly/checked_source_service_qualified.py'),policies=['typed-forward','typed-reverse'],masked_whole_lineage_service_ids=masks,mask_scope='All contract rows containing the declared lineage token, plus every exact matching input schema, are masked. Hidden ancestry outside declared contract fields is not inferred.',before_execution=True,blind=False,exposure='Conditioned review, contracts and examples known. Heldout changed input bytes are frozen before evaluation. No fitting and no claim of unseen research discovery.',automatic_promotions=0))
    print('FROZEN',len(cases),'typed states',flush=True)

def run():
    f=read('trajectory/frozen-suite-v1.json')
    for k in ('contracts','proposed_registry','predecessor_registry','configuration','manual','atlas','grammar','coordinates','benchmark','environment','core','strict_parser'):core.read_pin(f[k])
    current=json.loads(core.read_pin(f['proposed_registry']))['services'];old=json.loads(core.read_pin(f['predecessor_registry']))['services'];traces=[];policies={};executed=set()
    for policy in f['policies']:
        outcomes=[]
        for c in f['cases']:
            available=old if c['visibility']=='temporal'else[r for r in current if r['id']not in f['masked_whole_lineage_service_ids'][c['family']]]if c['visibility']=='whole-lineage'else current
            eligible=[r for r in available if r['input_schema']==c['source_schema']]
            if policy=='typed-reverse':eligible=list(reversed(eligible))
            calls=0;result=None;selected=None
            state=dict(source_sort=c['source_schema'],target=c['target'],input=c['input'],visible_action_contract_hashes=[H(r)for r in available],remaining_checker_budget=c['checker_budget'],retained_residual=c['partial_residual'],atlas=f['atlas'],grammar=f['grammar'],native_realization_debt='Separately callable checked-instance actions only; no Source port.')
            if not eligible or not c['checker_budget']:
                terminal='bounded-no-path';reason='No exact matching action in frozen visible slice or no allocated checker budget.'
            else:
                row=eligible[0];selected=row['id'];calls=1;result,code=core.execute(row,qualified.strict_input(core.read_pin(c['input'])));executed.add(c['family'])
                if result['status']=='guard-rejected':terminal='invalid';reason='Exact receiver guard rejected hostile input.'
                elif result['status']in ('checked','checked-partial'):
                    terminal='useful-partial'if c['partial_residual']or result['status']=='checked-partial'else'validated';reason=c['partial_residual']or'Exact declared finite checked-instance output only.'
                else:raise ValueError(str(result))
            need(c['case_class']!='hostile'or terminal=='invalid','Hostile abstention failed')
            after=dict(state,remaining_checker_budget=c['checker_budget']-calls,result_sha256=H(result),terminal_class=terminal)
            proposal=dict(op='checked-service-call',service=selected,input=c['input'])if selected else dict(op='abstain')
            trace=dict(schema='AtlasTrajectory-v1',campaign=404,trajectory_id=policy+':'+c['id'],frozen_commit='a422971a8a9454d7eb0282a2e448d67731021dd6',origin_class='conditioned-symbolic-runtime-evaluation',atlas=f['atlas'],grammar=f['grammar'],coordinates=f['coordinates'],benchmark=f['benchmark'],environment=f['environment'],source_interface=c['source_schema'],target_interface=c['target'],initially_visible_action_contract_hashes=state['visible_action_contract_hashes'],construction_ast=proposal,dependency_partial_order=[],state_before=state,state_before_sha256=H(state),actions=[]if selected is None else[dict(action=selected,checker_request=c['input'],checker_result=result)],state_after=after,state_after_sha256=H(after),checker_calls=calls,terminal_class=terminal,reason=reason,authority_before='candidate checked-instance proposal',authority_after='advisory exact runtime observation only',automatic_promotions=0,manual_mathematical_promotion=False,blind=False,retrieval=False,model=None,decoding_budget=c['checker_budget'],manual_decision='No mathematical promotion; terminal checked against explicit finite receiver scope.',question=dict(source=c['source_schema'],target=c['target']),proposal=proposal,probe=dict(request=c['input'],result=result,checker_calls=calls),feedback=dict(terminal_class=terminal,residual=c['partial_residual'],reason=reason,reopening='Supply explicit matching producer/comparison/projective equations, or restore visibility/checker budget.'))
            ref=save('trajectory/traces/'+policy+'-'+c['id']+'.json',trace)
            traces.append(dict(family=c['family'],case=c['id'],policy=policy,trace=ref))
            outcomes.append(dict(case=c['id'],case_class=c['case_class'],checker_budget=c['checker_budget'],checker_calls=calls,eligible_actions=len(eligible),terminal_class=terminal,trace=ref))
        counts={k:sum(o['terminal_class']==k for o in outcomes)for k in ('validated','useful-partial','invalid','bounded-no-path')}
        policies[policy]=dict(outcomes=outcomes,actual_checker_calls=sum(o['checker_calls']for o in outcomes),allocated_checker_budget=sum(o['checker_budget']for o in outcomes),terminal_classes=counts)
    need(policies['typed-forward']['terminal_classes']==policies['typed-reverse']['terminal_classes'],'Deterministic equal-budget outcome mismatch')
    families={r['family']for r in traces};states={(r['case'],r['family'])for r in traces}
    index=rawsave('trajectory/canonical-trajectories-v1.json.gz',gzip.compress(core.canonical(dict(schema='Theory404CanonicalTrajectoryIndex-v1',records=traces,raw_records=len(traces),canonical_typed_states=len(states),executed_families=len(executed),companion_receipts_grouped=True,training_effective_sample_size=0,automatic_promotions=0)),mtime=0))
    save('trajectory/evaluation-v1.json',dict(schema='Theory404TrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,frozen_suite=pin(D/'trajectory/frozen-suite-v1.json'),canonical_trajectories=index,canonical_metadata_complete=True,canonical_cases=len(states),raw_trajectory_records=len(traces),canonical_mathematical_families=len(families),executed_mathematical_families=len(executed),training_effective_sample_size=0,training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,actual_checker_calls=sum(v['actual_checker_calls']for v in policies.values()),policy_results=policies,temporal_holdout=dict(kind='Action-availability holdout against fixed216-service predecessor',predecessor=f['predecessor_registry'],cases=[c['id']for c in f['cases']if c['case_class']=='temporal'],unseen_research_claim=False),whole_lineage_holdout=dict(kind=f['mask_scope'],removed_service_ids=f['masked_whole_lineage_service_ids'],cases=[c['id']for c in f['cases']if c['case_class']=='whole-lineage'],hidden_ancestry_complete_claim=False),hostile_abstention=dict(attempts=8,exact_guard_rejections=8,automatic_promotions=0),useful_partial_constructions='Four retained partial constructions per policy: full40 equations below original-marking recognition; AF resolvent below original clock identification; arithmetic DAG below physical recorder; original periods below exact rational Betti comparison.',equal_budget_comparison='Two symbolic typed orders have identical per-case budgets:1 checked-service call, or0 for zero-budget controls. Every eligible schema has one action, so the equality demonstrates guard/budget consistency and makes no ranking or generalization gain claim.',primitive_budget_limitation='A checked-service call is the accounting unit. Fraction bit complexity, matrix arithmetic, projective-ideal symbolic verification, parsing and I/O are not equalized or instrumented; no primitive-cost speedup claimed.',leakage_audit=dict(companions_one_family=True,no_fitting=True,no_target_or_output_features_in_selection=True,heldout_changed_input_new=True,blinded=False,query_design_knows_research=True,independent_generalization_claim=False,selection_features=['exact input schema','frozen action order'],excluded_features=['work IDs','claim IDs','terminal labels','checker outputs','target truth verdicts']),bounded_no_path=dict(atlas=f['atlas'],grammar=f['grammar'],visible_slice=pin(D/'trajectory/frozen-suite-v1.json'),model='No learned model; typed-forward and typed-reverse symbolic orders only.',budget='0 or1 separately callable exact checker invocation per frozen case',reopening='Supply missing typed producer or verified comparison, restore masked service visibility, or increase allocated budget. No theorem of nonexistence.')))
    print('PASS',len(traces),'traces',len(states),'canonical states',len(executed),'executed families',flush=True)

def qualify():
    evaluation=read('trajectory/evaluation-v1.json');native=read('native-api-review-v1.json');ep=pin(D/'trajectory/evaluation-v1.json')
    counts={k:native[k]for k in ('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')}
    scope=save('trajectory/scope-qualification-v1.json',dict(schema='Theory404TrajectoryScopeQualification-v1',status='PASS',automatic_promotions=0,evaluation=ep,native_api_review=pin(D/'native-api-review-v1.json'),frozen_arithmetic_or_traces_changed=False,independent_positive_mathematical_families_claim=False,effective_sample_size=0,current_receiver_scope='Four campaign404 separately callable checked-instance families under exact declared receiver assumptions;8 indexed families include4 unexecuted standing benchmark sentinels. Native427/439 retained installation and current430/440 union are separately observed; no service-to-native cast.'))
    model=dict(schema='Theory404TrajectoryModelCard-v1',status='PASS',automatic_promotions=0,evaluation=ep,trace_index=evaluation['canonical_trajectories'],training_effective_sample_size=0,training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,weights_created=False,executed_mathematical_families=evaluation['executed_mathematical_families'],canonical_records=evaluation['canonical_cases'],raw_records=evaluation['raw_trajectory_records'],independent_training_families=0,duplicate_quotient_size=evaluation['raw_trajectory_records']-evaluation['canonical_cases'],action_steps=evaluation['actual_checker_calls'],origin_classes=['conditioned-symbolic-runtime-evaluation'],readiness_failure='No fitted model, only four executed mathematical families and exactly one eligible action per typed receiver; no learned holdout advantage or cost calibration. Training/RL gate closed.')
    for k in ('temporal_holdout','whole_lineage_holdout','leakage_audit','primitive_budget_limitation'):model[k]=evaluation[k]
    save('trajectory/model-card-v1.json',model)
    save('trajectory/publication-qualification-v1.json',dict(schema='Theory404TrajectoryPublicationQualification-v1',status='PASS',automatic_promotions=0,raw_evaluation=ep,scope_qualification=scope,evaluation_and_traces_unchanged=True,training_effective_sample_size=0,useful_partials_by_policy={k:v['terminal_classes']['useful-partial']for k,v in evaluation['policy_results'].items()},**counts))
    bridge=loadmodule('campaign-code/theory403/publication-prep/publication_evidence_v1.py','publication_evidence403')
    def readrepo(path):
        raw=(R/path).read_bytes();return json.loads(gzip.decompress(raw)if path.endswith('.gz')else raw)
    result=bridge.trajectory_v2_check(evaluation,readrepo,pin)
    save('trajectory/interface-validation-v1.json',dict(schema='Theory404TrajectoryInterfaceValidation-v1',status='PASS',automatic_promotions=0,bridge=pin('campaign-code/theory403/publication-prep/publication_evidence_v1.py'),result=result))
    print('PASS publication trajectory interface',flush=True)

if __name__=='__main__':{'freeze':freeze,'run':run,'qualify':qualify}[sys.argv[1]]()
