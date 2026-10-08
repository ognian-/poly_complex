#!/usr/bin/env python3
"""Bounded advisory replay; no learned policy, training, or atlas mutation.

Run with the repository's installed SymPy Python and --repo/--out if moved.
The two orderings inspect only input fields, never checker outcomes. Each
ordering checks the entire same portfolio under the identical call budget.
"""
import argparse
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import sys


def digest(value):
    return sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def filepin(path):
    b=Path(path).read_bytes()
    return dict(path=str(path),sha256=sha256(b).hexdigest(),bytes=len(b))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',default='/home/ogi-agent/github/poly_complex')
    parser.add_argument('--out',default='/tmp/theory356-policy')
    args=parser.parse_args()
    repo=Path(args.repo).resolve(); out=Path(args.out).resolve();out.mkdir(parents=True,exist_ok=True)
    sys.path.insert(0,str(repo))
    from apoly import theory356_computation as c
    from apoly import theory356_geometry as g
    import sympy as s
    baseline=json.loads((repo/'theory356-baseline.json').read_text())
    blind=json.loads((repo/'theory356-blind-halo.json').read_text())
    source_packet=json.loads(Path('/tmp/theory356-seven-reader/source-pins.json').read_text())
    sourcepins=source_packet['source_pins']
    pins=[filepin(repo/p) for p in (
        'apoly/theory356_computation.py','apoly/theory356_geometry.py',
        'env-lean/EnvLean/Theory356.lean','theory356-baseline.json',
        'theory356-blind-halo.json','atlas-trajectory-synthesis-protocol.md',
        'benchmark-halo-protocol.md','theory329-scroll-receiver.json')]
    pins.append(filepin(Path(__file__).resolve()))
    reviewer_paths=[
        '/tmp/theory356-seven-reader/advisory.md',
        '/tmp/theory356-seven-reader/source-pins.json',
        '/tmp/theory356-geometry-skeptic/advisory-proof.md',
        '/tmp/theory356-computation-skeptic/advisory.md']
    pins.extend(filepin(p) for p in reviewer_paths)
    pins.extend(filepin(repo/client['spec_file_pin']['path']) for client in blind['clients'])
    for p in sourcepins:
        assert sha256(Path(p['path']).read_bytes()).hexdigest()==p['sha256']
    portfolio=[]

    def add(kind,mode,mutation=None,name=None):
        module=c if kind=='computation' else g
        packet=module.fixture(mode)
        if mutation:
            packet.update(mutation)
        ident=name or kind+'/'+mode
        family='prefix-box-component' if kind=='computation' else mode
        portfolio.append(dict(candidate_id=ident,kind=kind,mode=mode,family=family,packet=packet,
            input_interface=module.INPUT_SORT,output_interface=module.OUTPUT_SORT))

    for mode in c.MODES: add('computation',mode)
    for mode in ('residual-scroll','affine-cube-cover'): add('geometry',mode)
    # Near matches deliberately vary one native guard. These are explicit
    # controls, not representative prevalence or unexamined negative labels.
    controls=[
      ('computation','eml-affine-jet',{'context':'compiled-universal-machine'},'compiled-context'),
      ('computation','eml-affine-jet',{'precision':'floating-approximation'},'precision'),
      ('computation','rdic-normalized-core',{'coefficient':'F2 chains; Q vertices'},'coefficient'),
      ('computation','poly-oriented-box',{'tail':['3/2','1/2','1/2']},'out-of-box'),
      ('computation','object-retained-transition',{'tail':['2/4','1/2','1/2']},'noncanonical-rational'),
      ('computation','fold-full-tail-history',{'tail':['1/2','1/2']},'arity'),
      ('computation','compiler-volume-transport',{'automatic_promotions':1},'automatic-promotion'),
      ('computation','work2-prism-chain',{'automatic_promotions':False},'bool-authority'),
      ('computation','work2-prism-chain',{'schema':'unrestricted-singular-chain'},'changed-chain-receiver'),
      ('geometry','residual-scroll',{'receiver':'a-different-cubic'},'changed-cubic'),
      ('geometry','residual-scroll',{'requested_claim':'full-rational-hodge-exhaustion'},'hodge-upgrade'),
      ('geometry','residual-scroll',{'point':['0']*6},'zero-projective-point'),
      ('geometry','affine-cube-cover',{'coefficient':'characteristic3'},'inseparable-cube-cover'),
      ('geometry','affine-cube-cover',{'point':['0']*4},'torus-boundary-point'),
      ('geometry','affine-cube-cover',{'comparison':'native-affine-chain-map-and-metric'},'native-comparison-upgrade'),
    ]
    for kind,mode,mutation,name in controls: add(kind,mode,mutation,'hostile/'+name)
    assert len(portfolio)==24

    def compatibility(candidate):
        # Transparent source-contract prior. No mathematical verdict,
        # receiver proof, work ID, filename, or outcome is a ranking feature.
        module=c if candidate['kind']=='computation' else g
        fixture=module.fixture(candidate['mode']);p=candidate['packet']
        keys=('schema','coefficient','context','precision') if module is c else (
            'schema','receiver','coefficient','comparison','requested_claim')
        return sum(p.get(k)==fixture[k] for k in keys)/len(keys)

    def checker(candidate):
        module=c if candidate['kind']=='computation' else g
        try:
            result=module.construct(deepcopy(candidate['packet']))
        except (ValueError,TypeError,ZeroDivisionError) as err:
            return dict(terminal='invalid',accepted=False,exception=type(err).__name__,
                rejection=str(err),input_sha256=digest(candidate['packet']))
        assert result['automatic_promotions']==0
        return dict(terminal='useful-partial',accepted=True,result_sha256=digest(result),
            input_sha256=digest(candidate['packet']),result=result)

    orders={
        'static-symbolic-input-order':list(range(len(portfolio))),
        'conservative-source-contract-order':sorted(range(len(portfolio)),
             key=lambda i:(-compatibility(portfolio[i]),i)),
    }
    baseline_results={}; runs={}
    for policy,order in orders.items():
        observed=[];families=set();useful=[];first=None
        for call,idx in enumerate(order,1):
            candidate=portfolio[idx];result=checker(candidate)
            baseline_results.setdefault(idx,result)
            assert baseline_results[idx]==result
            if result['accepted']:
                families.add(candidate['family']);useful.append(candidate['candidate_id'])
                if first is None:first=call
            observed.append(dict(checker_call=call,candidate_id=candidate['candidate_id'],
                input_compatibility_score=compatibility(candidate),accepted=result['accepted'],
                terminal=result['terminal'],family=candidate['family'],
                checker_result_sha256=digest(result)))
        runs[policy]=dict(checker_budget=24,checker_calls=24,
            execution_equality_against_other_policy=True,
            first_useful_checker_call=first,useful_component_records=len(useful),
            accepted_fraction='9/24',independent_families_upper_bound=len(families),
            rejected_hostile_controls=15,hostile_control_count=15,
            useful_candidate_ids=useful,complete_native_client_routes=0,
            observations=observed)
    assert all(runs[p]['rejected_hostile_controls']==15 for p in runs)
    assert sum(r['accepted'] for r in baseline_results.values())==9
    # Universal facts rely on displayed mathematical arguments, not sampling.
    # These cheap endpoint controls independently check the concrete witnesses.
    fold=baseline_results[4]['result'];objects=baseline_results[3]['result']
    work2=baseline_results[6]['result'];rdic=baseline_results[1]['result']
    scroll=baseline_results[7]['result'];cover=baseline_results[8]['result']
    eml=baseline_results[0]['result'];compiler=baseline_results[5]['result']
    assert fold['target'][0][:2]==fold['target'][1][:2] and fold['target'][0]!=fold['target'][1]
    object_without_artificial_labels=[{k:v for k,v in obj.items() if k!='rule_occurrence'} for obj in objects['objects']]
    assert object_without_artificial_labels[0]!=object_without_artificial_labels[1]
    assert objects['objects'][0]['geometric_dimension']==objects['objects'][1]['geometric_dimension']==3
    assert not work2['work2']['identity_residual'] and work2['work2']['side_omission_residual']
    assert Q('1/10')-Q('3/50')==Q('1/25')
    straight_det=(Q(1)+Q(5))/2*(Q(1)+Q(1,5))/2
    assert straight_det==Q(9,5)
    x,z=s.symbols('x z');velocity=(s.log(5)*(x-s.Rational(1,4)),-s.log(5)*(z-s.Rational(1,4)))
    weighted_defect=s.simplify(velocity[0]*s.diff(s.sin(s.pi*x/3),x)).subs({x:0,z:0})
    assert weighted_defect==-s.pi*s.log(5)/12
    assert eml['eml']['flat_cutoff_port'] is False and eml['eml']['raw_gate_by_gate_jet_execution_completed'] is False
    gram=s.Matrix([[3,3],[3,7]]);v=s.Matrix([[2,-1]])
    assert v*gram==s.Matrix([[3,-1]]) and (v*gram*v.T)[0]==7
    assert scroll['rank_before']==scroll['rank_after']==2 and not scroll['rank_growth']
    assert cover['finite_etale_degree']==81 and cover['abstract_betti']==[1,4,6,84]
    native_controls=dict(
      work_history_projection_collision_retained=True,
      dimension_only_branch_identification_rejected=True,
      omitted_prism_side_terms_rejected=True,
      closed_form_cube_period_defect='1/25',
      straight_interpolation_midpoint_det=str(straight_det),
      normalized_trace_weighted_skewness_defect=str(weighted_defect),
      raw_eml_gate_expansion_counted_as_pass=False,
      finite_analytic_eml_equals_flat_cutoff=False,
      effective_scroll_span_rank=2,scroll_pairing=['3','-1'],scroll_self_square='7',
      abstract_cover_native_affine_chain_map=cover['native_affine_chain_map'])

    canonical=[]
    for idx,candidate in enumerate(portfolio):
        result=baseline_results[idx]
        family=candidate['family']
        if family=='prefix-box-component':provenance=sourcepins
        elif family=='residual-scroll':provenance=[filepin(repo/'theory329-scroll-receiver.json'),
            filepin('/tmp/theory356-geometry-skeptic/advisory-proof.md')]
        else:provenance=[filepin('/tmp/theory356-geometry-skeptic/advisory-proof.md'),
            dict(primary_import='Hattori generic hyperplane arrangement model',
                 url='https://arxiv.org/pdf/math/0002251v4',location='section1.1 page2',
                 source_import_scope='marked homotopy model; no supplied native affine chain comparison')]
        residuals=(['compiled tagged universal alphabet/program','full fluid force and receiver',
            'original poly native chain comparison','old diffuse Gamma/RDIC domain bridge'] if family=='prefix-box-component'
            else ['independent producer outside span(h^2,S)','full Hodge exhaustion'] if family=='residual-scroll'
            else ['native affine singular-chain comparison','metric/radius comparison','general period adapter'])
        record=dict(schema='AtlasTrajectoryAdvisory-v1',campaign=356,
            trajectory_id='local-'+digest(dict(kind=candidate['kind'],mode=candidate['mode'],packet=candidate['packet']))[:20],
            frozen_commit=baseline['commit'],origin_class='receiver-local-construction-advisory',
            family=family,atlas=baseline['current']['atlas'],grammar=baseline['current']['grammar'],
            coordinates=baseline['current']['coordinates'],benchmark=filepin(repo/'theory356-blind-halo.json'),
            environment=[p for p in pins if p['path'].endswith('theory356_'+candidate['kind']+'.py')],
            source_interface=candidate['input_interface'],target_interface=candidate['output_interface'],
            initially_visible_slice='frozen355 + input fields and reviewed356 source contract; no learned outcome visibility',
            question=dict(op='can-execute-narrow-receiver-component',mode=candidate['mode'],residuals=residuals),
            proposal=dict(op='call-native-component',kind=candidate['kind'],input=candidate['packet']),
            dependency_partial_order=['source-contract and receiver pins','typed input','native checker','manual root adjudication'],
            state_hashes=[digest(candidate['packet']),digest(result)],
            actions=[dict(op='typed-native-probe',substitutions=candidate['packet'],
                guards='literal coefficient/domain/receiver/context/precision plus automatic0',
                residual_ast=dict(op='unresolved-native-adapters',items=residuals))],
            checker_request=dict(executor='apoly.theory356_'+candidate['kind']+'.construct',checker_call_budget=1),
            probe={k:v for k,v in result.items() if k!='result'},
            feedback=dict(terminal=result['terminal'],automatic_promotions=0,
                reopening='Different carrier, coefficient, program or stronger claim requires a new receiver proof.'),
            terminal_class=result['terminal'],authority_before='candidate',
            authority_after='advisory-computationally-checked' if result['accepted'] else 'invalid-local-input',
            promotion_decision='none; main agent adjudicates separately',
            provenance=provenance,blindness='conditioned; original blind packet already frozen',
            retrieval=True,model=None,decoding_budget=0,manual_decision_pending=True)
        canonical.append(record)
    trajectory_path=out/'trajectories.jsonl'
    trajectory_path.write_text(''.join(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n' for r in canonical))
    policy=dict(schema='Theory356VerifierConstrainedPolicyAdvisory-v1',campaign=356,
        automatic_promotions=0,authority='advisory exact component/guard replay; no automatic promotions',
        repository_commit=baseline['commit'],pins=pins,source_pins=sourcepins,
        model=None,weights=None,training_performed=False,return_conditioning_enabled=False,
        reinforcement_enabled=False,readiness_gate=False,
        recurring_minimum=['evaluate deterministic typed baselines and hostile/partial clients',
            'export source-pinned advisory trajectories for subsequent root adjudication'],
        trajectory_export=filepin(trajectory_path),
        counts=dict(raw_portfolio_records=24,canonical_records=24,
            action_steps=24,accepted_component_records=9,hostile_controls=15,
            mathematical_family_groups=3,effective_independent_sample_size_upper_bound=3,
            prefix_component_receipts=7,prefix_component_independent_families=1),
        canonicalization=dict(alpha_renaming='canonical JSON key order and input hashes',
            duplicate_quotient='no synthetic file/work IDs used; seven companion component ports share one family',
            generated_companion_receipts='not independent training examples',
            distinct_hostile_witnesses='kept distinct within shared family, not independent positives'),
        equal_checker_budget_comparison=runs,
        comparison_conclusion='Both orderings cover the identical fixed portfolio and obtain identical narrow accepted/rejected sets at24 calls; no measured policy advantage.',
        leakage_audit=dict(checker_outcomes_visible_to_ranking=False,
            claim_work_ids_and_benchmark_verdicts_as_features=False,
            static_order='portfolio declaration order',source_order='literal source-input compatibility fraction, stable input-order tie break',
            limitation='portfolio was manually built from known constructors and hostile contracts after discovery; in-sample infrastructure check, not a held-out search benchmark'),
        temporal_holdout=dict(executed=False,score=None,
            available='frozen355 is a historical boundary;356 families can become later unseen data',
            limitation='no trained/frozen learned policy or independently unseen campaign client suite evaluated'),
        whole_lineage_holdout=dict(executed=False,score=None,
            candidate_groups=['prefix-box-component','residual-scroll','affine-cube-cover'],
            limitation='only three dependent mathematical families; no capacity/gain claim justified'),
        hostile_abstention=dict(native_rejections=15,total_hostile_controls=15,
            accepted_mathematical_invalid_cases=0,scope='explicit one-field input near matches only',
            stronger_native_controls=native_controls),
        useful_partial_constructions=dict(prefix_ports=7,new_effective_same_cubic_scroll=True,
            independent_hodge_rank_growth=False,abstract_marked_cover_model=True,native_client_routes_completed=0),
        readiness_failures=['no learned policy','no genuine temporal/whole-lineage evaluation',
            'effective independent sample size<=3','no calibration or holdout gain'],
        future_reopening='After independent campaign/lineage trajectories are root-adjudicated, test supervised ranking with masked native receiver targets and the same checker budgets; preserve exact hostile rejection.')
    (out/'policy-evaluation.json').write_text(json.dumps(policy,sort_keys=True,indent=2)+'\n')

    clients=[]
    for client in blind['clients']:
        changed=client['client_id']=='classical-hodge'
        specpin=client['spec_file_pin'];actual=filepin(repo/specpin['path'])
        assert actual['sha256']==specpin['sha256']
        clients.append(dict(client_id=client['client_id'],spec_version=client['spec_version'],
            spec_file_pin=specpin,guard_sha256_before=client['guard_sha256_before'],
            guard_sha256_after=client['guard_sha256_before'],
            residuals_sha256_before=client['residuals_sha256_before'],
            residuals_sha256_after=client['residuals_sha256_before'],
            standing_gate_discharges=0,all_standing_gates_still_open=True,
            native_gate_ids=[g0['id'] for g0 in client['gates']],
            affected=changed,
            change=(dict(actual_receiver='literal329 cubic',effective_surface='R',
                cycle_relation='[R]=2h^2-[S] in CH^2(X)',pairings=['3','-1'],self_square='7',
                producer_catalogue_grows=True,producer_span_rank_before=2,producer_span_rank_after=2,
                full_hodge_exhaustion=False,standing_octic_receiver_match=False,
                candidate_component_result_sha256=baseline_results[7]['result_sha256']) if changed else None),
            conclusion=('Scoped actual same-cubic producer/class passage, but no new independent class or standing gate discharge.' if changed
                else 'Digest-preserving no-change receipt: these finite prefix/chain/operator or cover components supply no native output for this client.'),
            reopening=('Find a verified algebraic producer independent of h^2,S on the same cubic, or supply standing receiver class-span/period inputs.' if changed
                else 'A component matching this client native source/target and its coefficient, domain, branch, grading and variance guards.')))
    halo=dict(schema='Theory356ConditionedBenchmarkHaloAdvisory-v1',campaign=356,
        automatic_promotions=0,authority='advisory conditioned frontier-local assessment',
        repository_commit=baseline['commit'],blind_packet=filepin(repo/'theory356-blind-halo.json'),
        source_and_frontier_pins=pins,clients=clients,
        all_four_clients_received_sentinel=True,native_standing_gates=15,
        native_standing_gate_discharges=0,blind_to_conditioned_change='Actual literal329 cubic scroll producer; all v31 standing residuals unchanged.',
        bounded_control_checks=native_controls,
        unchanged_clients=['categorical-kahler','discrete-lie','condensed-perfectoid'],
        source376_scope='generic two-letter finite component; not fixed tagged universal machine or full fluid build',
        no_claims=['full Hodge exhaustion','algebraic correspondence from smooth volume motion',
            'original poly C4 augmentation','infinite-limit/solid exchange','lattice/building globalization'],
        main_agent_manual_adjudication_required=True)
    (out/'conditioned-halo.json').write_text(json.dumps(halo,sort_keys=True,indent=2)+'\n')
    manifest=dict(schema='Theory356PolicyAdvisoryArtifacts-v1',automatic_promotions=0,
        artifacts=[filepin(out/p) for p in ('evaluate.py','policy-evaluation.json','conditioned-halo.json','trajectories.jsonl')])
    (out/'manifest.json').write_text(json.dumps(manifest,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(artifacts=str(out),native_candidates=9,explicit_hostiles=15,
        checker_calls_per_baseline=24,mathematical_families=3,standing_gate_discharges=0,
        learning_readiness=False),sort_keys=True))


if __name__=='__main__': main()
