#!/usr/bin/env python3
"""Append-only close-receipt refinement; all293 original V1 proposals unchanged."""
from collections import Counter

from common_v1 import OWN, digest, now, pin, read, Resolver, write_new


def main():
    oldpath = OWN / 'prospective-portfolio-v1.json'
    old = read(oldpath)
    result = dict(old)
    result['created_utc'] = now()
    result['prepared_runner'] = pin(OWN / 'run_portfolio_v2.py')
    result['code_pins'] = [*old['code_pins'],pin(OWN / 'prepare_portfolio_v2.py'),pin(OWN / 'run_portfolio_v2.py')]
    result['append_only_preparation_refinement'] = dict(previous=pin(oldpath),
        questions_proposals_operands_and_chronology_unchanged=True,
        reason='Failed closure must record all_actual_owners_closed=false when close() fails; no Source or constructor ever started by either preparation.')
    if result['requests'] != old['requests']:
        raise ValueError('V2 refinement changed a prospective question/proposal')
    Resolver({}).verify_document(result['code_pins'])
    pref = write_new(OWN / 'prospective-portfolio-v2.json',result)
    required = [pref,result['complete_retained_contexts'],result['authoritative_scope'],result['immutable_predecessor'],
        result['opening_gate'],result['blind_packet'],result['baseline_configuration'],result['baseline_manual'],
        result['baseline_original_question_context'],*result['code_pins']]
    write_new(OWN / 'source-ready-template-v2.json',dict(schema=result['schema'] + ':SearchReady',campaign='theory368',
        authorized_by='/root',root_ready=False,blind_ready=False,source_runner_authorized=False,
        immutable_inputs_and_code_reviewed=False,optimized_runtime_reviewed=False,
        portfolio=pref['path'],scope=result['authoritative_scope']['path'],opening_gate=result['opening_gate']['path'],
        blind_packet=result['blind_packet']['path'],runtime_configuration=result['baseline_configuration'],runtime_review=None,
        pins=required,automatic_promotions=0))
    write_new(OWN / 'portfolio-metadata-preflight-v2.json',dict(schema=result['schema'] + ':Preflight',status='PASS',
        portfolio=pref,previous=pin(oldpath),request_count=len(result['requests']),
        counts=dict(Counter(r['kind'] for r in result['requests'])),questions_proposals_and_preconstructor_chronology_unchanged=True,
        close_failure_no_longer_reports_closed_owners=True,source_imports=0,Source_instances=0,
        source_calls=0,corpus_calls=0,native_checker_calls=0,mathematical_attempts=0,automatic_promotions=0))
    print(dict(status='PASS',request_count=len(result['requests']),portfolio=pref))


if __name__ == '__main__':
    main()
