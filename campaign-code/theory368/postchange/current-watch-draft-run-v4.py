"""Inactive bounded read-only current metadata runner; no Source/owner imports."""
from pathlib import Path
from collections import Counter
from copy import deepcopy
from types import SimpleNamespace
import argparse
import fcntl
import os
import runpy
import sys
import time

sys.dont_write_bytecode = True
C = runpy.run_path(str(Path(__file__).with_name('current-watch-draft-common-v3.py')))
ROOT, OWN, OUTPUT = C['ROOT'], C['OWN'], C['OUTPUT']
read, pin, require, verify, pinned = [C[n] for n in ('read', 'pin', 'require', 'verify', 'pinned')]


def validate_ready(ready_path):
    ready = read(ready_path)
    require(ready.get('schema') == 'Theory368PostpublicationMetadataReady-v1' and
            ready.get('authorized_by') == '/root' and ready.get('automatic_promotions') == 0 and
            all(ready.get(k) is True for k in ('root_reviewed', 'exact_function_AST_closure_reviewed',
                'current_closed_owner_and_cache_witnesses_reviewed', 'arm_execution_authorized')),
            'Root-reviewed standalone current metadata readiness missing')
    require(ready.get('runner') == pin(__file__), 'Reviewed runner changed')
    plan = pinned(ready['plan'])
    require(plan.get('schema') == 'Theory368PostpublicationMetadataExecutionPlan-v1' and
            plan.get('automatic_promotions') == 0 and plan.get('display_cap') == 4 and
            plan.get('native_checker_budget') == 0 and plan.get('total_request_count', 0) > 0 and
            plan.get('query_limit') == plan['total_request_count'], 'Changed complete current metadata budget')
    inputs = pinned(plan['actual_inputs'])
    cfg, warm = C['gate_inputs'](inputs)
    require(plan['configuration'] == inputs['configuration'] and plan['actual_backend'] == cfg['backend'] and
            plan['publication'] == inputs['publication'] and
            plan['closed_current_operator'] == inputs['closed_current_operator'] and
            plan['existing_closed_warm_cache'] == warm,
            'Prepared actual current owner/configuration/receipt bindings changed')
    for ref in plan['canonical_data_pins'] + plan['code_pins']:
        verify(ref)
    require(pin(__file__) in plan['code_pins'], 'Plan omitted this exact runner')
    spec = pinned(plan['public_definition_spec'])
    require(C['definition_spec']() == spec, 'Exact public function-level metadata closure changed')
    deck = pinned(plan['inventory'])
    requests = deck['requests']
    require(len(requests) == plan['total_request_count'] == deck['planned_total_request_count'] and
            len({r['request_id'] for r in requests}) == len(requests) and
            deck['original_request_count'] == 293 and deck['root_scientific_request_count'] == 44 and
            deck['root_scientific_adjudication'] == plan['root_scientific_adjudication'] and
            len(requests) == deck['original_request_count'] + deck['root_scientific_request_count'] + deck['additional_request_count'],
            'Complete original293/scientific44 requests changed')
    preparer = runpy.run_path(str(OWN / 'current-watch-draft-prepare-v5.py'))
    additional = deck.get('additional_metadata_portfolio')
    rebuilt = preparer['inventory'](additional['path'] if additional else None)
    require(rebuilt == deck and additional == inputs.get('additional_metadata_portfolio'),
            'Exact complete base plus supplemental query portfolio changed')
    for row in requests:
        C['verify_record'](row['full_context'])
    require(plan['output_root'] == str(OUTPUT.relative_to(ROOT)) and
            all((OUTPUT / 'queries' / r['kind']).is_dir() for r in requests) and
            not any((OUTPUT / n).exists() for n in ('freeze.json', 'receipt.json', 'failure.json')),
            'Missing precreated routes or occupied historical run')
    #No repo index, Source, lowerer or managed owner module was imported above.
    forbidden = [m for m in sys.modules if 'live_search' in m or m.rsplit('.', 1)[-1] in
        {'theory323_source', 'theory323_source_index', 'theory323_cache',
         'theory267_retrieval', 'theory258_search', 'theory258_lowering',
         'theory253_global_index', 'persistent_federated_atlas'}]
    require(not forbidden, 'Owner/index module imported before actual gates: ' + repr(forbidden))
    return ready, plan, inputs, cfg, warm, spec, deck


