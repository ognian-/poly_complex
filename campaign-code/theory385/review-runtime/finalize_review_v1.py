"""Seal independent runtime evidence after actual public checks complete."""
from runtime_common_v1 import *
from collections import Counter
import argparse

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);ap.add_argument('--current-selected');args=ap.parse_args()
    installation=read(HERE/'public-installation/receipt-v1.json'); trajectory=read(HERE/'trajectory/evaluation-v1.json')
    boundary=read(HERE/'boundary/receipt-v1.json'); dependencies=read(HERE/'dependency-preflight-v1.json')
    nested=read(HERE/'nested-stein-boundary-v1.json'); services=read(HERE/'service-checks-v1.json')
    returned_prefix=read(HERE/'returned-prefix-checks-v1.json');assert returned_prefix['status']=='PASS'
    assert all(x['status']=='PASS' for x in (installation,trajectory,boundary,dependencies,nested,services))
    assert installation['configuration']==pin(args.config)
    traces=[json.loads(line) for line in (HERE/'trajectory/trajectories-v1.jsonl').read_text().splitlines()]
    write(HERE/'trajectory/model-card-v1.json',dict(schema='AtlasTrajectorySynthesisAdvisoryModelCard-v1',status='EVALUATION-ONLY',
        evaluation=pin(HERE/'trajectory/evaluation-v1.json'),trained_model=None,weights=None,training_effective_sample_size=0,
        raw_records=len(traces),canonical_records=trajectory['canonical_execution_count'],
        mathematical_service_families=trajectory['canonical_mathematical_families'],missing_producer_control_families=1,
        independent_training_families=0,action_steps=sum(len(t['trace']) for t in traces),
        duplicate_quotient_sizes=trajectory['duplicate_quotient_sizes'],origin_classes=['fresh-conditioned-runtime-review'],
        temporal_holdout=trajectory['temporal_holdout'],whole_lineage_holdout=trajectory['whole_lineage_holdout'],
        leakage_audit=trajectory['leakage_audit'],symbolic_equal_checker_budget=trajectory['policy_results'],
        no_learned_ranking_gain_claimed=True,readiness_gate=False,return_conditioning=False,reinforcement_training=False,
        external_large_artifacts=[],automatic_promotions=0))
    native=[pin(p) for p in ['apoly/checked_source_service.py','apoly/policy_bound_search.py','apoly/theory368_search.py']]
    # Previous review pins are necessary inputs to the current unchanged-runtime
    # claim. They are compared without re-executing any inherited selector.
    old=read('campaign-code/theory384/review-runtime/review-v1.json')
    assert native==old['unchanged_native_runtime']['files_byte_identical_to_baseline']
    frozen=read(HERE/'trajectory/frozen-v1.json'); selected=read(frozen['root_selected'])
    current_selected=frozen['root_selected']
    if args.current_selected:
        revised=read(args.current_selected)
        assert {r['id'] for r in selected['records']}=={r['id'] for r in revised['records']}
        previous={r['id']:r for r in selected['records']}
        changed=[]
        for r in revised['records']:
            prior=previous[r['id']]
            keys=set(r)|set(prior)
            differences=[k for k in keys if r.get(k)!=prior.get(k)]
            assert set(differences)<= {'source_action_results'}, (r['id'],differences)
            if differences:changed.append(dict(record=r['id'],changed_fields=differences))
        current_selected=pin(args.current_selected)
        write(HERE/'selected-reference-update-v1.json',dict(schema='Theory385RuntimeSelectedReferenceUpdate-v1',status='PASS',
            initial=frozen['root_selected'],current=current_selected,changes=changed,
            root_explanation=pin('campaign-code/theory385/root/source-association-correction-v1.json'),
            mathematical_statements_guards_and_callable_services_unchanged=True,public_execution_replay_required=False,
            reason='Only local geometry source-action provenance ordinal links changed; root service records, registry, admission and configuration are byte-identical',automatic_promotions=0))
        selected=revised
    selected_ids={r['id'] for r in selected['records']}
    blind=read('campaign-code/theory385/blind/advisory-v1.json')
    relevant={
        'classical-hodge':['t385-geometry-K3-exact-Clifford-component','t385-geometry-K3-pure-algebraic-cap-obstruction','t385-CM11-higher-cycle-projector-and-specialization-jump'],
        'categorical-kahler':['t385-sevenary-coherence-and-coefficient-local-carrier','t385-projective-full-jets-signature-and-hsi-congruence','t385-validated-transition-swept-prism-and-forcing-face'],
        'discrete-lie':['t385-sl3-integral-transpose-and-valued-framing-functor','t385-analytic-refining-Dirac-relative-CP'],
        'condensed-perfectoid':['t385-CM-full-GQ3-normalizer-descent','t385-CM-reduced-solid-Roos-comparison']}
    comments={
        'classical-hodge':'The Clifford checker supplies exact rational matrices and a constructed nineteen dimensional kernel subspace; full kernel equality uses the separate source argument. No cap perfect complex or original H1 source is produced. The written polarization projector is an H2 result.',
        'categorical-kahler':'New separately callable seventh comparison, mixed jets and initialized prism receivers retain coefficients and branch/address guards. These bounded clients do not construct the full original higher functor or native higher filler.',
        'discrete-lie':'Cyclic coefficient multiplication by seven and the retained cocharacter/frame/reference lattice are distinct from full building coinvariants and the original Q2 receiver. Finite Dirac return retains its own metric and domain guards.',
        'condensed-perfectoid':'The finite monomial prefix service is separate from written full Galois and reduced Solid_R arguments. It does not compute an infinite Witt/analytic Ainf limit or supply the original ComparisonNerve native producer.'}
    clients=[]
    for c in blind['clients']:
        key=c['client_id'];assert set(relevant[key])<=selected_ids
        clients.append(dict(client_id=key,client_spec=c['client_spec'],spec_version=c['spec_version'],named_gates=c['named_gates'],
                            selected_records=relevant[key],conditioned_finding=comments[key],native_gate_status='unchanged missing-native producer gates',
                            deep_attack_claimed=False,deep_gate_discharge_claimed=False,native_source_instances_added=0,
                            scope='Fresh runtime/admitted-interface conditioned sentinel only; mathematical frontier adjudication belongs to root',
                            reopen_on='Actual typed original receiver producer or explicit compatible adapter with guards discharged',automatic_promotions=0))
    write(HERE/'conditioned-halo-v1.json',dict(schema='Theory385RuntimeConditionedFourClientSentinel-v1',status='PASS-ADVISORY',
        blind=pin('campaign-code/theory385/blind/advisory-v1.json'),selected=current_selected,registry=installation['registry'],clients=clients,
        current_receivers=4,native_rules=427,native_interfaces=439,unaffected_native_gate_receipts=4,native_search_replayed=False,automatic_promotions=0))
    partials=[]
    for case in read(HERE/'case-freeze-v1.json')['cases']:
        if case['expected_terminal'] in ('useful-partial','invalid') and case['expected_status']=='checked':
            path=HERE/'public-installation'/(case['id']+'--typed-schema-then-id-stdout.json')
            envelope=read(path);output=envelope['output']
            partials.append(dict(case=case['id'],transport_status=envelope['status'],nested_status=output.get('status'),
                                 terminal_class=case['expected_terminal'],output=pin(path)))
    write(HERE/'partial-status-boundary-v1.json',dict(schema='Theory385CheckedOuterStatusBoundary-v1',status='PASS',cases=partials,
        interpretation='Checked is an invocation/schema result. No-certificate is an invalid nested construction; retained stopped producer histories and unresolved brackets remain partial.',automatic_promotions=0))
    count=installation['actual_new_service_invocations']+boundary['actual_public_calls']+1
    review=dict(schema='Theory385IndependentRuntimeReview-v1',status='PASS',authority='Fresh bounded independent runtime advisory; root alone integrates mathematics',
        automatic_promotions=0,baseline=pin('theory385-baseline.json'),configuration=installation['configuration'],registry=installation['registry'],
        root_admission=installation['root_admission'],root_selected=installation['root_selected'],root_assembly=installation['root_assembly'],
        current_root_selected=current_selected,
        current_selected_reference_update=pin(HERE/'selected-reference-update-v1.json') if args.current_selected else None,
        new_services_tested=18,all_services_discovered=88,inherited_service_records_unchanged=70,inherited_service_replays=0,
        actual_public_invocations=count,public_invocation_breakdown={'trajectory_execute_calls':installation['actual_new_service_invocations'],
            'transport_execute_calls':boundary['actual_public_calls'],'discovery_calls':1,'isolated_dependency_load_controls_excluded':True,'candidate_nested_controls_excluded':8},
        all_new_positive_changed_hostile_cases_pass=True,dependency_pins_verified=True,all532_analytic_dependencies_preflighted=True,
        public_installation=pin(HERE/'public-installation/receipt-v1.json'),service_checks=pin(HERE/'service-checks-v1.json'),
        transport_boundary=pin(HERE/'boundary/receipt-v1.json'),dependency_preflight=pin(HERE/'dependency-preflight-v1.json'),
        nested_stein_boundary=pin(HERE/'nested-stein-boundary-v1.json'),explicit_partial_guards=pin(HERE/'partial-status-boundary-v1.json'),
        returned_prefix_exact_reconstruction=pin(HERE/'returned-prefix-checks-v1.json'),
        conditioned_halo=pin(HERE/'conditioned-halo-v1.json'),trajectory_evaluation=pin(HERE/'trajectory/evaluation-v1.json'),
        trajectory_summary={'raw_cases':trajectory['raw_case_count'],'raw_traces':trajectory['raw_trace_count'],
            'canonical_cases':trajectory['canonical_execution_count'],'mathematical_service_families':trajectory['canonical_mathematical_families'],
            'service_interfaces':18,'training_effective_sample_size':0,'trained_model':False,'readiness':False,
            'temporal_holdout':'UNSCORED','whole_lineage_holdout':'UNSCORED','learned_ranking_gain_claimed':False},
        transport_limits=boundary['limits'],finite_budgets={r['service']:{k:r[k] for k in ('max_input_bytes','timeout_seconds')} for r in read(HERE/'trajectory/environment-v1.json')['services']},
        unchanged_native_runtime={'files_byte_identical_to_baseline':native,'rules':427,'interfaces':439,'new_rules':0,'new_interfaces':0,
            'old_native_port_promotions':0,'selector_replay':False,'reason':'Inherited service records and native owner bytes unchanged'},
        authority_boundaries={'Stein':'Separately callable service executes actual local two-rule ObjectRegistry/SearchEngine AST; external product law is a premise and global default native counts are unchanged',
            'geometry':'Constructed nineteen dimensional kernel subspace and temporary archive digest only; full equality is separate source mathematics; no cap perfect complex',
            'integral':'Root-normalized outputs explicitly correct Stokes degree, negative-axis contraction and cyclic-coefficient/framing scope',
            'prismatic':'Finite characteristic-three monomial prefix; reduced solid realization and infinite nonvanishing are separate written arguments'},
        read_only_boundary={'shared_evidence_mutated':False,'forged_admission':False,'all_declared_execution_pins_rechecked':True,
            'observed_flags':'Every public envelope reports zero promotions, atlas_mutated false and native_source_port false',
            'geometry_source_inspection':'TemporaryDirectory receives matrix archive; positive/changed executions retain digest only',
            'filesystem_syscall_monitoring_claimed':False},
        estimated_substantive_effort={'unit':'estimated substantive review and implementation; not elapsed time','total':'4','paper_to_execution':'0','trajectory_included':'1.5'},
        recurrent_lane_receipt={'runtime_and_trajectory':'Fresh public positive/changed/hostile runs, parser controls, canonical full-input/trace export and two equal-budget symbolic policies ran',
            'benchmark_halo':'Four fresh conditioned runtime/interface sentinel receipts; prior blind packet retained; no deep-gate claim',
            'corpus':'No-op in runtime role; exact-source and adapter-reader work belongs to separate sealed review lanes',
            'inherited_services_and_native_selector':'No-op because dependencies and inherited registry prefix were unchanged',
            'training_RL_and_return_conditioning':'No-op: no learned policy, ESS zero, holdouts unscored, readiness false',
            'manual_publication':'Root owns literal current manual/config publication checks'},
        remaining_debt=['Root adjudication remains the only mathematical promotion boundary',
            'No raw intermediate native source may be injected; source-law integrity digest is not a physical-law certificate',
            'All four original native benchmark producer gates remain outside this eighteen-service slice',
            'No learned ranking, temporal generalization, whole-lineage gain or impossible-route claim'])
    write(HERE/'review-v1.json',review)
    text=f'''# Independent Theory385 runtime and trajectory review

The admitted public dispatcher passed {count} actual invocations: {installation['actual_new_service_invocations']} trajectory calls, {boundary['actual_public_calls']} changed-interface transport controls, and one discovery call. The eighteen new interfaces are present; the inherited seventy registry objects are unchanged and were not executed. This packet is advisory. Root alone adjudicates mathematics and atlas admission.

All 532 analytic dependency entries were observed in the actual outer dispatcher load and verified by size and SHA-256. Each individually altered digest was rejected by the real read_pin verifier. A separate in-memory stale nested-engine pin caused real load() rejection before any child execution. No shared evidence was edited and no admission was forged. The nested Stein engine itself pins only its own implementation, so the complete outer preflight remains essential.

The Stein service executes the actual ObjectRegistry/SearchEngine with one explicit nested AST, two local rules and one local interface. The global 427 rules and 439 interfaces remain unchanged. Fresh controls rejected raw intermediate injection, edited histories, shared families, unsupported physical independence, malformed producer schemas, changed observer roles and Boolean feature counts. A one-checker budget retained one partial source construction and no certificate. Named disjoint coordinates retain an external product-fair-bit law premise. Digest integrity does not establish a stochastic law.

Outer checked means the admitted invocation returned its output schema. The shared-family and malformed-source probes return checked outside and no-certificate inside. Stopped Gamma and Stein producers retain deterministic fallbacks and unconditional error; they do not certify successful draws. The unresolved angular bracket is a partial construction without certified descent. Full supplied nested input, events, residuals and state hashes are retained in canonical trajectories.

The integral wrapper corrects the form degree on the singular three-prism, chooses a genuinely negative character axis, and supplies no contraction for the trivial character. The shifted-axis test uses index two. Transpose kernel/image/cokernel fields explicitly describe multiplication by seven on the supplied cyclic coefficient, with the cocharacter, frame and reference lattice retained as extra data. These checks do not compute the full original building coinvariant module.

The geometry wrapper writes its archive inside a TemporaryDirectory and returns only the digest. Public outputs state a constructed nineteen dimensional kernel subspace. Full-kernel equality still requires the separately reviewed source commutant argument, and no algebraic cap perfect complex is manufactured. The finite CM monomial service does not compute an infinite solid or Witt limit.

The trajectory lane exported {trajectory['raw_case_count']} canonical receiver cases and {trajectory['raw_trace_count']} actual policy traces, grouped into ten mathematical service families plus one missing-producer control. Two symbolic policies use the same one-outer-checker budget, with nested checker costs counted separately. Exact schemas largely determine the action. This is a deterministic execution and guard-retention evaluation, with no learned ranking gain. Training ESS is zero, temporal and whole-lineage holdouts are unscored, and readiness for return conditioning or reinforcement learning is false.

Four conditioned runtime sentinels preserve the current original native producer gates. They compare admitted interfaces and root-selected records to the prior blind packet; no benchmark deep-gate discharge is claimed. The corpus lane is handled by the other sealed review roles. No inherited-service mathematical replay, native selector replay, training, or authoritative mutation was performed by this reviewer.

Transport limits remain explicit. Public JSON decoding uses the final occurrence of a duplicate key before passing canonical input to strict child parsers; a child duplicate-key check is not a public guarantee. Original byte limits are checked before decoding. Declared timeouts are inspected; no actual elapsed timeout is fabricated. No filesystem syscall monitoring or universal parser-depth guarantee is claimed.

The strongest next runtime frontier is a genuinely supplied original receiver/native producer with its complete dependency and coefficient/domain guards. That producer would justify a new typed route and a new benchmark pass. Existing separately callable instances and written results do not close their broader parents.
'''
    (HERE/'fullreview-v1.md').write_text(text)
    files=[pin(p) for p in sorted(HERE.rglob('*')) if p.is_file() and p.name!='seal-v1.json' and '__pycache__' not in p.parts and p.suffix!='.log']
    write(HERE/'seal-v1.json',dict(schema='Theory385IndependentRuntimeSeal-v1',status='SEALED-ADVISORY-PASS',review=pin(HERE/'review-v1.json'),
        pins=files,pinned_files=len(files),automatic_promotions=0,native_ports=0,authoritative_mutations=0,
        estimated_substantive_effort=review['estimated_substantive_effort']))
    print(json.dumps(dict(status='PASS',public_invocations=count,files=len(files),review=pin(HERE/'review-v1.json'),seal=pin(HERE/'seal-v1.json'))))

if __name__=='__main__':main()
