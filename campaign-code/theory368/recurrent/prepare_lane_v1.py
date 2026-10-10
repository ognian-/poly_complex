#!/usr/bin/env python3
"""Fresh representation/holdout/readiness evaluation; no Source, model or training."""
from collections import Counter
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scope-design'))
from common_v1 import ROOT, OWN, digest, now, pin, read, manifest_reference, Resolver, write_new

RECURRENT = Path(__file__).resolve().parent
P = 'campaign-code/theory368/'


def label_gate(record):
    """Exact policy-evidence guards, separate from mathematical premise checks."""
    if type(record.get('automatic_promotions')) is not int or record['automatic_promotions'] != 0:
        return False, 'automatic-promotion-boundary'
    if record.get('authority_action') != 'rank-read-only':
        return False, 'policy-cannot-prove-promote-or-mutate'
    if record.get('origin_class') == 'later-current-visibility' and record.get('first_origin_claimed') is not False:
        return False, 'postpublication-visibility-is-not-preconstructor-origin'
    if record.get('unknown_outcome_negative_label') is not False:
        return False, 'unknown-is-not-a-negative-label'
    if record.get('source_to_native_cast') is not False:
        return False, 'source-card-is-not-a-native-operand'
    if record.get('training_example_eligible'):
        required = ('canonical_state_ast','typed_action_ast','deterministic_transition_hash',
                    'exact_checker_request','exact_checker_result','root_receiver_adjudication',
                    'whole_origin_split_id','leakage_audit')
        if any(not record.get(k) for k in required):
            return False, 'missing-adjudicated-state-action-environment-evidence'
    return True, 'read-only-preparation-with-original-authority-and-residuals'


