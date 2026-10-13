"""Two deterministic typed policies, equal checker budgets, no learned model."""
from runtime_review_v1 import *
import gzip

def H(x): return sha256(core.canonical(x)).hexdigest()

def freeze():
    cp,rows,cap,cfg,old=load()
    runtime=json.loads((D/'frozen-cases-v1.json').read_text())
    by={c['id']:c for c in runtime['cases']}
    cases=[]
    def add(name, original, family, target='local', visibility='all', budget=1):
        c=by[original] if original else None
        z=json.loads(core.read_pin(c['input'])) if c else None
        cases.append(dict(id=name,family=family,input=c['input'] if c else None,
            source_sort=z['schema'] if z else 'BenchmarkNativeReceiver',
            target=target,visibility=visibility,checker_budget=budget,
            retained_guards=next(r['guards'] for r in rows if r['id']==c['service']) if c else
                ['Exact standing benchmark target; no new native API registered.'],
            partial_residual=(
                'Strict singular-chain realization and original fine Serre cup remain absent.' if target=='singular-chain-and-fine-cup' else
                'Only first six residues and requested regular values matched; seventh residue differs and whole-law identity is excluded within this family.' if target=='whole-law' else
                'The requested rational fibre is not identified as the actual original-parameter fibre; exact original values remain unsupplied.' if target=='original-parameter-identity' else
                None)))
    for name in ('linking-positive','linking-independent-3120','linking-independent-1323'):
        add(name,name,'integral-linking')
    add('linking-geometric-partial','linking-positive','integral-linking','singular-chain-and-fine-cup')
    add('linking-coefficient-hostile','linking-finite-field','integral-linking')
    add('linking-temporal-holdout','linking-positive','integral-linking',visibility='predecessor-only')
    add('linking-whole-family-holdout','linking-positive','integral-linking',visibility='mask-whole-family')
    for name in ('thorin-positive','thorin-changed','thorin-interior-grid-boundary'):
        add(name,name,'five-scale-thorin')
    add('thorin-whole-law-partial','thorin-positive','five-scale-thorin','whole-law')
    add('thorin-original-parameter-partial','thorin-positive','five-scale-thorin','original-parameter-identity')
    add('thorin-receiver-hostile','thorin-wrong-receiver','five-scale-thorin')
    add('thorin-domain-hostile','thorin-above-domain','five-scale-thorin')
    add('thorin-temporal-holdout','thorin-positive','five-scale-thorin',visibility='predecessor-only')
    add('thorin-whole-family-holdout','thorin-positive','five-scale-thorin',visibility='mask-whole-family')
    add('thorin-zero-budget','thorin-positive','five-scale-thorin',budget=0)
    for client in ('classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'):
        add('benchmark-'+client,None,client,'standing-native-target',budget=1)
    pins=[pin(cp),cap['current_search'],cap['current_manual'],cap['checked_service_prefix'],
          cfg['current_written_atlas'],cfg['current_written_grammar'],cfg['current_written_coordinates'],
          pin('benchmark-clients/manifest.json'),pin(__file__),pin('apoly/checked_source_service.py'),
          pin('apoly/checked_source_service_qualified.py')]
    for p in pins:core.read_pin(p)
    save('trajectory/frozen-suite-v1.json',dict(schema='Theory398TypedTrajectorySuite-v1',cases=cases,
        environment=pins,contracts=pin(cp),policies=['typed-forward','typed-reverse'],
        selection='Match exact source schema in visible contracts, then declared forward/reverse stable order; no result metadata used.',
        prospective_before_trajectory_execution=True,blind=False,
        exposure='Reviewer has read current contracts, primary summaries and runtime outcomes; no unseen-lineage or first-origin claim.',
        automatic_promotions=0))
    print('FROZEN',len(cases),'typed states')

