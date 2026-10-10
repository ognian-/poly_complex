#!/usr/bin/env python3
"""Unstarted public Source367 API runner V2; root runtime seal is checked first.

Importing this module performs no Source imports or Source initialization.
Full raw branches are frozen; error recovery never patches or reseals owners.
"""
import argparse
import gzip
import importlib
import json
import re
import sys

from common_v1 import ROOT, OWN, canonical, digest, now, pin, pointer, read, Resolver, write_new, zero_invariant, walk
from lexical_v1 import lexical_bounds

SCHEMA = 'Theory368CompactProspectivePortfolio-v1'
LITERAL_REJECTIONS = {'declared-intent-not-visible','conflicting-declared-intent'}
sys.dont_write_bytecode = True


def validate_ready(portfolio_path, ready_path):
    portfolio, ready = read(portfolio_path), read(ready_path)
    if portfolio.get('schema') != SCHEMA or ready.get('schema') != SCHEMA + ':SearchReady':
        raise ValueError('Wrong portfolio/readiness schema')
    if ready.get('campaign') != 'theory368' or ready.get('authorized_by') != '/root':
        raise ValueError('Explicit root campaign seal required')
    for k in ('root_ready','blind_ready','source_runner_authorized','immutable_inputs_and_code_reviewed','optimized_runtime_reviewed'):
        if ready.get(k) is not True:
            raise ValueError('Root readiness false: ' + k)
    zero_invariant(ready); zero_invariant(portfolio)
    if ready['portfolio'] != pin(portfolio_path)['path']:
        raise ValueError('Wrong frozen portfolio')
    resolver = Resolver({})
    pins = {r['path']:r for r in ready['pins']}
    required = [pin(portfolio_path),portfolio['complete_retained_contexts'],portfolio['authoritative_scope'],
        portfolio['immutable_predecessor'],portfolio['opening_gate'],portfolio['blind_packet'],
        portfolio['baseline_configuration'],portfolio['baseline_manual'],portfolio['baseline_original_question_context'],
        *portfolio['code_pins'],ready['runtime_configuration']]
    if not ready.get('runtime_review'):
        raise ValueError('Root profile/runtime review pin required before a live owner')
    required.append(ready['runtime_review'])
    for r in required:
        if pins.get(r['path']) != r:
            raise ValueError('Readiness omitted/changed pin: ' + r['path'])
        resolver.verify_pin(r)
    if pin(__file__) != portfolio['prepared_runner']:
        raise ValueError('Prepared runner changed')
    gate = read(ready['opening_gate'])
    for k in ('root_ready','blind_ready','clean_committed_opening','fresh_bounded_blind_completed'):
        if gate.get(k) is not True:
            raise ValueError('Missing opening gate: ' + k)
    if gate['campaign'] != 'theory368' or gate['scope'] != ready['scope'] or ready['scope'] != portfolio['authoritative_scope']['path'] or gate['blind_packet'] != ready['blind_packet']:
        raise ValueError('Opening campaign/scope/blind mismatch')
    for r in gate['pins']:
        resolver.verify_pin(r)
    runtime_review = read(ready['runtime_review']['path'])
    if runtime_review.get('adjudicated_by') != 'root' or runtime_review.get('status') != 'PASS' or runtime_review.get('automatic_promotions') != 0:
        raise ValueError('Actual root-adjudicated runtime review required')
    config = read(ready['runtime_configuration']['path'])
    if type(config.get('automatic_promotions')) is not int or config['automatic_promotions'] != 0:
        raise ValueError('Runtime promotion boundary changed')
    view = read(portfolio['complete_retained_contexts']['path'])
    resolver.registry = view['scopes']
    resolver.verify_references(view)
    used = set()
    for row in portfolio['requests']:
        if row['query'] in used:
            raise ValueError('Duplicate request query')
        used.add(row['query'])
        record = resolver.resolve(row['full_context'])
        if row['full_context']['manifest'] != portfolio['complete_retained_contexts'] or row['explicit_intent_arguments'] != {} or row['limit_per_arm'] != 4 or type(row['native_checker_budget']) is not int or row['native_checker_budget'] != 0:
            raise ValueError('Changed full context or native/intent budget')
        for ref in row['operand_references']:
            resolver.resolve(ref)
        if row['exact_original_parent_question']:
            if row['kind'] != 'parent' or row['query'] != record['question']:
                raise ValueError('Original parent question changed')
        else:
            lexical_bounds(row['query'])
    if len(used) != portfolio['request_count'] or len(used) != portfolio['counts']['complete_prospective_request_units']:
        raise ValueError('Incomplete prospective293 portfolio')
    return portfolio, ready, config, pins, len(resolver.checked_refs)