def context_pin_snapshot(ready_path, ready, plan, inputs, deck):
    """Capture exact referenced repository evidence before metadata activation.

    Follow the request containers and the explicitly consumed portfolios/reviews.
    Every repository pin embedded in those documents is rechecked at the end.
    Corpus/external cache witnesses are separate inherited/external checks; this
    function does not import modules or open arbitrary pinned source PDFs.
    """
    refs, containers = {}, {}

    def collect(value):
        if isinstance(value, dict):
            if {'path', 'bytes', 'sha256'} <= set(value):
                p = Path(value['path'])
                if not p.is_absolute() and '..' not in p.parts:
                    ref = {k: deepcopy(value[k]) for k in ('path', 'bytes', 'sha256')}
                    require(p.as_posix() == ref['path'], 'Nonliteral repository context pin')
                    require(ref['path'] not in refs or refs[ref['path']] == ref,
                            'Conflicting referenced context pins: ' + ref['path'])
                    refs[ref['path']] = ref
            for key, item in value.items():
                if key != 'existing_closed_warm_cache':
                    collect(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                collect(item)

    def container(ref):
        collect(ref)
        if ref['path'] not in containers:
            value = pinned(ref)
            containers[ref['path']] = value
            collect(value)
        return containers[ref['path']]

    collect(pin(ready_path))
    for value in (ready, plan, inputs, deck):
        collect(value)
    container(deck['original_portfolio'])
    container(plan['root_scientific_adjudication'])
    extra = deck.get('additional_metadata_portfolio')
    if extra:
        portfolio = container(extra)
        container(portfolio['descriptor'])
        container(portfolio['root_supplement_adjudication'])
    for request in deck['requests']:
        container(request['full_context']['manifest'])
    #Scope aliases resolve through pinned registries in the complete request
    #containers; their referenced bytes are checked, without replaying old work.
    for ref in refs.values():
        verify(ref)
    return [deepcopy(ref) for ref in refs.values()]


def run(ready_path):
    ready, plan, inputs, cfg, warm, spec, deck = validate_ready(ready_path)
    required = context_pin_snapshot(ready_path, ready, plan, inputs, deck)
    freeze = C['output_write']('freeze.json', dict(schema='Theory368PostpublicationMetadataFreeze-v1',
        automatic_promotions=0, started_utc=C['now'](), plan=pin(ready['plan']['path']), ready=pin(ready_path),
        configuration=plan['configuration'], actual_backend=cfg['backend'], publication=plan['publication'],
        closed_current_operator=plan['closed_current_operator'], inventory=plan['inventory'],
        complete_context_root=plan['root_scientific_adjudication'],
        complete_original293_and_scientific44=True, additional_queries=deck['additional_request_count'],
        planned_query_count=len(deck['requests']), full_Source_instances=0, native_checker_calls=0,
        no_owner_or_repository_index_module_import=True))
    lease, connection = None, None
    initial, final, failure = None, None, None
    results = []
    hash_checks, query_attempts, query_returns, end_pin_checks = 0, 0, 0, 0
    started = time.perf_counter()
    try:
        #The actual current owner is already closed. Take the existing read-only
        #lease before immutable SQLite access and recheck the exact cache bytes.
        lease = os.open(warm['lease']['path'], os.O_RDONLY | os.O_NOFOLLOW)
        fcntl.flock(lease, fcntl.LOCK_SH | fcntl.LOCK_NB)
        for key in ('database', 'entry_owner', 'cache_owner', 'lease'):
            C['verify_external'](warm[key])
        import sqlite3
        db = Path(warm['database']['path'])
        connection = sqlite3.connect(db.as_uri() + '?mode=ro&immutable=1', uri=True)
        connection.execute('PRAGMA query_only=ON')
        database_meta = dict(connection.execute('SELECT key,value FROM persistent_meta'))
        require(database_meta.get('root_digest') == warm['root_digest'],
                'Existing immutable cache does not represent current368 manifest')
        public = C['activate_public_metadata'](spec)
        grammar, gh = public['grammar_chain'](ROOT, cfg['data']['grammar'])
        coordinates, ch = public['coordinate_chain'](ROOT, cfg['data']['coordinates'])
        require(not set(gh) & set(ch), 'Grammar/coordinate metadata ID collision')
        handles = {**gh, **ch}
        projection = SimpleNamespace(atlas=SimpleNamespace(connection=connection), grammar=grammar,
            coordinates=coordinates, handle=lambda identity: handles[identity])
        index = public['DeterministicTextIndex'](public['metadata_rows'](projection))
        public['annotate'](SimpleNamespace(metadata=index, reviewed=SimpleNamespace(rows={})),
            read('theory267-coordinate-bindings.json'), read('theory269-source-clarifications.json'))
        family_map = pinned(plan['family_map'])
        require(family_map.get('adjudicated_by') == 'root' and family_map.get('automatic_promotions') == 0,
                'Actual current exact family display map lacks root review')
        lookup, all_ids = {}, set()
        for family in family_map['families']:
            for identity in family['exact_metadata_ids']:
                require(identity not in all_ids, 'Duplicate current exact display-family metadata binding')
                all_ids.add(identity)
                if identity in index.rows:
                    lookup[identity] = deepcopy(family)
        initial = public['seal'](index)
        hash_checks += 1
        require(initial == plan['expected_complete_metadata_index_digest'],
                'Current standalone metadata index differs from actual closed operator')
        for number, request in enumerate(deck['requests'], 1):
            query_attempts += 1
            actual = public['metadata_query'](index, lookup, request['query'], 4)
            query_returns += 1
            raw = C['output_write']('queries/' + request['kind'] + '/' + request['identity'] + '.json.gz',
                dict(schema='Theory368ActualPostpublicationMetadataRaw-v1', status='PASS',
                    automatic_promotions=0, actual_backend=cfg['backend'], configuration=plan['configuration'],
                    publication=plan['publication'], frozen_request=request, complete_context=request['full_context'],
                    proposal=actual, initial_index_digest=initial, root_reviewed_family_map=plan['family_map'],
                    standalone_metadata_only=True, actual_metadata_query_executed=True,
                    full_Source_called=False, source_theorem_verified=False,
                    native_checker_calls=0, native_constructor_calls=0, constructor_choice_still_separate=True))
            results.append(dict(request_id=request['request_id'], kind=request['kind'], identity=request['identity'],
                parents=request['target_parent_ids'], raw=raw, frozen_request_sha256=C['digest'](request),
                eligible_pool_count=actual['eligible_pool_count'], display_families=actual['independent_display_families'],
                raw_cap4_ids=[r['source_record']['id'] for r in actual['raw_cap4']],
                family_cap4_ids=[r['source_record']['id'] for r in actual['family_cap4']],
                top1_preserved=actual['top1_preserved'], automatic_promotions=0))
            if number % 25 == 0 or number == len(deck['requests']):
                print('CHECKPOINT current368 metadata ' + str(number) + '/' + str(len(deck['requests'])), flush=True)
        final = public['seal'](index)
        hash_checks += 1
        require(initial == final, 'Complete rows/features/postings/concepts changed during metadata run')
        for ref in required:
            verify(ref)
            end_pin_checks += 1
        for key in ('database', 'entry_owner', 'cache_owner', 'lease'):
            C['verify_external'](warm[key])
    except BaseException as exc:
        failure = dict(exception_type=type(exc).__name__, reason=str(exc))
    finally:
        if connection is not None:
            connection.close()
        if lease is not None:
            os.close(lease)
    success = failure is None and len(results) == len(deck['requests'])
    receipt = dict(schema='Theory368ActualPostpublicationMetadataReceipt-v1', status='PASS' if success else 'FAIL',
        automatic_promotions=0, actual_backend=cfg['backend'], configuration=plan['configuration'],
        publication=plan['publication'], installed_search=plan['installed_search'],
        prior_closed_current_operator=plan['closed_current_operator'], old_complete_Source293=plan['old_complete_Source293'],
        root_scientific_adjudication=plan['root_scientific_adjudication'], plan=pin(ready['plan']['path']), freeze=freeze,
        ended_utc=C['now'](), elapsed_seconds=time.perf_counter() - started,
        original_request_count=293, root_scientific_request_count=44,
        additional_request_count=deck['additional_request_count'],
        supplement_direction_ids=deck['supplement_direction_ids'],
        supplement_bound_parent_query_count=deck['supplement_bound_parent_query_count'], total_request_count=len(deck['requests']),
        completed_requests=len(results), request_count=len(results), requests=results,
        pending_request_ids=[r['request_id'] for r in deck['requests'] if r['request_id'] not in {x['request_id'] for x in results}],
        unexpected_error_branches=[] if failure is None else [failure], uncaptured_branches=0 if success else len(deck['requests'])-len(results),
        initial_complete_index_digest=initial, final_complete_index_digest=final, complete_index_hashes_run=hash_checks,
        referenced_context_pins=required, referenced_context_pin_count=len(required),
        referenced_context_pin_checks_at_start=len(required), referenced_context_pin_checks_at_end=end_pin_checks,
        all_referenced_context_pins_reverified=success and end_pin_checks == len(required),
        full_Source_calls=0, full_Source_instances=0, Source_or_owner_module_imports=0,
        standalone_public_metadata_query_calls=query_attempts, standalone_public_metadata_query_returns=query_returns,
        captured_metadata_query_results=len(results), native_checker_calls=0, native_constructor_calls=0,
        model_calls=0, cache_mirror_or_canonical_writes=0, metadata_owner_instantiations=0,
        all_raw_eligible_pools_preserved=success, top1_preservation_checked=success, exact_display_family_groups_preserved=success,
        captured_top1_check_count=len(results), captured_display_family_check_count=len(results),
        failed_batch_checkpoint_permanent=failure is not None,
        logical_metadata_query_bindings=deck['logical_metadata_query_bindings'],
        additional_metadata_query_bindings=deck['additional_metadata_query_bindings'],
        first_origin_claimed=False, source_verification_or_mathematical_construction_claimed=False,
        all_broader_parents_pending=True, mathematical_promotions=0, failure=failure,
        authority='Actual current368 standalone lexical metadata only; complete pools and root-reviewed display grouping. No full Source/native execution, theorem verification or guard inference.')
    rp = C['output_write']('receipt.json' if success else 'failure.json', receipt)
    print(dict(status=receipt['status'], metadata_queries=len(results), receipt=rp), flush=True)
    return 0 if success else 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ready', required=True)
    args = parser.parse_args()
    try:
        raise SystemExit(run(args.ready))
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print('FAIL-STOP before metadata activation: ' + str(exc), file=sys.stderr)
        raise SystemExit(2)
