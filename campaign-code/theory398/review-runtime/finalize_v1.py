"""Freeze advisory runtime, honest trajectory metrics and conditioned halo receipts."""
from runtime_review_v1 import *

def main():
    cp,rows,cap,cfg,old=load()
    runtime=json.loads((D/'runtime-results-v1.json').read_text())
    ev=json.loads((D/'trajectory/evaluation-v1.json').read_text())
    search=json.loads((D/'search-results-v1.json').read_text())
    assert runtime['status']==ev['status']==search['status']=='PASS'
    n=cfg['native_composition_extension']
    actual=json.loads((D/'search-outputs/info.json').read_text())['output']['result']['native_composition_extension']
    assert (actual['inherited_rules'],actual['inherited_interfaces'],actual['current_entrypoint_rule_union'],actual['current_entrypoint_interface_union'])==(427,439,430,440)
    counts=dict(local_supporting_engine_rules=25,local_supporting_engine_interfaces=33,
        inherited_Source_rules=427,inherited_Source_interfaces=439,
        current_entrypoint_rule_union=430,current_entrypoint_interface_union=440)
    native=save('native-api-review-v1.json',dict(schema='Theory398NativeAPIReview-v1',status='PASS',
        automatic_promotions=0,**counts,new_native_rules=0,new_native_interfaces=0,
        frozen_configuration=cap['current_search'],frozen_manual=cap['current_manual'],
        actual_dispatch_info=pin(D/'search-outputs/info.json'),
        supporting_engine_count=pin(D/'search-outputs/supporting-engine-counts.json'),
        declared_native_admission=n['admission'],new_service_contracts=pin(cp),
        current_receiver_scope='Two Python checked-instance candidates operate on literal cellular coefficients and a fixed five-scale interval certificate. Neither is a Source native rule, geometric benchmark map, universal trace or new category adapter.',
        unchanged_engine_receipt='Current Source427/439 and Euler union430/440 are read from actual frozen397 frontend info; supporting25/33 counted from instantiated engine. Their execution kernels are unchanged. No replay of prior mathematics or new native admission.',
        code_dependencies=[pin('apoly/current_atlas_search_389.py'),pin('apoly/theory368_search.py'),pin('apoly/theory389_interval_native.py')]))
    evaluation=pin(D/'trajectory/evaluation-v1.json')
    scope=save('trajectory/scope-qualification-v1.json',dict(schema='Theory398TrajectoryScopeQualification-v1',
        status='PASS',automatic_promotions=0,affected_field='explicit_runtime_counts_and_terminal_display',
        evaluation=evaluation,frozen_arithmetic_or_traces_changed=False,native_api_review=native,**counts,
        current_receiver_scope='Validated refers to the declared local cellular cycle or requested rational family fibre. Useful partials retain missing singular/cup adapters or original-law parameter identity; the seventh-residue obstruction remains. Benchmark native targets and unavailable families produce only finite-slice bounded states. No Source composition or Hodge/solid bridge is inferred.'))
    useful={k:sum(o['terminal_class']=='useful-partial' for o in v['outcomes']) for k,v in ev['policy_results'].items()}
    qual=save('trajectory/publication-qualification-v1.json',dict(schema='Theory398TrajectoryPublicationQualification-v1',
        status='PASS',automatic_promotions=0,raw_evaluation=evaluation,scope_qualification=scope,
        evaluation_and_traces_unchanged=True,training_effective_sample_size=0,useful_partials_by_policy=useful,**counts))
    suite=save('trajectory/published-suite-v1.json',dict(schema='Theory398PublishedTrajectorySuite-v1',
        frozen_suite=ev['frozen_suite'],evaluation=evaluation,canonical_trajectories=ev['canonical_trajectories'],
        frozen_before_execution=True,evaluation_added_as_external_receipt=True,automatic_promotions=0))
    card=save('trajectory/model-card-v1.json',dict(schema='Theory398TrajectoryModelCard-v1',status='PASS',
        model='none; deterministic exact-schema forward/reverse ordering',automatic_promotions=0,
        evaluation=evaluation,frozen_suite=ev['frozen_suite'],published_suite=suite,trace_index=ev['canonical_trajectories'],
        raw_records=42,canonical_records=21,independent_mathematical_families=6,
        executed_mathematical_families=2,actual_checker_calls=24,action_steps=24,
        duplicate_quotient=dict(two_policy_outcomes_per_state=2,mathematical_training_families=2,
            companion_outputs_not_independent=True),
        origin_classes=['conditioned-symbolic-runtime-evaluation'],training_effective_sample_size=0,
        training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,
        return_conditioning=False,ranking_gain_claimed=False,weights_created=False,
        selection_features=['exact source schema','visible contracts','declared stable order','checker budget'],
        excluded_features=['outcome label','authority metadata','work number','benchmark verdict','file path'],
        per_policy_metrics=dict(cases=21,allocated_checker_budget=20,actual_checker_calls=12,
            validated_local_routes=6,useful_partial_constructions=3,guard_rejected_hostiles=3,
            bounded_states=9,successful_local_or_partial_calls=9,valid_action_rate='9/12',
            useful_result_first_call=1,hostile_guard_retention='3/3',
            top_k_action_recovery='Not meaningful: only one eligible action per executed input sort',
            benchmark_complete_routes=0,portfolio_executed_families=2),
        temporal_holdout=ev['temporal_holdout'],whole_lineage_holdout=ev['whole_lineage_holdout'],
        leakage_audit=ev['leakage_audit'],comparison_limit=ev['comparison_limit'],
        manual_usefulness='Local cycle, coefficient and family-certificate outputs are useful under retained guards; root retains sole mathematical admission.'))
    blind=json.loads((R/'campaign-code/theory398/blind/questions-v1.json').read_text())
    geometry='campaign-code/theory398/geometry/'
    analytic='campaign-code/theory398/analytic/'
    root='campaign-code/theory398/root/'
    evidence={
      'classical-hodge':[geometry+'k3-eligible-elliptic-donor-v1.json',geometry+'geometry-derivations-v1.md',
          'campaign-code/theory398/review-geometry/advisory-packet-v1.json'],
      'categorical-kahler':[geometry+'per-test-results-v1.json',geometry+'geometry-derivations-v1.md',
          'campaign-code/theory398/review-geometry/advisory-packet-v1.json'],
      'discrete-lie':[root+'arithmetic-smith-transfer-v1.json',root+'chow-adjoint-span-v1.json',
          root+'arithmetic-flow-and-chow-derivations-v1.md',
          'campaign-code/theory398/review-integral-root/advisory-packet-v1.json'],
      'condensed-perfectoid':[analytic+'primary-proofs-v1.md',analytic+'per-test-results-v1.json',
          'campaign-code/theory398/review-analytic/advisory-packet-v2.json']}
    findings={
      'classical-hodge':dict(
        changed='Literal K3 now has degree6 resolved product support, actual elliptic quotient maps, nonzero differential trace and perfect kernel ch2. The compatible E+ times Eomega donor gives T rank4, rho18 and a two-dimensional rational Hodge-Hom space represented by two cycles.',
        trigger='Actual algebraic correspondence with nonzero transcendental action supplies a previously missing local producer; exact rho18 sharpens the unchanged eighteen-independent-primitive-row target to an obstruction on this surface.',
        guards=['Changed eligible donor is distinct from original E0^512.','Primitive NS rank17 cannot silently stand for the original eighteen-row Picard19 receiver.','No Ext2 bound, ordered integral Pham marking, full prescribed components or KS normalization is inferred.'],
        residual='Local algebraic producer supplied; complete standing target, full cycle-class/filtered-period square and original prescribed receiver remain open.',
        reopening='Compute ordered integral period/divisor and polarization data for the new donor; explicitly formulate a17-row target, or supply an actual Picard19 carrier for the unchanged18-row source.'),
      'categorical-kahler':dict(
        changed='Actual Blaschke Fourier Gram is (-1/4)^|i-j| and determinant(15/16)^4 under uniform source measure; J/2 weighting makes it identity. Changed compact P1 times A5 is Hamiltonian, closed and spin, with fixed components inducing pi1 isomorphisms.',
        trigger='Concrete changed Hamiltonian carrier satisfies moment-Lagrangian source hypotheses; density-sensitive Fourier Gram supplies a receiver-local comparison input.',
        guards=['Circle action is on the added P1 factor, not abelian translation.','Original normal frame, all six same-energy terms and Floer response/continuation adapter remain absent.','Uniform and Jacobian-weighted Gram are different receiver choices.'],
        residual='Source hypotheses and finite Gram available; original off-diagonal response, native categorical arrow, same-object transport and nonlinear moment identities remain open.',
        reopening='Transport original Fourier normal frame with explicit density and full Gram and construct a Floer response adapter on the actual changed carrier.'),
      'discrete-lie':dict(
        changed='Actual22-by31 augmented Fox complex contracts19 unit pairs integrally while preserving diagonal5,5,15 and9 free H2 columns. Transferred120 actions carry all14400 pair homotopies and28800 generator coherence checks. Actual arithmetic character reaches a three-dimensional exponent5 Chow submodule on J11 cubed through proper-push matrix-unit correspondences.',
        trigger='Original arithmetic coefficient complex now has explicit integral homotopy-coherent reduction; changed actual Chow producer supports the full SL2 adjoint module.',
        guards=['13924 transferred pair defects are nonzero: reduced action is coherent, not strict.','Augmented cellular action is distinct from unaugmented group-ring Fox data and based nonabelian maps.','Additive correspondences on J11 cubed are not a physical group action, original H1/cup/Bockstein realization, measurable boundary map or building.'],
        residual='Concrete augmented coefficient comparison and changed Chow representation available; native registered full chain-map target, measurable boundary, apartment gluing and rigidity hypotheses remain open.',
        reopening='Supply original based/unaugmented producer and coherent chain comparison or a genuine boundary/building receiver; retain stabilizers, finite-field coefficients and Chow correspondence variance.'),
      'condensed-perfectoid':dict(
        changed='Explicit strong deformation retract of the common-denominator uniform-tail I-adic c0 cone onto [E to delta E] retains both kernel and cokernel; same-row xi to xi^3 Frobenius has nonzero transition commutator.',
        trigger='Two-degree cohomology-preserving completion construction supplies a local receiver; the computed Frobenius commutator locates the missing compatibility instead of deleting H^-1.',
        guards=['Uniform-in-tail I-adic seminorm topology is required; coordinate-product topology makes summation discontinuous.','Vertical naturality requires continuous maps commuting with delta.','No full Witt F/V totalization, compact-section source map, solid tensor/limit exchange or perfectoid descent supplied.'],
        residual='Local topological cone equivalence available; original finite-free condensed comparison, solid base change, completed tensor/limit and global perfectoid realization remain open.',
        reopening='Construct an h-changing Frobenius or corrected transition square and full F/V/restriction totalization with the original completed solid topology.' )}
    clients=[]
    for c in blind['clients']:
        k=c['client_id'];f=findings[k]
        retrieval=json.loads((D/'search-outputs'/(k+'.json')).read_text())['output']['result']['reviewed_frontier']
        clients.append(dict(schema='SentinelDelta-v1',client_id=k,baseline_spec=c['spec'],
            baseline_spec_internal_digest=c['spec_internal_digest'],reason_affected=f['trigger'],
            changed_typed_inputs=f['changed'],blind_result='All exact standing gates open; frozen blind packet predates398 primary work.',
            conditioned_result=f['residual'],guards=f['guards'],
            normalized_residuals_before=c['normalized_residuals_before'],
            normalized_residuals_after=c['normalized_residuals_before'],
            hard_obligations=[dict(o,status='open') for o in c['hard_obligations']],
            hard_gates_closed=0,local_progress_does_not_close_parent=True,
            evidence=[pin(p) for p in evidence[k]],reviewed_search=pin(D/'search-outputs'/(k+'.json')),
            retrieved_top_ids=[m['id'] for m in retrieval['matches']],
            qualified_query_scope='Actual frozen397 backend; primary398 improvements are independently reviewed written mathematics and proposed checked services, not yet-public search outputs.',
            native_checker_calls=0,automatic_promotions=0,reopening_condition=f['reopening']))
    halo=save('conditioned-halo-v1.json',dict(schema='Theory398ConditionedBenchmarkHalo-v1',campaign=398,
        role='Fresh conditioned sentinel and skeptical runtime reviewer',status='PASS',automatic_promotions=0,
        blind_packet=pin('campaign-code/theory398/blind/advisory-packet-v1.json'),
        frozen_configuration=cap['current_search'],frozen_manual=cap['current_manual'],
        search_results=pin(D/'search-results-v1.json'),clients=clients,hard_gates=15,hard_gates_closed=0,
        all_four_clients_received_fresh_conditioned_pass=True,advisory_only=True,
        native_admissions=0,whole_parent_closures=0,
        search_feedback='Exact retained ID retrieves its intended record first. Broad queries frequently rank older cross-line records above the newest receiver; absence from four displayed matches is not absence from the atlas. Frozen397 data cannot expose unpublished398 records.',
        authority='Each new local producer remains under its independently reviewed coefficient/domain/receiver guards. Root is sole authoritative integrator.'))
    effort=save('effort-v1.json',dict(schema='Theory398RuntimeEffort-v1',substantive_review_units=20,
        protected_paper_to_execution_units=0,estimated_retrospectively=True,
        components=dict(candidate_contract_and_semantic_review=4,strict_runtime_controls=5,
            trajectory_environment_and_holdout_evaluation=5,conditioned_four_client_mathematics=4,
            actual_backend_and_native_scope=2),
        explanation='No duplicate literature execution credit: this role independently tests current paper-derived results and contracts already consumed by primary lanes. Serialization/admin excluded.',automatic_promotions=0))
    review=save('review-v1.json',dict(schema='Theory398CandidateRuntimeAdmissionReview-v1',status='PASS',
        automatic_promotions=0,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0,
        inherited_service_count=198,proposed_service_count=200,total_services=200,new_services=2,
        new_native_rules=0,new_native_interfaces=0,inherited_Source_rules=427,inherited_Source_interfaces=439,
        current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,
        proposed_service_registry=pin(D/'proposed-service-registry-v1.json'),reviewed_contracts=pin(cp),
        frozen_configuration=cap['current_search'],frozen_manual=cap['current_manual'],baseline_commit=cap['repository_commit'],
        input_pins=pin(D/'input-pins-v1.json'),runtime_results=pin(D/'runtime-results-v1.json'),
        prospective_case_count=33,case_status_counts=runtime['status_counts'],raw_parser_controls=12,
        altered_dependency_controls=24,public_unadmitted_controls=2,
        native_api_review=native,trajectory_evaluation=evaluation,trajectory_qualification=qual,
        model_card=card,conditioned_halo=halo,source_effort=effort,
        harness_correction=pin(D/'runtime-harness-correction-v1.json'),
        additive_continuation=pin(D/'complete_runtime_v2.py'),
        root_adoption_required=True,mathematical_admission_boundary='PASS certifies tested dispatch, exact schemas, pinned dependencies and retained semantic guards. Primary independent mathematics is referenced separately; this review does not itself promote any theorem, native port or public service.',
        guards=['Integral linking returns exact cellular coordinates; retained CW geometry and original fine cup are separate.',
            'Five-scale certificate matches requested rational regular values, not their identity with original-law exact parameters; seventh residue differs.',
            'All198 inherited rows preserved field-for-field; only root may admit the2 proposed new rows.',
            'Two symbolic policies have no genuine multi-action ranking choice in this slice; training ESS0 and readiness closed.']))
    save('advisory-packet-v1.json',dict(schema='Theory398RuntimeAdvisoryPacket-v1',status='PASS',
        review=review,conditioned_halo=halo,trajectory=evaluation,effort=effort,
        automatic_promotions=0,root_adoption_required=True,owned_directory=str(D.relative_to(R))))
    print('FROZEN runtime review, trajectory qualification/model card, conditioned4-client halo; all15 gates remain open')

if __name__=='__main__':main()