def validate_result(result, row, config):
    if result['question'] != row['query']:
        raise ValueError('Returned wrong query')
    zero_invariant(result)
    for _, item in walk(result):
        for key in ('native_checker_calls','native_constructor_calls'):
            if key in item and (type(item[key]) is not int or item[key] != 0):
                raise ValueError('Unexpected native execution')
    if result['current_root_adjudication'] != config['current_root_adjudication']:
        raise ValueError('Actual root/backend binding changed')
    if row['exact_original_parent_question']:
        matches = result['retained_question_context']['rows']
        if len(matches) != 1 or matches[0]['commitment_id'] != row['identity'] or matches[0]['question'] != row['query']:
            raise ValueError('Original complete parent context not returned')


def run(args):
    if not re.fullmatch(r'[a-z0-9][a-z0-9_-]*', args.run_id):
        raise ValueError('Unsafe run ID')
    portfolio, ready, config, pins, refcount = validate_ready(args.portfolio,args.ready)
    pref, out = pin(args.portfolio), OWN / 'runs' / args.run_id
    if not out.is_dir() or not all((out / 'queries' / r['kind']).is_dir() for r in portfolio['requests']):
        raise ValueError('Every output route must be precreated before a live Source')
    if (out / 'freeze.json').exists():
        raise ValueError('Occupied append-only run')
    by_id = {r['request_id']:r for r in portfolio['requests']}
    previous, ancestors = {}, []
    verifier = Resolver({})
    for path in args.continue_from:
        receipt = read(path)
        if receipt.get('portfolio') != pref or receipt['runtime_configuration'] != ready['runtime_configuration'] or receipt['schema'] not in (SCHEMA + ':ExecutionReceipt',SCHEMA + ':ExecutionFailure'):
            raise ValueError('Continuation does not bind the same full portfolio/runtime')
        ancestors.append(pin(path))
        for captured in receipt['requests']:
            row = by_id[captured['request_id']]
            if captured['frozen_proposal_sha256'] != digest(row):
                raise ValueError('Frozen continuation proposal changed')
            verifier.verify_pin(captured['raw']); verifier.verify_pin(captured['query_receipt'])
            raw = read(captured['raw']['path'])
            if raw['status'] != 'PASS' or raw['frozen_proposal'] != row:
                raise ValueError('Incomplete/error continuation branch cannot be skipped')
            if raw['branch'] == 'returned-full-portfolio':
                validate_result(raw['actual_query'],row,config)
            elif raw['branch'] != 'bounded-literal-intent-rejection' or raw['error']['reason'] not in LITERAL_REJECTIONS:
                raise ValueError('Unrecognized continuation branch')
            if row['request_id'] in previous and previous[row['request_id']] != captured:
                raise ValueError('Conflicting continuation captures')
            previous[row['request_id']] = captured
    freeze = write_new(out / 'freeze.json', dict(schema=SCHEMA + ':ExecutionFreeze',started_utc=now(),
        portfolio=pref,ready=pin(args.ready),runtime_configuration=ready['runtime_configuration'],
        runtime_review=ready['runtime_review'],scope=portfolio['authoritative_scope'],
        complete_contexts=portfolio['complete_retained_contexts'],verified_canonical_references=refcount,
        continued_from=ancestors,previously_completed_ids_not_replayed=sorted(previous),
        automatic_promotions=0,native_checker_budget=0,question_proposal_frozen_before_constructor_choice=True,
        one_actual_backend_instance=True,guards_and_source_arms_unchanged=True,
        fail_stop_boundary='No monkeypatch, SourceCard cast, reseal or repair of pinned/live-owner data.'))
    live, terminal, active, stats = None, None, None, None
    owners_closed = False
    done, errors = [], []
    # This is the first Source-related import. It is unreachable without the
    # separately pinned root readiness/profile review passing above.
    sys.path.insert(0,str(ROOT / 'apoly'))
    try:
        module = importlib.import_module(config['backend'])
        live = module.AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data'])
        live.verify()
        for row in portfolio['requests']:
            if row['request_id'] in previous:
                continue
            active, actual, error = row, None, None
            try:
                actual = live.source.query(row['query'],limit=4)
                validate_result(actual,row,config)
                branch = 'returned-full-portfolio'
            except BaseException as exc:
                allowed = isinstance(exc,ValueError) and str(exc) in LITERAL_REJECTIONS
                error = dict(exception_type=type(exc).__name__,reason=str(exc),
                    bounded_literal_intent_rejection=allowed,mathematical_no_path_claimed=False)
                branch = 'bounded-literal-intent-rejection' if allowed else 'unexpected-error'
            status = 'FAIL' if branch == 'unexpected-error' else 'PASS'
            raw = write_new(out / row['anticipated_trace_suffix'],dict(schema=SCHEMA + ':ActualQueryRaw',
                status=status,branch=branch,frozen_proposal=row,full_context=row['full_context'],
                actual_query=actual,error=error,actual_public_source_call=True,
                source_query_branch_captured=True,native_checker_calls=0,automatic_promotions=0))
            qr = write_new(out / row['anticipated_trace_suffix'].removesuffix('.json.gz').__add__('.receipt.json'),
                dict(schema=SCHEMA + ':QueryReceipt',status=status,branch=branch,
                    request_id=row['request_id'],raw=raw,frozen_proposal_sha256=digest(row),
                    source_query_branch_captured=True,automatic_promotions=0))
            captured = dict(request_id=row['request_id'],kind=row['kind'],identity=row['identity'],
                query=row['query'],parents=row['target_parent_ids'],branch=branch,raw=raw,query_receipt=qr,
                frozen_proposal_sha256=digest(row),exact_original_parent_question=row['exact_original_parent_question'],
                source_query_branch_captured=True,automatic_promotions=0,native_checker_calls=0,full_question_closed=False)
            (errors if status == 'FAIL' else done).append(captured)
            print('CHECKPOINT prospective ' + row['request_id'] + ' ' + branch,flush=True)
            if status == 'FAIL':
                raise RuntimeError('Unexpected actual public Source branch preserved: ' + error['reason'])
            live.verify()
        live.verify()
        stats = dict(live._snapshot.statistics) if getattr(live,'_snapshot',None) else dict(mode='full-sha')
        for r in pins.values():
            verifier.verify_pin(r)
    except BaseException as exc:
        terminal = exc
    finally:
        if live is not None:
            try:
                live.close()
                owners_closed = True
            except BaseException as exc:
                if terminal is None:
                    terminal = exc
    complete = {**previous,**{r['request_id']:r for r in done}}
    success = terminal is None and len(complete) == portfolio['request_count']
    receipt = dict(schema=SCHEMA + (':ExecutionReceipt' if success else ':ExecutionFailure'),
        status='PASS' if success else 'FAIL',ended_utc=now(),campaign='theory368',portfolio=pref,freeze=freeze,
        runtime_configuration=ready['runtime_configuration'],runtime_review=ready['runtime_review'],
        requests=list(complete.values()),request_count=len(complete),expected_request_count=portfolio['request_count'],
        new_public_source_calls=len(done) + len(errors),consumed_previous_branches_without_replay=len(previous),
        full_source_portfolios=sum(r['branch'] == 'returned-full-portfolio' for r in complete.values()),
        bounded_literal_rejections=sum(r['branch'] == 'bounded-literal-intent-rejection' for r in complete.values()),
        exact_original_parent_count=sum(r['exact_original_parent_question'] for r in complete.values()),
        uncaptured_branches=0,unexpected_error_branches=errors,
        pending_request_ids=[rid for rid in by_id if rid not in complete],continued_from=ancestors,
        verification_statistics=stats,actual_backend=config['backend'],automatic_promotions=0,
        native_checker_calls=0,native_constructor_calls=0,full_parent_closures=0,
        all_actual_owners_closed=owners_closed,corpus_mirror_mutated=False,
        mathematical_completion_claimed=False,
        all_frozen_requests_executed_with_complete_branch_capture=success,
        authority='Actual public Source retrieval evidence only; source verification, receiver mathematics and promotion are separate.')
    if terminal:
        receipt.update(error_type=type(terminal).__name__,reason=str(terminal),active_request_id=active['request_id'] if active else None)
    ref = write_new(out / ('receipt.json' if success else 'failure.json'),receipt)
    print(('PASS' if success else 'FAIL') + ' prospective ' + str(ref),flush=True)
    return 0 if success else 1


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--portfolio',default='campaign-code/theory368/scope-design/prospective-portfolio-v1.json')
    p.add_argument('--ready',required=True)
    p.add_argument('--run-id',default='prospective-v1')
    p.add_argument('--continue-from',action='append',default=[])
    raise SystemExit(run(p.parse_args()))
