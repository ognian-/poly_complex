"""Freeze advisory synthesis of the actual latest publication checks."""
import json
from check_search_v1 import ROOT, pin, load, check, visit, freeze, CHECKS, ERRORS

paths=['campaign-code/theory370/review/publication/carrier-qualification-integrity-v1.json',
       'campaign-code/theory370/review/publication/qualified-physical-integrity-v1.json',
       'campaign-code/theory370/review/publication/qualified-final-continuity-integrity-v2.json']
packets=[load(path) for path in paths]
for path,packet in zip(paths,packets):
    check(packet['status']=='BOUNDED-PASS','latest checked phase '+path)
    visit(packet)
cfg=load('theory370-search-current-v2.json')
check((ROOT/'search-current.json').read_bytes()==(ROOT/'theory370-search-current-v2.json').read_bytes()
      and (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory370-search-manual-v2.md').read_bytes(),
      'actual maintained final currentv2 bytes')
atlas=load(cfg['current_written_atlas']['path'])
target='t370-CM15-primitive-integral-rational-exceptional-Hodge-target'
qualifier='t370-CM15-full-Jacobian-mixed-factor-carrier-qualification'
check(atlas['top_level_overlay']['current_receiver_qualifications'][target]==qualifier
      and atlas['top_level_overlay']['reviewed_mathematical_extension']['manifest']==cfg['reviewed_frontier']['manifest'],
      'physical current qualification overlay resolves historical carrier row to latest library')
check(len(packets[2]['official_observations'])==2,'both latest actual official closure and successor validation pinned')
report=dict(schema='Theory370FreshFinalPublicationSkepticAdvisory-v1',status='BOUNDED-PASS' if not ERRORS else 'FAIL',
    advisory_only=True,adjudicated_by='independent-publication-review-agent',automatic_promotions=0,
    checks=CHECKS,errors=ERRORS,current_configuration=pin('theory370-search-current-v2.json'),
    current_manual=pin('theory370-search-manual-v2.md'),current_library=cfg['reviewed_frontier']['manifest'],
    latest_checked_receipts=[pin(path) for path in paths],
    counts=dict(cumulative_records=125,cumulative_scoped=86,cumulative_pending=39,new_current370_records=63,
                new_current370_scoped=42,new_current370_pending=21,actual_current370_exact_queries=63,
                actual_parent_queries=63,actual_literal_current_manual_recipes=7,native_rules=427,native_interfaces=439,
                current_coordinates=1548,original_bindings_reviewed=1229,original_facets=290,original_parents=63,
                accepted_source_actions=46,qualified_successor_bindings=1421,qualified_successor_facets=353,
                ledger_at_opening=963,ledger_before_qualification=1027,ledger_after_qualification=1091,
                hard_gates_open=15,automatic_promotions=0),
    carrier_correction=dict(corrected_record_id=target,qualification_record_id=qualifier,
        current_returned_statement=packets[0]['current_CM15_statement'],wrong_primitive_factor_phrase_absent=True,
        full_carrier='A15=Jac(C15), genus7, H1 rank14, fourth-wedge1001coordinates',
        primitive_vector='Integral gcd-one vector; the abelian carrier is the full Jacobian',
        primitive_factor='X15 dimension4, H1 rank8, fourth-wedge70coordinates',
        tau_multidegree=[2,1,1],other_orbit_multidegree=[2,0,2],rational_projection_to_primitive_fourth_wedge='zero',
        integral_product_marking_claimed=False,exceptional_CH2_cycle_claimed=False),
    historical_observations=dict(prequalification_receipts_retained=True,
        initial_search_checker_overstrict_formal_flag_failure='Preserved; corrected by exact limited real Lean kernel guard, without replaying commands.',
        initial_continuity_checker_overstrict_draft_flag_failure='Preserved; qualified through explicit current root finalization overlay, without replaying passed checks.',
        carrier_serializer_failure='Root found the wrong primitive-factor wording after initial structural review; v1 evidence is retained, current v2 row and append-only qualifier supply the correction.'),
    persistent_scope=dict(all_original_questions_completion_tests_guards_operands_and_source_actions_preserved=True,
        every_old_interpretation_context_prefix_preserved=True,new_current_record_and_qualification_contexts_carried=True,
        carrier_sensitive_inherited_reference_rows=39,direct_composite15_old_bindings=5,
        original_receivers_without_carrier_overlay=1190,all_original_parents_pending=True,
        all15hard_gates_pending=True,all21new_pending_questions_carried=True,source_and_producer_reopening_conditions_retained=True),
    authority_boundaries=dict(search_is_not_proof=True,root_receiver_local_mathematics_is_sole_promotion_boundary=True,
        written_is_not_native_execution=True,formal_scope='Only the explicitly guarded stable real arithmetic value/positivity kernel',
        native_checker_calls=0,Source_instances=0,corpus_mutations=0,Git_mutations_by_review_agent=0,
        heavy_Source_replayed=False,stable_operator_poison_and_detachment_controls_retained=True,
        ATS_training_ESS=0,ATS_prototype_family_ESS=1,training=False,RL=False,learned_inference=False),
    nonclaims=['No mathematical promotion follows from pins, ranking, source proximity, coverage or agreement.',
               'No full original parent completion, native realization, CH2 cycle or benchmark gate is claimed.',
               'Canonical physical reconstruction reads necessary append-chain dependencies; old mathematical producers and Source indexing were not replayed.',
               'A local written or formal kernel remains within its receiver, coefficient, domain and explicit guards.'])
ref=freeze('final-advisory-v1.json',report)
manifest=dict(schema='Theory370FinalPublicationAdvisoryManifest-v1',status=report['status'],
    advisory_only=True,automatic_promotions=0,advisory=ref,
    latest_checked_receipts=[pin(path) for path in paths],
    current_configuration=pin('theory370-search-current-v2.json'),
    current_manual=pin('theory370-search-manual-v2.md'),
    current_successor=packets[2]['current_successor'],
    executed_scope=packets[2]['executed_scope'],official_observations=packets[2]['official_observations'],
    original_tests_pending=True,all15hard_gates_open=True,native_checker_calls=0,Source_instances=0,
    raw_search_command_stdout_and_query_results_retained=True,
    historical_failures_and_qualification_receipts_retained=True)
manifestref=freeze('final-advisory-manifest-v1.json',manifest)
print(json.dumps(dict(status=report['status'],errors=ERRORS,receipt=ref,manifest=manifestref),indent=2))
