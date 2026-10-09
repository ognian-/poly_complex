"""Compact reference-preserving actual current visibility trajectories.

Each raw query is retained once on disk and referenced here. Current companion
queries and historical display families are not independent training examples.
"""
import argparse
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'recurrent'))
from common_v1 import ROOT, Resolver, digest, pin, read, write_new


def ref(manifest, pointer, value):
    return dict(manifest=manifest, json_pointer=pointer, canonical_sha256=digest(value))


def export_current(evaluation_path):
    evaluation = read(evaluation_path)
    if (evaluation.get('status') != 'PASS' or evaluation['metrics']['queries'] != 277 or
        any(type(evaluation.get(key)) is not int or evaluation[key] != 0 for key in ('training_ESS', 'automatic_promotions', 'native_checker_calls'))):
        raise ValueError('complete actual current evaluation with honest zero training ESS required')
    receipt_pin = evaluation['merged_actual_watch']
    Resolver({}).verify_pin(receipt_pin)
    receipt = read(receipt_pin['path'])
    if receipt.get('status') != 'PASS' or not receipt.get('all_actual_owners_closed'):
        raise ValueError('complete current watch and all closed actual owners required')
    request_manifest = receipt['immutable_requests']
    request_document = read(request_manifest['path'])
    requests = request_document['requests']
    rows = receipt['requests']
    if len(requests) != 277 or len(rows) != 277:
        raise ValueError('all277 immutable requests and actual rows must be present')
    if len(evaluation['manual_labels']['records']) != 6 or len({row['parent'] for row in evaluation['manual_labels']['records']}) != 6:
        raise ValueError('six distinct manual parent labels required; duplicate labels cannot overwrite')
    labels = {row['parent']: (i, row) for i, row in enumerate(evaluation['manual_labels']['records'])}
    evaluation_pin = pin(evaluation_path)
    episodes = []
    for i, (request, row) in enumerate(zip(requests, rows)):
        if request['request_id'] != row['request_id']:
            raise ValueError('immutable current trajectory order changed')
        raw_pin = row['raw']
        Resolver({}).verify_pin(raw_pin)
        capture = read(raw_pin['path'])
        actual = capture['actual_query']
        portfolio = actual['reviewed_metadata_families']['discovery_portfolio']
        source_branch = actual['raw_source_result']
        manual = labels.get(row['identity']) if row['kind'] == 'parent' else None
        feedback = dict(outcome='source-visible-current-candidates; downstream receiver-local construction not executed',
            authority='candidate and computational metadata visibility', automatic_promotions=0,
            native_checker_calls=0, unknown_outcome_is_not_negative_label=True,
            native_execution_boundary=ref(raw_pin, '/actual_query/continuation_authority_boundary', actual['continuation_authority_boundary']))
        if manual:
            j, label = manual
            feedback.update(root_manual_visibility_feedback=ref(evaluation_pin, '/manual_labels/records/'+str(j), label),
                outcome=label['display_visibility_label'], authority='separate root manual historical visibility reading',
                held_out=False, downstream_receiver_mathematics_unresolved=True)
        episodes.append(dict(trajectory_id='CURRENT367.'+row['request_id'], request_id=row['request_id'], kind=row['kind'],
            parents=row['parents'], actual_raw_capture=raw_pin, source_query_replayed=False,
            chronological_role='Post-publication breadth/watch; no preconstructor first-origin credit',
            companion_policy='Same retained parent/source origin remains one mathematical family; repeated query/facet/current-capture attachments are not independent examples.',
            training_example_eligible=False, training_family_id=None,
            steps=[
                dict(kind='question', frozen_request=ref(request_manifest, '/requests/'+str(i), request),
                    actual_question=ref(raw_pin, '/actual_query/question', actual['question'])),
                dict(kind='proposal', portfolio=ref(raw_pin, '/actual_query/reviewed_metadata_families/discovery_portfolio', portfolio),
                    metadata_display_family_ids=[r['display_family_id'] for r in portfolio], authority='retrieved candidates; original source authorities preserved'),
                dict(kind='probe', actual_source_branch=ref(raw_pin, '/actual_query/raw_source_result', source_branch),
                    complete_current_branch=ref(raw_pin, '/actual_query', actual), native_checker_calls=0,
                    authority='Actual unchanged CURRENT367 Source call; no native mathematical constructor executed'),
                dict(kind='feedback', **feedback)]))
    if len(episodes) != 277:
        raise ValueError('complete277 current trajectories required')
    result = dict(schema='Theory367CanonicalCurrentVisibilityTrajectories-v1', automatic_promotions=0,
        baseline_and_comparison_plan=evaluation['plan'], actual_current_watch=receipt_pin,
        evaluation=evaluation_pin, root_readiness=evaluation['root_readiness'], exporter=pin(__file__),
        episodes=episodes, trajectory_count=277, step_count=1108, independent_training_examples=0,
        training_effective_sample_size=0, supervised_training=False, reinforcement_learning=False,
        model_calls=0, native_checker_calls=0, source_replays=0, new_Source_instances=0,
        mathematical_promotion_boundary='Root receiver-local manual adjudication only; the underlying written proof forests, hostile controls, and independent reviews retain their separate authority classes.',
        authority='Reference-preserving operational query/proposal/probe/feedback export; no theorem or learned-policy evaluation')
    Resolver({}).verify_document(result)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--evaluation', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--receipt-output', default='campaign-code/theory367/recurrent/canonical-current-export-v1.json')
    args = parser.parse_args()
    result = export_current(args.evaluation)
    payload = write_new(ROOT / args.output, result)
    receipt = dict(schema='Theory367CanonicalCurrentExportReceipt-v1', status='PASS', automatic_promotions=0,
        dataset=payload, exporter=pin(__file__), evaluation=pin(args.evaluation),
        actual_current_watch=result['actual_current_watch'], root_readiness=result['root_readiness'],
        trajectory_count=277, step_count=1108, native_checker_calls=0, source_replays=0, new_Source_instances=0,
        training_effective_sample_size=0, independent_training_examples=0, supervised_training=False,
        reinforcement_learning=False, return_conditioning=False, model_calls=0,
        written_proof_forest=pin('campaign-code/theory367/recurrent/canonical-written-proof-forests-v1.json.gz'),
        hostile_guard_evaluation=pin('campaign-code/theory367/recurrent/deterministic-guard-evaluation-v1.json'),
        representation_checks='Every emitted canonical pointer and qualified container digest verified; retained referenced branches keep their original authority and unresolved citation qualifications.',
        mathematical_promotion_claimed=False, first_origin_claimed=False,
        companion_policy='Repeated query/facet/history/current-capture companions do not increase independent family or training sample count.')
    Resolver({}).verify_document(receipt)
    write_new(ROOT / args.receipt_output, receipt)
    print(dict(trajectories=result['trajectory_count'], steps=result['step_count'], ESS=result['training_effective_sample_size']))
