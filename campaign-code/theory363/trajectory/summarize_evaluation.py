"""Append evaluation diagnostics/model card without replaying any checker."""
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent


def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def read(name):
    return json.loads((OUT/name).read_text())


def pin(path):
    p=Path(path)
    if not p.is_absolute():p=ROOT/p
    b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())


def write(name,value):
    p=OUT/name
    if p.exists():raise ValueError('Append-only diagnostic exists: '+str(p))
    p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
    return pin(p)


def main():
    manifest=read('manifest-v1.json')
    dataset=ROOT/manifest['dataset']['path']
    assert pin(dataset)==manifest['dataset']
    records=[json.loads(line) for line in dataset.read_text().splitlines()]
    assert len(records)==331 and len({r['trajectory_id'] for r in records})==331
    for record in records:
        for step in record['steps']:
            assert digest(step['state_before'])==step['state_before_sha256']
            assert digest(step['state_after'])==step['state_after_sha256']
    plan=read('questions-actions-freeze-v1.json')
    transcripts=read('finite-checker-transcripts-v1.json')['arms']
    cached={r['action_id']:r for r in transcripts['symbolic-canonical']}
    holdouts={}
    for family,arms in plan['whole_family_holdout_orders'].items():
        holdouts[family]={}
        for arm,order in arms.items():
            assert set(order)==set(cached) and len(order)==40
            outcomes=[cached[k] for k in order]
            holdouts[family][arm]={'same_exact_checker_budget':40,'actual_cached_validations':len(outcomes),
                'accepted':sum(r['feedback']['accepted'] for r in outcomes),
                'rejected':sum(not r['feedback']['accepted'] for r in outcomes),
                'calls_to_first_useful_partial':next((i+1 for i,r in enumerate(outcomes) if r['feedback']['accepted']),None),
                'calls_to_first_heldout_family_partial':next((i+1 for i,r in enumerate(outcomes) if r['family']==family and r['feedback']['accepted']),None),
                'complete_native_routes':0,'family_removed_from_ranking_templates':True,
                'execution_boundary':'Deterministic reordering of already exact same-action receipts; zero repeated checker calls'}
    holdout_ref=write('holdout-diagnostics-v1.json',{'schema':'Theory363ExactFiniteHoldoutDiagnostics-v1',
        'whole_family_holdouts':holdouts,'temporal_holdout':{'new_campaign':'Theory363','new_source_events':148,
            'prospective_events':133,'current_data_visible_to_prepublication_states':False,
            'training_performed':False,'learned_generalization_metric':None},
        'learned_holdout_gain_claimed':False,'new_checker_calls':0,'automatic_promotions':0})
    evaluation=read('evaluation-v1.json');groups=read('family-groups-v1.json')
    card=write('model-card-v1.json',{'schema':'Theory363TransparentRankingModelCard-v1',
        'policy':'unfitted typed-ingress guard ranking and symbolic canonical order','fitted_model':None,
        'records':331,'source_events':281,'proof_families':10,'finite_action_records':40,
        'fresh_root_current_query_calls':83,'consumed_actual_independent_queries':65,
        'full_current_source_portfolios':83,'checked_current_observation_subsets':65,
        'unknown_current_parent_acceptance_branches':63,'known_external_version_assertion_subsets':2,
        '63_uncaptured_parent_branches_counted_as_source_successes':False,
        'source_execution_partition':groups['source_execution_partition'],
        '65_checked_subset_digests_are_full_fts_digests':False,
        'source_category_counts':groups['source_category_counts'],
        'source_parent_set_groups':groups['source_parent_set_groups'],
        'raw_companions':{'radius_rays':84,'recorder_branches':14592},
        'companion_independent_sample_increment':0,'effective_independent_training_samples':0,
        'source_watched_repeats_are_independent_math_examples':False,'training_performed':False,
        'equal_checker_budget_per_arm':40,'actual_arms':evaluation['arms'],
        'holdout_diagnostics':holdout_ref,'heldout_metrics_are_unfitted_diagnostics':True,
        'conditioned_design_boundary':'The finite mathematical guard families were designed after source/proof intake; no blind discovery or learned holdout gain is inferred.',
        'canonicalization':{'serialization_order_quotiented':True,'filenames_addresses_excluded_from_action_hash':True,
            'alpha_binders_in_finite_actions':0,'uncertified_commuting_action_orders_quotiented':False},
        'leakage_features_masked':plan['feature_masks'],'probe_outputs_used_for_ranking':False,
        'authority':'Exact finite shadows and guarded source retrieval; written analytic/geometric proofs stay in root-published evidence',
        'readiness_gate':'closed: no fitted policy, learned holdout gain, calibration or independently eligible training samples',
        'return_conditioned_training':False,'reinforcement_training':False,'weights_created':False,
        'confidence_claims':False,'automatic_promotions':0})
    audit=write('final-audit-v1.json',{'schema':'Theory363CanonicalTrajectoryFinalAudit-v1',
        'dataset':pin(dataset),'records':331,'all_state_hashes_verified':True,'unique_trajectory_ids':331,
        'prospective_actual_backend':'theory362_live_search_current',
        'current_actual_backend':'theory363_live_search_current_v2',
        'all_original63_parent_contexts_retained':groups['all_original63_parent_contexts_retained'],
        'new_checker_calls':0,'source_queries':0,'native_constructor_calls':0,
        'heldout_receipts_do_not_inflate_checker_calls':True,'training_effective_sample_size':0,
        'automatic_promotions':0})
    final=write('manifest-v2.json',{'schema':'Theory363TrajectorySupplementManifest-v2',
        'prior_manifest':pin(OUT/'manifest-v1.json'),'canonical_dataset':pin(dataset),
        'execution_freeze':pin(OUT/'current-execution-freeze-v2.json'),
        'model_card':card,'holdouts':holdout_ref,'final_audit':audit,
        'supplement_script':pin(Path(__file__)),'automatic_promotions':0,
        'no_mathematical_or_model_authority_change':True,'new_checker_calls':0})
    print(canonical({'manifest':final,'records':331,'source_events':281,'proof_families':10,
                     'actual_finite_actions':40,'new_supplement_checker_calls':0}))


if __name__=='__main__':main()
