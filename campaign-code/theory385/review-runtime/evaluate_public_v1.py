"""Actual admitted public calls and canonical symbolic trajectory evaluation."""
from runtime_common_v1 import *
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from fractions import Fraction as Q
import argparse, re, subprocess, sys, time

def check_output(case, supplied, output, analytic):
    key, role = case['service'], case['role']
    assert output['automatic_promotions'] == 0
    if case['expected_status'] == 'guard-rejected':
        assert output['status'] in ('rejected', 'guard-rejected', 'GUARD_REJECTED')
        return
    if key in analytic and role in ('positive', 'changed'):
        # This is transport equivalence to independently reviewed candidates,
        # not a fresh mathematical reconstruction of those candidate proofs.
        expected = read(analytic[key][role+'_output'])
        assert output == expected, (key, role, 'candidate/public output differs')
    if key == 't385-stein':
        nested=output['actual_planner_execution']
        assert output['installed_native_rules']==0 and output['native_ports']==0
        if case['expected_terminal']=='invalid':
            assert output['status']==nested['status']=='no-certificate'
            assert nested['certificate'] is None
            assert nested['events'][0]['result']['status']=='rejected'
            return
        assert output['status']==nested['status']=='constructed' and nested['checker_calls']==2
        assert len(nested['events'])==2
        source=nested['events'][0]['result']['value']; target=nested['certificate']['result']['value']
        assert source['source']['premise']=='external-product-measure-premise-no-certification'
        assert source['source']['left']!=source['source']['right']
        assert target['retained_histories']==dict(left=source['producer']['left_history'],right=source['producer']['right_history'])
        assert not target['finite_feature_identification'] and not target['physical_randomness_certified']
        assert len(target['kernel'])==supplied['source']['feature_count']
        assert Q(target['infinite_kernel_uniform_tail'])==Q(1,2**supplied['source']['feature_count'])
        if role=='stopped-producer-fallback':
            p=source['producer']; assert p['left_history']==p['right_history']==['uniform-endpoint-stop']
            assert p['left_sample']==p['right_sample']=='0'
    elif key=='t385-gamma':
        assert sum(map(Q,output['sample']))==1 and not output['physical_randomness_certified']
        assert output['all_stops_unconditional']
        if role=='stopped-fallback':
            assert output['status']=='attempt-budget-stop' and output['sample']==['1','0']
            assert any('log-endpoint-stop' in h for h in output['history'])
    elif key=='t385-angular':
        assert output['full_metric_retained'] and not output['global_optimum']
        if role=='unresolved-hessian':
            assert output['actual_Hessian_sign']=='unresolved' and not output['finite_descent_certified']
    elif key=='t385-geometry-k3-clifford-component-v1':
        result=output['result']
        assert output['repository_files_written'] is False
        assert result['constructed_kernel_subspace_dimension']==19
        assert 'kernel_dimension' not in result and 'matrix_archive' not in result
        assert 'separately reviewed' in result['full_kernel_equality']
        assert result['target_component_rank']==18 and result['square_and_pair_anticommutator_checks']==171
        assert not result['perfect_complex_constructed'] and not result['retained_K3_specialization_constructed']
        if role in ('positive','changed'):
            primary=read('campaign-code/theory385/geometry/k3-clifford-'+role+'-output-v1.json')['result']
            assert result['matrix_archive_sha256']==primary['matrix_archive_sha256']
            assert result['matrix_sha256']==primary['matrix_sha256']
    elif key=='t385-cm-solid-prefix':
        assert output['schema']=='CMReducedSolidPrefixCertificate-v1'
    elif key in {'t385-local','t385-law','t385-jets','t385-exterior','t385-transpose','t385-sevenary'}:
        assert output['schema']=='Theory385IntegralReviewedOutput-v1'
        result=output['result']; assert result['status']=='checked'
        if key=='t385-local':
            negative=[i for i,x in enumerate(supplied['character']) if x==-1]
            c=result['coefficient_local_contraction']
            assert c['negative_axes']==negative and c['selected_axis']==(negative[0] if negative else None)
            assert c['coefficient']==('-1/2' if negative else None)
            assert result['pulledback_character']==[x**supplied['power'] for x in supplied['character']]
        elif key=='t385-law':
            f=result['physical_flow']['forcing_integral']
            assert 'smooth 2-form beta' in f and 'singular 3-chain' in f
            assert '1-form instead' in f
            assert Q(result['law_parameter'])==Q(*supplied['probability'])
            assert sum(Q(r['mass']) for r in result['runs'])==1
        elif key=='t385-transpose':
            m=supplied['modulus']; assert result['cyclic_coefficient_kernel']==[x for x in range(m) if 7*x%m==0]
            assert result['cyclic_coefficient_image']==sorted({7*x%m for x in range(m)})
            assert result['cyclic_coefficient_cokernel_order']==len(result['cyclic_coefficient_kernel'])
            assert all(field not in result for field in ('transpose_kernel','transpose_image','transpose_cokernel_order'))
            assert len(result['valued_functor']['required_retained_data'])==3
            assert not result['valued_functor']['Q2_building_comparison']
        elif key=='t385-sevenary':
            assert result['defect_terms']==0 and not result['all_arity_claim']
            assert result['power']==supplied['power'] and result['axes']==supplied['axes']
        elif key=='t385-jets':
            assert len(result['all_mixed_third_jets'])==2
            for component in result['all_mixed_third_jets']:
                assert component['xxy']==component['xyx']==component['yxx']
                assert component['xyy']==component['yxy']==component['yyx']
        elif key=='t385-exterior':
            assert result['parameters']==[supplied[x] for x in ('a','b','c','q')]
            assert result['basis_change_determinant']==supplied['q']

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--config',required=True); ap.add_argument('--selected',required=True); ap.add_argument('--assembly',required=True)
    args=ap.parse_args(); q=read(HERE/'case-freeze-v1.json'); assert q['configuration']==pin(args.config)
    cfg=read(args.config); registry=read(q['registry']); admission=read(q['root_admission']); old=read(q['inherited_registry'])
    assert len(old['services'])==70 and len(registry['services'])==88
    assert registry['services'][:70]==old['services']; rows={r['id']:r for r in registry['services']}; ids=set(GROUPS)
    assert set(rows)-{r['id'] for r in old['services']}==ids
    assert admission['adjudicated_by']=='root' and admission['status']=='ADMITTED-CHECKED-INSTANCES'
    analytic={r['service_id']:r for r in read('campaign-code/theory385/review-analytic/reviewed-service-contracts-v1.json')['services']}
    audit=[]; refs=[q['configuration'],q['registry'],q['root_admission'],pin(args.selected),pin(args.assembly),pin('apoly/checked_source_service.py')]
    for family in q['families']:
        row=rows[family['id']]; assert row['implementation']==family['implementation']
        assert row['native_source_port'] is False and row['automatic_promotions']==0 and row['capability']=='checked-instance'
        assert 0<row['timeout_seconds']<=300 and 0<row['max_input_bytes']<=100000
        for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:
            assert pin(ref['path'])==ref; refs.append(ref)
        if row['id'] in analytic:
            assert set(map(lambda r: r['path'],analytic[row['id']]['dependencies'])) <= {r['path'] for r in row['dependencies']}
            assert len(analytic[row['id']]['dependencies'])==532
        audit.append(dict(service=row['id'],implementation=row['implementation'],dependencies=row['dependencies'],max_input_bytes=row['max_input_bytes'],timeout_seconds=row['timeout_seconds']))
    env=HERE/'trajectory/environment-v1.json'; write(env,dict(schema='Theory385RuntimeEnvironment-v1',services=audit,automatic_promotions=0))
    freeze=dict(schema='Theory385CanonicalTrajectoryFreeze-v1',question_freeze=pin(HERE/'case-freeze-v1.json'),configuration=q['configuration'],
                registry=q['registry'],root_admission=q['root_admission'],root_selected=pin(args.selected),root_assembly=pin(args.assembly),
                dispatcher=pin('apoly/checked_source_service.py'),evaluator=pin(Path(__file__)),atlas=q['atlas'],grammar=q['grammar'],
                coordinates=q['coordinates'],benchmark=pin(HERE.parent/'blind/seal-v1.json'),environment=pin(env),policies=q['policies'],
                checker_budget_per_question=1,learned_model=False,training=False,automatic_promotions=0)
    write(HERE/'trajectory/frozen-v1.json',freeze); fp=pin(HERE/'trajectory/frozen-v1.json')
    base=[sys.executable,'apoly/checked_source_service.py','--config',args.config]
    pub=HERE/'public-installation'; pub.mkdir(exist_ok=True)
    listed=subprocess.run(base+['list'],cwd=ROOT,capture_output=True,text=True,timeout=60)
    assert listed.returncode==0,listed.stderr
    discovery=json.loads(listed.stdout); assert discovery['matches']==registry['services']; write(pub/'list-all-v1.json',discovery)
    def episode(case,policy):
        supplied=read(case['input']); schema=supplied['schema']; tokens=set(re.findall('[a-z]+',case['question'].lower()))
        ranked=sorted(q['families'],key=(lambda f:(f['input_schema']!=schema,f['id'])) if policy=='typed-schema-then-id' else
                      (lambda f:(-len(tokens&set(re.findall('[a-z]+',f['description'].lower()))),f['id'])))
        state=dict(source_interface=schema,target_interface='admitted checked output only',literal_input_sha256=digest(supplied),
                   visible_slice=sorted(ids),atlas_sha256=q['atlas']['sha256'],grammar_sha256=q['grammar']['sha256'],remaining_checker_budget=1,
                   native_realization_debt=True,automatic_promotions=0)
        initial=dict(state); trace=[]; calls=0; output=None; selected=None
        for family in ranked:
            action=dict(kind='invoke-checked-instance',service=family['id'],input_sha256=digest(supplied)); before=digest(state)
            if family['input_schema']!=schema:
                trace.append(dict(action=action,state_before=before,state_after=before,guard='exact input schema',feedback='typed-schema-rejection',checker_calls=0));continue
            selected=family['id']; cmd=base+['execute',selected,'--input',case['input']['path']]; started=time.monotonic()
            p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=rows[selected]['timeout_seconds']+45)
            label=case['id']+'--'+policy; out=pub/(label+'-stdout.json'); err=pub/(label+'-stderr.txt')
            assert not out.exists(); out.write_text(p.stdout); err.write_text(p.stderr)
            write(pub/(label+'-process.json'),dict(command=cmd,exit_code=p.returncode,elapsed_seconds=time.monotonic()-started,
                  input=case['input'],stdout=pin(out),stderr=pin(err),configuration=q['configuration']))
            assert p.stdout,(label,p.returncode,p.stderr); envelope=json.loads(p.stdout)
            assert envelope['status']==case['expected_status'],(label,envelope)
            assert p.returncode==(2 if case['expected_status']=='guard-rejected' else 0),(label,p.returncode)
            assert envelope['automatic_promotions']==0 and not envelope['atlas_mutated'] and not envelope['native_source_port']
            assert not envelope['geometry_or_unsupplied_receiver_inferred']
            output=envelope['output']; check_output(case,supplied,output,analytic); calls=1
            state.update(remaining_checker_budget=0,feedback_sha256=digest(mathematical_payload(output)),residual='Broader native producer and source-law premises remain outside the admitted instance')
            trace.append(dict(action=action,state_before=before,state_after=digest(state),guard='admitted receiver and finite resource bounds',
                              transport_status=envelope['status'],child_status=output.get('status'),feedback=case['expected_terminal'],checker_calls=1,
                              output=pin(out),stderr=pin(err),exit_code=p.returncode,elapsed_seconds=time.monotonic()-started));break
        if output is None:
            assert case['expected_terminal']=='bounded-no-path'
            output=dict(status='bounded-no-path',residual='No action in the eighteen-service visible slice accepts the missing native H1 source',
                        scope='frozen atlas, grammar, exact schemas, no model, one outer checker budget',
                        reopen_on=['new reviewed native source constructor','actual rational geometric H1 maps supplied','new admitted compatible interface'])
        terminal=case['expected_terminal']; identity=dict(input=supplied,service=selected,terminal=terminal,feedback=mathematical_payload(output))
        return dict(schema='AtlasTrajectory-v1',trajectory_id=case['id']+'/'+policy,campaign=385,frozen_commit=q['repository_commit'],
                    canonical_family=case['canonical_family'],origin_class='fresh-conditioned-runtime-review',freeze=fp,input=case['input'],supplied_input=supplied,
                    source_typed_interface={'schema':schema,'literal_receiver_only':True},target_typed_interface={'schema':rows[selected]['output_schema'] if selected else 'UnavailableNativeGeometricSource-v1'},
                    initial_state=initial,action_AST={'kind':'bounded-reviewed-service-selection','children':[t['action'] for t in trace]},
                    dependency_partial_order=[[i,i+1] for i in range(len(trace)-1)],trace=trace,atlas=q['atlas'],grammar=q['grammar'],coordinates=q['coordinates'],
                    benchmark=freeze['benchmark'],environment=freeze['environment'],proposal_policy=policy,proposal_order=[f['id'] for f in ranked],
                    compatible_action_rank=next((i+1 for i,f in enumerate(ranked) if f['input_schema']==schema),None),checker_calls=calls,checker_budget=1,
                    nested_checker_calls=output.get('actual_planner_execution',{}).get('checker_calls',0),terminal_class=terminal,feedback=output,
                    residual_AST={'kind':'receiver-local-outcome','terminal':terminal,'payload':output},canonical_execution_sha256=digest(identity),
                    accepted_instance=terminal=='validated',hostile_abstention=case['role'].startswith('hostile') and terminal in ('invalid','bounded-no-path'),
                    useful_partial=terminal=='useful-partial',authority_before='root-admitted checked instance',authority_after='unchanged; independent runtime advisory',
                    blindness=False,retrieval=False,learned_model=False,training=False,expected_outcome_used_only_after_execution=True,
                    manual_decision={'root_admission':q['root_admission'],'runtime_advisory_only':True},automatic_promotions=0)
    traces=[]
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs=[pool.submit(episode,c,p) for c in q['cases'] for p in q['policies']]
        for future in as_completed(jobs):
            row=future.result(); traces.append(row); print(json.dumps(dict(case=row['trajectory_id'],terminal=row['terminal_class'])),flush=True)
    traces.sort(key=lambda t:t['trajectory_id']); quotient=Counter(t['canonical_execution_sha256'] for t in traces)
    assert len(quotient)==len(q['cases']) and set(quotient.values())=={2}
    for ref in refs:assert pin(ref['path'])==ref
    target=HERE/'trajectory/trajectories-v1.jsonl'; assert not target.exists(); target.write_text(''.join(json.dumps(t,sort_keys=True)+'\n' for t in traces))
    metrics={}
    for policy in q['policies']:
        rr=[t for t in traces if t['proposal_policy']==policy]; matched=[t for t in rr if t['compatible_action_rank'] is not None]
        metrics[policy]=dict(questions=len(rr),checker_budget_per_question=1,checker_calls=sum(t['checker_calls'] for t in rr),
                            nested_checker_calls=sum(t['nested_checker_calls'] for t in rr),terminal_classes=dict(Counter(t['terminal_class'] for t in rr)),
                            hostile_abstentions=sum(t['hostile_abstention'] for t in rr),useful_partials=sum(t['useful_partial'] for t in rr),
                            complete_checked_instance_routes=sum(t['accepted_instance'] for t in rr),
                            top_k_compatible_action_recovery={str(k):sum(t['compatible_action_rank']<=k for t in matched) for k in (1,2,18)},
                            proposal_expansions=sum(len(t['trace']) for t in rr),calls_to_first_useful_result=1,
                            valid_action_rate=dict(validated_or_useful_partial=sum(t['terminal_class'] in ('validated','useful-partial') for t in rr),compatible_checker_attempts=len(matched)),
                            guard_retention='All hostile typed inputs invalid or abstained; nested no-certificate and stopped producer results retained distinctly')
    evaluation=dict(schema='Theory385FreshTrajectoryEvaluation-v1',status='PASS',freeze=fp,trajectories=pin(target),policy_results=metrics,
        raw_case_count=len(q['cases']),raw_trace_count=len(traces),canonical_execution_count=len(quotient),canonical_mathematical_families=q['mathematical_family_count'],
        distinct_missing_producer_control_families=1,service_interfaces=len(ids),duplicate_quotient_sizes=sorted(quotient.values()),training_effective_sample_size=0,
        training_performed=False,learned_model_used=False,reinforcement_readiness=False,readiness_reason='No learned policy, admissible training sample, or holdout gain',
        temporal_holdout={'status':'UNSCORED','reason':'Current questions are newer than Theory384; no trained policy exists'},
        whole_lineage_holdout={'status':'UNSCORED','reason':'Ten conservative mathematical families reserved for future complete-family splits; no trained policy'},
        leakage_audit={'status':'PASS-DECLARED-VISIBILITY','input_role_never_used_for_ranking':True,'expected_outcome_used_only_after_execution':True,
            'no_test_independence_claim':True,'ranking_features':['literal input schema','question tokens','service semantic description','stable service identity tie-break'],
            'excluded_features':['work IDs','claim numbers','successor prose','file paths','benchmark verdicts','expected outcomes'],
            'canonicalization':'JSON key order, file addresses and elapsed_seconds instrumentation quotiented; complete raw outputs retained; repeated policy executions grouped; Gamma/CIR, RDIC and EML clients grouped into shared mathematical families'},
        ranking_gain_claimed=False,comparison_limit='Unique exact schemas select among eighteen interfaces. Both policies receive one outer checker call per question; actual nested Stein checker calls separately counted and equal. This tests execution and guards, not learned gain.',
        useful_partial_constructions={'Gamma':'Stopped endpoint prefixes retain unconditional error and deterministic fallback, not a successful draw',
            'angular':'Unresolved Hessian bracket supplies no finite descent certificate',
            'Stein':'Two-rule execution may construct a finite observer over stopped zero fallbacks; retained histories expose the stop',
            'transport':'Outer checked is a completed admitted invocation. Nested no-certificate is invalid; nested stop is useful-partial'},
        bounded_no_path={'case':'missing-native-producer--hostile','scope':'Frozen eighteen-service slice, pinned atlas/grammar, literal schemas, no model, one outer checker budget',
            'reopen_on':['new reviewed native source constructor','actual rational geometric H1 producer supplied','new admitted compatible interface']},
        family_groups={f['id']:f['canonical_family'] for f in q['families']},automatic_promotions=0)
    write(HERE/'trajectory/evaluation-v1.json',evaluation)
    write(pub/'receipt-v1.json',dict(schema='Theory385IndependentPublicInstallation-v1',status='PASS',configuration=q['configuration'],registry=q['registry'],
        root_admission=q['root_admission'],root_selected=pin(args.selected),root_assembly=pin(args.assembly),dispatcher=pin('apoly/checked_source_service.py'),
        total_services=88,new_services=18,inherited_service_records_unchanged=70,old_services_replayed=0,discovery_queries=1,
        actual_new_service_invocations=sum(t['checker_calls'] for t in traces),literal_cases=sum(c['service'] is not None for c in q['cases']),
        all_execution_and_evidence_pins_unchanged=True,deterministic_two_policy_execution=True,public_read_only_flags_verified=True,
        explicit_partial_stops_preserved=True,automatic_promotions=0,native_source_ports_added=0,native_runtime_rules=427,native_runtime_interfaces=439,
        trajectories=pin(target),evaluation=pin(HERE/'trajectory/evaluation-v1.json')))
    write(HERE/'service-checks-v1.json',dict(schema='Theory385RuntimeServiceChecks-v1',status='PASS',all_passed=True,checks=[dict(case=t['trajectory_id'],terminal=t['terminal_class'],checker_calls=t['checker_calls'],trace=t['trace']) for t in traces],automatic_promotions=0))
    print(json.dumps(dict(status='PASS',invocations=sum(t['checker_calls'] for t in traces),canonical_cases=len(quotient))))

if __name__=='__main__':main()
