#!/usr/bin/env python3
"""Export actual prospective branches by reference after a complete live receipt.

The exporter reads frozen output only. It never constructs Source, replays a
query, executes a theorem, labels an unexamined route negative or starts training.
"""
from pathlib import Path
import argparse
import sys

sys.dont_write_bytecode = True
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'scope-design'))
from common_v1 import ROOT, digest, pin, read, manifest_reference, Resolver, write_new, zero_invariant


def export(receipt_path):
    receipt = read(receipt_path)
    if receipt.get('status') != 'PASS' or receipt.get('all_actual_owners_closed') is not True or receipt.get('all_frozen_requests_executed_with_complete_branch_capture') is not True:
        raise ValueError('Complete actual receipt and successful owner closure required')
    zero_invariant(receipt)
    for k in ('native_checker_calls','native_constructor_calls'):
        if type(receipt.get(k)) is not int or receipt[k] != 0:
            raise ValueError('Unexpected native execution in source trajectory receipt')
    resolver = Resolver({})
    resolver.verify_pin(receipt['portfolio'])
    portfolio = read(receipt['portfolio']['path'])
    requests = portfolio['requests']
    actual = {r['request_id']:r for r in receipt['requests']}
    if len(actual) != len(requests) or set(actual) != {r['request_id'] for r in requests}:
        raise ValueError('Incomplete/different actual prospective request inventory')
    episodes = []
    for i, request in enumerate(requests):
        row = actual[request['request_id']]
        if row['frozen_proposal_sha256'] != digest(request):
            raise ValueError('Changed preconstructor proposal')
        resolver.verify_pin(row['raw']); resolver.verify_pin(row['query_receipt'])
        raw = read(row['raw']['path'])
        if raw['status'] != 'PASS' or raw['frozen_proposal'] != request:
            raise ValueError('Missing complete actual raw branch')
        branch = raw['branch']
        if branch not in ('returned-full-portfolio','bounded-literal-intent-rejection'):
            raise ValueError('Unexpected branch cannot be training/evaluation success')
        result_ref = manifest_reference(row['raw'],'/actual_query',raw['actual_query']) if branch == 'returned-full-portfolio' else manifest_reference(row['raw'],'/error',raw['error'])
        episodes.append(dict(schema='AtlasSourceTrajectoryPreparation-v1',campaign='theory368',
            trajectory_id='PROSPECTIVE368.' + request['request_id'],actual_raw_capture=row['raw'],
            origin_class='preconstructor-prospective-source-query',full_original_context=request['full_context'],
            parents=request['target_parent_ids'],origin_companion_family_is_not_independent_training_example=True,
            steps=[dict(kind='question',frozen_request=manifest_reference(receipt['portfolio'],'/requests/' + str(i),request)),
                dict(kind='proposal',complete_source_or_guard_branch=result_ref,authority='Original branch authorities retained.'),
                dict(kind='probe',public_source_query_executed=True,native_checker_calls=0,branch=branch),
                dict(kind='feedback',terminal_class='not-explored',
                    terminal_class_scope='Downstream receiver construction remains unexamined; retrieval/lexical rejection is recorded as operational feedback only.',
                    outcome='source-visible candidates; downstream receiver-local construction unresolved' if branch == 'returned-full-portfolio' else 'Bounded literal intent guard rejection; no mathematical impossibility inferred.',
                    authority='Actual retrieval/guard evidence only; manual mathematical adjudication remains required.',
                    unknown_outcome_is_not_negative_label=True,automatic_promotions=0)],
            training_example_eligible=False,training_family_id=None,model_calls=0,
            source_query_replayed=False,mathematical_promotion_claimed=False,
            receiver_native_realization_claimed=False,automatic_promotions=0))
    output = dict(schema='Theory368CanonicalActualSourceTrajectoryPreparation-v1',automatic_promotions=0,
        portfolio=receipt['portfolio'],actual_execution_receipt=pin(receipt_path),exporter=pin(__file__),episodes=episodes,
        trajectory_count=len(episodes),step_count=4*len(episodes),independent_training_examples=0,
        training_effective_sample_size=0,source_replays=0,new_Source_instances=0,
        source_calls_by_exporter=0,native_checker_calls=0,native_constructor_calls=0,model_calls=0,
        supervised_training=False,return_conditioning=False,reinforcement_learning=False,
        authority='Canonical reference-preserving actual question/proposal/source-probe/feedback records, with native and mathematical authority separate.')
    resolver.verify_references(output)
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--actual-receipt',required=True)
    parser.add_argument('--output',required=True)
    parser.add_argument('--receipt-output',required=True)
    args = parser.parse_args()
    result = export(args.actual_receipt)
    dataset = write_new(args.output,result)
    write_new(args.receipt_output,dict(schema='Theory368ActualSourceTrajectoryExportReceipt-v1',status='PASS',automatic_promotions=0,
        dataset=dataset,actual_execution=result['actual_execution_receipt'],trajectory_count=result['trajectory_count'],step_count=result['step_count'],
        effective_training_sample_size=0,new_Source_instances=0,source_replays=0,model_calls=0,
        mathematical_promotion_claimed=False,training_started=False))
    print(dict(status='PASS',trajectories=result['trajectory_count'],ESS=0))