def run():
    cp,rows,cap,cfg,old=load()
    f=json.loads((D/'trajectory/frozen-suite-v1.json').read_text())
    assert f['contracts']==pin(cp)
    for p in f['environment']:core.read_pin(p)
    policies={};alltraces=[];executed=set()
    for policy in f['policies']:
        outcomes=[]
        for c in f['cases']:
            available=old['services'] if c['visibility']=='predecessor-only' else rows
            if c['visibility']=='mask-whole-family':available=[]
            ordered=available if policy=='typed-forward' else list(reversed(available))
            eligible=[r for r in ordered if r['input_schema']==c['source_sort']]
            state=dict(source_sort=c['source_sort'],target=c['target'],input=c['input'],
                visible_action_contract_hashes=[H(r) for r in available],
                guard_obligations=c['retained_guards'],remaining_checker_budget=c['checker_budget'],
                residual=c['partial_residual'],atlas=cfg['current_written_atlas'],
                grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'])
            before=H(state);calls=0;result=None;selected=None;code=None
            if not eligible or not c['checker_budget']:
                terminal='bounded-no-path';reason='No exact-schema action in this visible finite slice' if not eligible else 'Zero allocated checker budget'
            else:
                row=eligible[0];selected=row['id'];calls=1;executed.add(c['family'])
                data=qualified.strict_input(core.read_pin(c['input']))
                result,code=core.execute(row,data)
                if result['status']=='guard-rejected':terminal='invalid';reason='Exact receiver-local guard rejected supplied hostile instance'
                elif result['status']=='checked':
                    terminal='useful-partial' if c['partial_residual'] else 'validated'
                    reason=c['partial_residual'] or 'Validated declared local checked-instance output only'
                else:raise AssertionError(result)
            after=dict(state,remaining_checker_budget=c['checker_budget']-calls,
                result_sha256=H(result),terminal_class=terminal)
            trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+':'+c['id'],campaign=398,
                frozen_commit=cap['repository_commit'],origin_class='conditioned-symbolic-runtime-evaluation',
                atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],
                coordinates=cfg['current_written_coordinates'],benchmark=pin('benchmark-clients/manifest.json'),
                environment=pin(__file__),source_interface=c['source_sort'],target_interface=c['target'],
                initially_visible_action_contract_hashes=state['visible_action_contract_hashes'],
                construction_ast=dict(op='checked-service-call',service=selected,input=c['input']) if selected else dict(op='abstain'),
                dependency_partial_order=[],state_before=state,state_before_sha256=before,
                actions=[] if not selected else [dict(action=selected,guards=c['retained_guards'],checker_request=c['input'],checker_result=result)],
                state_after_sha256=H(after),checker_calls=calls,terminal_class=terminal,reason=reason,
                authority_before='candidate checked-instance proposal',authority_after='advisory runtime result; root adjudication pending',
                manual_mathematical_promotion=False,blind=False,model=None,automatic_promotions=0)
            ref=save('trajectory/traces/'+policy+'-'+c['id']+'.json',trace)
            alltraces.append(dict(family=c['family'],case=c['id'],policy=policy,trace=ref))
            outcomes.append(dict(case=c['id'],family=c['family'],checker_budget=c['checker_budget'],
                checker_calls=calls,terminal_class=terminal,eligible_actions=len(eligible),selected_action=selected,
                first_useful_checker_call=1 if terminal in ('validated','useful-partial') else None,trace=ref))
        counts=Counter(x['terminal_class'] for x in outcomes)
        policies[policy]=dict(outcomes=outcomes,actual_checker_calls=sum(x['checker_calls'] for x in outcomes),
            allocated_checker_budget=sum(x['checker_budget'] for x in outcomes),
            terminal_classes={k:counts[k] for k in ('validated','useful-partial','invalid','bounded-no-path')})
    a,b=policies.values()
    assert [(x['case'],x['checker_budget'],x['checker_calls']) for x in a['outcomes']]==[(x['case'],x['checker_budget'],x['checker_calls']) for x in b['outcomes']]
    assert a['terminal_classes']==b['terminal_classes']
    canonical=dict(schema='Theory398CanonicalTrajectoryIndex-v1',states=len(f['cases']),raw_records=len(alltraces),
        independent_mathematical_families=len({c['family'] for c in f['cases']}),
        grouping='All changed examples, guards, traces and outputs of a mathematical carrier are one family.',
        records=alltraces,automatic_promotions=0)
    cpath=D/'trajectory/canonical-trajectories-v1.json.gz'
    cpath.write_bytes(gzip.compress(core.canonical(canonical),mtime=0))
    n=cfg['native_composition_extension']
    evaluation=dict(schema='Theory398TrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,
        training_effective_sample_size=0,training_performed=False,learned_model_used=False,readiness_gate=False,
        reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,
        canonical_case_kind='typed-construction-state',canonical_cases=len(f['cases']),
        raw_trajectory_records=len(alltraces),canonical_mathematical_families=len({c['family'] for c in f['cases']}),
        executed_mathematical_families=len(executed),actual_checker_calls=sum(v['actual_checker_calls'] for v in policies.values()),
        policy_results=policies,environment_implementation=pin(__file__),frozen_suite=pin(D/'trajectory/frozen-suite-v1.json'),
        canonical_trajectories=pin(cpath),
        temporal_holdout=dict(kind='action-availability',predecessor=cap['checked_service_prefix'],
            cases=['linking-temporal-holdout','thorin-temporal-holdout'],
            result='Neither new exact input schema appears among any198 predecessor contracts; bounded no action.',
            unseen_research_claim=False),
        whole_lineage_holdout=dict(kind='whole-current-action-family availability mask',
            cases=['linking-whole-family-holdout','thorin-whole-family-holdout'],
            removed='All actions in the selected current mathematical family, not companion receipts separately',
            generalization_claim=False),
        bounded_no_path=dict(frozen_atlas=cfg['current_written_atlas'],frozen_grammar=cfg['current_written_grammar'],
            visible_actions=pin(D/'trajectory/frozen-suite-v1.json'),model='none',
            checker_budget='Zero or one per state exactly as frozen',
            claim='No compatible action in the current two-service slice, predecessor exact-schema availability, masked family, or zero budget. Not mathematical nonexistence or full-atlas no-path.',
            reopening='New matching checked or native producer, supplied receiver, restored action visibility, or positive budget'),
        comparison_limit='The two new services have distinct input/output schemas. Each executable state has one eligible action, so order reversal is a deterministic environment/control comparison and supplies no ranking evidence.',
        leakage_audit=dict(companion_receipts_grouped=True,first_origin_claim=False,blind=False,
            query_design_knows_research=True,no_fitting=True,outcome_labels_excluded_from_selection=True,
            paths_ids_work_numbers_excluded_from_selection=True,
            feature_fields=['source schema','action availability','declared contract order','checker budget'],
            exposure='Current contracts, research summaries and earlier runtime outcomes were known before suite design.'),
        local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33,
        inherited_Source_rules=n['inherited_native_rules'],inherited_Source_interfaces=n['inherited_native_interfaces'],
        current_entrypoint_rule_union=n['current_entrypoint_rule_union'],current_entrypoint_interface_union=n['current_entrypoint_interface_union'],
        new_native_rules=0,new_native_interfaces=0)
    for p in f['environment']:core.read_pin(p)
    save('trajectory/evaluation-v1.json',evaluation)
    print('PASS',len(f['cases']),'states',len(alltraces),'traces',evaluation['actual_checker_calls'],'checker calls',len(executed),'executed families')

if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