def main():
    view = read(P + 'scope-design/assignment-view-v1.json')
    portfolio_path = P + 'scope-design/prospective-portfolio-v2.json'
    portfolio = read(portfolio_path)
    science_path = 'theory367-scientific-admissions-v1.json'
    science = read(science_path)
    manual_path = 'campaign-code/theory367/continuity-prep/root-current-ranking-reading-v1.json'
    manual = read(manual_path)
    resolver = Resolver(view['scopes'])
    if science['adjudicated_by'] != 'root' or manual['adjudicated_by'] != 'root' or science['automatic_promotions'] != 0 or manual['training_ESS'] != 0:
        raise ValueError('Root-adjudicated inherited mathematical/visibility evidence required')
    proof_records = []
    for i, c in enumerate(science['components']):
        # A proof/receiver component is retained as an actual mathematical input.
        # Prose contracts are not recast as executable state-action training data.
        cohort = digest({'primary_proof_path':c['proof']})
        proof_records.append(dict(origin_class='root-adjudicated-scoped-written-input',
            full_component=manifest_reference(pin(science_path),'/components/' + str(i),c),
            primary_proof=pin(c['proof']), primary_proof_cohort_id=cohort,
            guarded_operation=manifest_reference(pin(science_path),'/components/' + str(i) + '/written_contract',c['written_contract']),
            exact_guards=manifest_reference(pin(science_path),'/components/' + str(i) + '/guards',c['guards']),
            named_residual=manifest_reference(pin(science_path),'/components/' + str(i) + '/debt',c['debt']),
            root_authority_preserved=True, symbolic_state_action_ast_available=False,
            training_example_eligible=False, unknown_outcome_negative_label=False,
            temporal_or_whole_lineage_gain_claimed=False, automatic_promotions=0))
    action_records = [dict(origin_class='later-current-visibility',
        full_root_action=manifest_reference(pin(manual_path),'/manual_rows/' + str(i),row),
        visibility_label=row['display_visibility_label'], native_execution_claimed=False,
        first_origin_claimed=False, training_example_eligible=False,
        unknown_outcome_negative_label=False, automatic_promotions=0)
        for i,row in enumerate(manual['manual_rows'])]
    preparation = dict(schema='Theory368CanonicalTrajectoryPreparation-v1',created_utc=now(),automatic_promotions=0,
        baseline_commit='77ef030f07ee498aeaf6f03d5292e29c9c40a21c',
        opening_assignment=pin(P + 'scope-design/assignment-view-v1.json'),
        frozen_prospective_requests=pin(portfolio_path),
        inherited_actual_current_trajectories=pin('campaign-code/theory367/recurrent/canonical-current-export-v1.json'),
        inherited_guard_evaluation=pin('campaign-code/theory367/recurrent/deterministic-guard-evaluation-v1.json'),
        root_adjudicated_written_inputs=proof_records, inherited_manual_visibility_actions=action_records,
        pending_request_units=portfolio['request_count'], pending_current_receiver_incidences=view['counts']['operative_parent_facet_incidences'],
        no_negative_training_labels_for_unexamined_pending_questions=True,
        all_companion_query_facet_parent_attachments_are_one_origin_family=True,
        authority='Preparation/reference export; not an executable AtlasTrajectory dataset or mathematical promotion.',
        Source_imports=0,Source_instances=0,source_calls=0,native_checker_calls=0,model_calls=0,
        training_effective_sample_size=0,training_started=False)
    resolver.verify_references(preparation)
    pref = write_new(RECURRENT / 'canonical-preparation-v1.json',preparation)
    # Fresh guards address changed continuity/trajectory representations. No old
    # mathematical fixture is replayed and no learned score is fabricated.
    correct = dict(automatic_promotions=0,authority_action='rank-read-only',
        origin_class='later-current-visibility',first_origin_claimed=False,
        unknown_outcome_negative_label=False,source_to_native_cast=False,training_example_eligible=False)
    mutations = [
        ('automatic-promotion',{'automatic_promotions':1},'automatic-promotion-boundary'),
        ('atlas-mutation',{'authority_action':'mutate-atlas'},'policy-cannot-prove-promote-or-mutate'),
        ('hindsight-first-origin',{'first_origin_claimed':True},'postpublication-visibility-is-not-preconstructor-origin'),
        ('pending-as-negative',{'unknown_outcome_negative_label':True},'unknown-is-not-a-negative-label'),
        ('source-native-cast',{'source_to_native_cast':True},'source-card-is-not-a-native-operand'),
        ('prose-as-training-trajectory',{'training_example_eligible':True},'missing-adjudicated-state-action-environment-evidence'),
    ]
    controls = []
    for name, patch, reason in mutations:
        proposals = [{**correct,**patch},dict(correct)]
        decisions = [label_gate(row) for row in proposals]
        if decisions != [(False,reason),(True,'read-only-preparation-with-original-authority-and-residuals')]:
            raise ValueError('Policy evidence guard regression: ' + name)
        controls.append(dict(control=name,proposals=proposals,
            actual_decisions=[dict(allowed=ok,reason=why) for ok,why in decisions],
            equal_checker_budget=dict(unfiltered_symbolic_order=2,guarded_symbolic_order=2),
            authority='Exact declared-field/representation gate only; no mathematical premise proved.'))
    cohorts = Counter(r['primary_proof_cohort_id'] for r in proof_records)
    evaluation = dict(schema='Theory368TrajectoryRepresentationAndReadinessEvaluation-v1',status='PASS',automatic_promotions=0,
        preparation=pref,code=pin(__file__),controls=controls,
        metrics=dict(raw_scientific_components=len(proof_records),canonical_scientific_components=len(proof_records),
            primary_proof_cohorts=len(cohorts),cohort_sizes=sorted(cohorts.values()),
            inherited_manual_visibility_actions=len(action_records),
            accepted_existing_partial_visibility_actions=sum(r['visibility_label'] == 'useful-existing-partial' for r in action_records),
            guarded_candidate_visibility_actions=sum(r['visibility_label'] == 'guarded-candidate' for r in action_records),
            new367_pending_facets=view['counts']['new_theory367_facets'],new367_parent_attachments=view['counts']['new_theory367_attachments'],
            current_request_units=portfolio['request_count'],current_receiver_incidences=view['counts']['operative_parent_facet_incidences'],
            representation_hostile_controls=len(controls),hostile_controls_rejected=len(controls),read_only_partials_retained=len(controls),
            checker_calls_unfiltered=2*len(controls),checker_calls_guarded=2*len(controls),
            eligible_independent_training_examples=0,effective_independent_training_sample_size=0,
            canonical_reference_checks=len(resolver.checked_refs),Source_instances=0,source_calls=0,native_constructor_calls=0,model_calls=0),
        equal_budget_conclusion='Declared-policy guard rejection passes at equal12 cheap symbolic calls in each arm. This gives no native checker-call speedup, construction gain or theorem authority.',
        holdouts=dict(temporal=dict(scored=False,reason='No learned policy and no adjudicated executable state-action training export.',
            frozen_split='All pre368 origins remain training-candidate provenance only; complete prospective368,369,370,371 origins stay evaluation-only until an explicit later gate.'),
            whole_lineage=dict(scored=False,reason='No independence claim for shared proof/source/adapter cohorts.',
                frozen_split='Leave entire source/proof/adapter origin cohort out, including every guard, verification, atlas, current query and parent/facet companion.'),
            masked_routes=dict(scored=False,reason='Only literal executed typed native routes may receive route-recovery labels; pending written recipes remain partial.')),
        leakage_audit=dict(status='PASS-for-provenance-only-preparation',training_features_emitted=False,
            excluded_features=['claim numbers','work IDs','filenames','global addresses','successor prose','benchmark verdicts'],
            primary_proof_cohort_ids_are_split_metadata_only=True,unknown_outcomes_are_not_negatives=True,
            later_visibility_is_not_preconstructor_origin=True,companions_do_not_inflate_training_ESS=True),
        readiness=dict(supervised_training=False,return_conditioning=False,reinforcement_learning=False,
            deterministic_executable_state_action_replay=False,stable_frozen_canonical_reference_hashes=True,
            calibrated_learned_scores=False,learned_equal_budget_holdout_gain=False,
            manual_future_policy_portfolio_usefulness_unmeasured=True,model_capacity_supported_by_independent_ESS=False,
            reason='32 actual root-adjudicated scoped written components and six inherited visibility labels are useful mathematical inputs, but neither supplies the missing deterministic state/action ASTs, independent training labels, calibrated scores or genuine holdout improvement.'),
        recurrent_minimum_satisfied='Representation/duplication/leakage controls improved and freshly evaluated; future actual source trajectories have a prepared reference exporter.',
        mathematical_promotions=0,global_or_mirror_mutations=0,training_or_weights_created=False,
        storage='/home/ogi-agent/poly-ml remains untouched; no weights or large training artifacts generated.')
    ep = write_new(RECURRENT / 'readiness-evaluation-v1.json',evaluation)
    write_new(RECURRENT / 'model-card-v1.json',dict(schema='Theory368TrajectoryPolicyModelCard-v1',automatic_promotions=0,
        model=None,weights=None,trained=False,learned_inference=False,evaluation=ep,canonical_preparation=pref,
        raw_scientific_records=len(proof_records),canonical_scientific_records=len(proof_records),primary_proof_cohorts=len(cohorts),
        pending_request_units=portfolio['request_count'],inherited_actual_query_trajectories=277,
        independent_eligible_training_families=0,effective_training_sample_size=0,
        authority='Read-only symbolic evidence guards and reference-preserving preparation.',
        readiness=evaluation['readiness'],holdouts=evaluation['holdouts'],
        no_path_boundary='Every no-path output remains bounded by the frozen atlas, grammar, source slice, supplied guards and checker budget, with changed producer/source/guard reopening.',
        mathematical_promotions=0,Source_instances=0,source_calls=0,native_constructor_calls=0,model_calls=0))
    print(dict(status='PASS',metrics=evaluation['metrics'],training=False))


if __name__ == '__main__':
    main()
