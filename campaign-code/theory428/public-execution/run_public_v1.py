"""Bounded public428 execution audit; writes only this owned directory.

All service calls use the published qualified dispatcher with its full registry.
All written queries use actual public428 CLIs with the cumulative library.
The receipt is advisory and confers no mathematical/source/native authority.
"""
from __future__ import annotations
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONFIG = 'theory428-search-current-v1.json'
CONTRACTS = 'campaign-code/theory428/publication-engineering/service-inputs-v2/candidate-service-contracts.json'
DISPATCH = ['python3', '-B', 'apoly/checked_source_service_qualified.py', '--config', CONFIG]
REVIEWED = ['python3', '-B', 'apoly/reviewed_frontier_qualified_428.py', '--config', CONFIG]
COMBINED = ['python3', '-B', 'apoly/current_atlas_search_qualified_428.py', '--config', CONFIG]
SAGE_COMBINED = ['bash', 'campaign-code/theory361/run-python.sh', 'apoly/current_atlas_search_qualified_428.py', '--config', CONFIG]
NOHIT = 'zzqpublic428absenttoken937461'


def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads((ROOT / path).read_bytes())


def put(path, value):
    path = HERE / path
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise ValueError('Append-only audit artifact already exists: ' + str(path))
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n')
    return pin(path)


def command(out, name, argv, timeout=1200):
    start = time.monotonic()
    began = datetime.now(timezone.utc).isoformat()
    timed_out = False
    try:
        proc = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=timeout)
        output, errors, exit_code = proc.stdout, proc.stderr, proc.returncode
    except subprocess.TimeoutExpired as error:
        output, errors, exit_code = error.stdout or b'', error.stderr or b'', 124
        timed_out = True
    elapsed = time.monotonic() - start
    stdout = HERE / out / (name + '.stdout.json')
    stderr = HERE / out / (name + '.stderr.txt')
    stdout.parent.mkdir(parents=True, exist_ok=True)
    if stdout.exists() or stderr.exists():
        raise ValueError('Refusing to overwrite command evidence: ' + name)
    stdout.write_bytes(output)
    stderr.write_bytes(errors)
    parsed = None
    error = None
    try:
        parsed = json.loads(output)
    except (ValueError, UnicodeDecodeError):
        pass
    try:
        error = json.loads(errors)
    except (ValueError, UnicodeDecodeError):
        pass
    receipt = dict(name=name, argv=argv, cwd=str(ROOT), started_utc=began,
                   elapsed_seconds=round(elapsed, 6), exit_code=exit_code,
                   harness_timeout_seconds=timeout, timed_out=timed_out,
                   stdout=pin(stdout), stderr=pin(stderr))
    return receipt, parsed, error


def mutate(q, kind):
    q = deepcopy(q)
    if kind == 'wrong-schema':
        q['schema'] = 'Theory428WrongRequestSchema-v1'
        mutation = '/schema'
    elif kind == 'wrong-receiver':
        if 'receiver' in q:
            q['receiver'] = 'unadmitted-other-receiver'
            mutation = '/receiver'
        elif q.get('kind') == 'sheetflip':
            q['surface'] = 'unadmitted-other-surface'
            mutation = '/surface'
        elif q.get('kind') == 'octic-class':
            q['branch_k'] = 3
            mutation = '/branch_k (outside literal retained branch receiver)'
        else:
            raise ValueError('Unknown receiver shape')
    elif kind == 'wrong-operation':
        if 'operation' in q:
            q['operation'] = 'unsupported-operation'
            mutation = '/operation'
        elif 'nodes' in q:
            q['nodes'][0]['action'] = 'unsupported-action'
            mutation = '/nodes/0/action'
        elif 'kind' in q:
            q['kind'] = 'unsupported-kind'
            mutation = '/kind'
        elif 'claim' in q:
            q['claim'] = 'unsupported-full-operation'
            mutation = '/claim'
        else:
            q['operation'] = 'unsupported-operation'
            mutation = '/operation (extra operation key on fixed-operation service)'
    else:
        raise ValueError(kind)
    return q, mutation


def service_job(out, row, mode):
    mutation = None
    if mode in ('positive', 'changed'):
        path = row[mode]['path']
        assert pin(path) == row[mode]
    else:
        q, mutation = mutate(read(row['positive']['path']), mode)
        path = put(out + '/requests/' + row['id'] + '-' + mode + '.json', q)['path']
    before = pin(path)
    receipt, value, error = command(out + '/commands', row['id'] + '-' + mode,
                                    DISPATCH + ['execute', row['id'], '--input', path])
    receipt.update(service=row['id'], case=mode, input=before,
                   input_unchanged=pin(path) == before, mutation=mutation)
    positive = mode in ('positive', 'changed')
    success = (receipt['exit_code'] == 0 and isinstance(value, dict)
               and value.get('status') == 'checked'
               and value.get('schema') == 'CheckedSourceServiceInvocation-v2'
               and value.get('service') == row['id']
               and value.get('automatic_promotions') == 0
               and value.get('native_source_port') is False
               and value.get('atlas_mutated') is False
               and value.get('output', {}).get('schema') == 'Theory428CheckedServiceResponse-v1'
               and value.get('output', {}).get('child_status') == 'PASS'
               and value.get('output', {}).get('child_output', {}).get('status') == 'PASS')
    refused = (receipt['exit_code'] == 2 and isinstance(value, dict)
               and value.get('status') == 'guard-rejected'
               and value.get('output', {}).get('status') == 'guard-rejected')
    receipt.update(expected='checked-with-child-PASS' if positive else 'guard-rejected',
                   observed_status=value.get('status') if isinstance(value, dict) else None,
                   reason=(value or {}).get('output', {}).get('reason'),
                   pass_check=bool((success if positive else refused) and receipt['input_unchanged']))
    put(out + '/receipts/' + row['id'] + '-' + mode + '.json', receipt)
    print(json.dumps(dict(case=receipt['name'], seconds=receipt['elapsed_seconds'], passed=receipt['pass_check'])), flush=True)
    return receipt


def services(out, workers):
    rows = read(CONTRACTS)['services']
    rcpt, discovered, _ = command(out + '/commands', 'service-discovery-t428', DISPATCH + ['list', '--query', 't428'])
    allrcpt, alldiscovered, _ = command(out + '/commands', 'service-discovery-all', DISPATCH + ['list'])
    discovered_ids = [r['id'] for r in (discovered or {}).get('matches', [])]
    expected_ids = [r['id'] for r in rows]
    discovery_ok = rcpt['exit_code'] == 0 and sorted(discovered_ids) == sorted(expected_ids)
    jobs = [(row, mode) for row in rows for mode in ('positive', 'changed', 'wrong-receiver', 'wrong-operation', 'wrong-schema')]
    results = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        pending = [pool.submit(service_job, out, row, mode) for row, mode in jobs]
        for future in as_completed(pending):
            results.append(future.result())
    results.sort(key=lambda r: r['name'])
    total = len((alldiscovered or {}).get('matches', []))
    oldconfig = read('theory427-search-current-v2.json')
    oldrows = read(oldconfig['checked_source_services']['manifest']['path'])['services']
    newrows = read(read(CONFIG)['checked_source_services']['manifest']['path'])['services']
    inherited_exact = newrows[:len(oldrows)] == oldrows
    receipt = dict(schema='Theory428PublicServiceExecutionReview-v1', status='PASS' if discovery_ok and allrcpt['exit_code'] == 0 and total == 354 and inherited_exact and all(r['pass_check'] for r in results) else 'FAIL',
                   current_configuration=pin(CONFIG), harness=pin(__file__), candidate_contracts=pin(CONTRACTS),
                   dispatcher=pin('apoly/checked_source_service_qualified.py'), discovery=rcpt,
                   all_service_discovery=allrcpt, discovered_new_service_ids=discovered_ids,
                   measured_total_services=total, measured_new_services=len(discovered_ids),
                   inherited_service_contract_prefix_exact=inherited_exact,
                   cases=results, positive_changed_cases=sum(r['case'] in ('positive', 'changed') for r in results),
                   hostile_cases=sum(r['case'] not in ('positive', 'changed') for r in results),
                   automatic_promotions=0, source_credit=0, mathematical_credit=0,
                   native_execution=False, root_adjudicated=False,
                   authority='Advisory actual public-dispatch execution; root integration required. No inherited mathematics replay.')
    put(out + '/service-review.json', receipt)
    print(json.dumps({k: receipt[k] for k in ('status', 'measured_total_services', 'measured_new_services', 'positive_changed_cases', 'hostile_cases')}))


def installed_records():
    config = read(CONFIG)
    manifest = read(config['reviewed_frontier']['manifest']['path'])
    records = []
    for lib in manifest['libraries']:
        if lib['campaign'] == 'Theory428':
            records.extend(read(lib['records']['path'])['records'])
    return records


def search_job(out, route, question):
    prefix = REVIEWED if route == 'reviewed' else COMBINED
    argv = prefix + ['query', question, '--limit', '1']
    if route == 'combined':
        argv += ['--reviewed-only']
    receipt, value, error = command(out + '/commands', route + '-' + question, argv)
    query = (value or {}) if route == 'reviewed' else (value or {}).get('result', {}).get('reviewed_frontier', {})
    matches = (query or {}).get('matches', [])
    expected = len(matches) == 0 if question == NOHIT else len(matches) == 1 and matches[0]['id'] == question and matches[0]['exact_address'] is True
    receipt.update(route=route, query=question, library_records=(query or {}).get('library_records'),
                   matched_ids=[r['id'] for r in matches], pass_check=bool(receipt['exit_code'] == 0 and expected and query.get('library_records') == 4099),
                   native_checker_calls=query.get('native_checker_calls'), Source_instances=query.get('Source_instances'),
                   automatic_promotions=query.get('automatic_promotions'),
                   returned_callable_services=matches[0]['record'].get('callable_services', []) if matches else [])
    put(out + '/receipts/' + route + '-' + question + '.json', receipt)
    print(json.dumps(dict(case=receipt['name'], seconds=receipt['elapsed_seconds'], passed=receipt['pass_check'])), flush=True)
    return receipt


def search(out, workers):
    config_before = pin(CONFIG)
    records = installed_records()
    expected_ids = [r['id'] for r in records]
    info_receipts = []
    for name, argv in [('reviewed-info', REVIEWED + ['info']), ('combined-info', SAGE_COMBINED + ['info'])]:
        receipt, value, error = command(out + '/commands', name, argv)
        info = (value or {}) if name == 'reviewed-info' else (value or {}).get('result', {}).get('reviewed_frontier', {})
        receipt.update(records=(info or {}).get('records'), pass_check=bool(receipt['exit_code'] == 0 and info.get('records') == 4099 and set(expected_ids) <= set(info.get('ids', []))))
        info_receipts.append(receipt)
        put(out + '/receipts/' + name + '.json', receipt)
        print(json.dumps(dict(case=name, seconds=receipt['elapsed_seconds'], passed=receipt['pass_check'])), flush=True)
    cli_ids = ['t428-root-c49-polarized-algebraic-envelope',
               't428-root-octic-integral-projective-norm-lattice',
               't428-geometry-octic', 't428-integral-q8',
               't428-analytic-entropy', 't428-root-actual-geometric-map-composition']
    query_jobs = [('reviewed', question) for question in cli_ids + [NOHIT]]
    query_jobs.append(('combined', 't428-geometry-octic'))
    results = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(search_job, out, route, question) for route, question in query_jobs]
        for future in as_completed(futures):
            results.append(future.result())
    batch_receipt, batch, _ = command(out + '/commands', 'persistent-all35',
        ['python3', '-B', str(HERE / 'query_all_v1.py'), '--config', CONFIG], timeout=3600)
    batch_receipt['pass_check'] = bool(batch_receipt['exit_code'] == 0 and batch and batch.get('status') == 'PASS'
                                      and batch.get('record_count') == 4099 and batch.get('exact_query_count') == 35)
    put(out + '/receipts/persistent-all35.json', batch_receipt)
    refused, _, error = command(out + '/commands', 'live-source-policy-refusal', SAGE_COMBINED + ['query', expected_ids[0], '--limit', '1'])
    refused.update(pass_check=bool(refused['exit_code'] == 2 and (error or {}).get('status') == 'rejected' and 'AGENTS.md' in (error or {}).get('reason', '')), reason=(error or {}).get('reason'))
    put(out + '/receipts/live-source-policy-refusal.json', refused)
    linked = [{'record_id': r['id'], 'service_ids': r.get('callable_services', [])} for r in records if r.get('callable_services')]
    service_ids = {r['id'] for r in read(CONTRACTS)['services']}
    linked_ids = {ident for row in linked for ident in row['service_ids']}
    by_record = {r['id']: r.get('callable_services', []) for r in records}
    link_ok = len(linked) == 15 and linked_ids == service_ids and all(
        r['returned_callable_services'] == by_record[r['query']]
        for r in results if r['query'] != NOHIT) and all(
            r['result']['matches'][0]['record'].get('callable_services', []) == by_record[r['question']]
            for r in (batch or {}).get('queries', []))
    baseline = read('theory427-search-current-v2.json')
    current = read(CONFIG)
    inherited_fields = {k: current[k] == baseline[k] for k in ('backend', 'data', 'runtime_revision', 'entrypoint')}
    receipt = dict(schema='Theory428PublicSearchExecutionReview-v1',
                   status='PASS-WITH-EXPLICIT-GUARDS' if all(r['pass_check'] for r in info_receipts + results + [refused, batch_receipt]) and link_ok and all(inherited_fields.values()) and config_before == pin(CONFIG) else 'FAIL',
                   current_configuration=config_before, current_manual=pin('theory428-search-manual-v1.md'), harness=pin(__file__),
                   persistent_query_harness=pin(HERE / 'query_all_v1.py'),
                   info=info_receipts, queries=sorted(results, key=lambda r: r['name']),
                   persistent_full_backend_query_batch=batch_receipt,
                   live_Source_refusal=refused, written_service_links=linked,
                   measured_written_service_records=len(linked), measured_linked_unique_services=len(linked_ids), link_check=link_ok,
                   measured_new_records=len(records), measured_new_scoped=sum(r['record_kind'] == 'scoped-result' for r in records),
                   measured_cumulative_records=info_receipts[0]['records'], full_current_library_used=True,
                   baseline_configuration=pin('theory427-search-current-v2.json'),
                   inherited_runtime_fields_unchanged=inherited_fields,
                   automatic_promotions=0, source_credit=0, mathematical_credit=0, root_adjudicated=False,
                   native_execution='Separately owned by root; no native execution credit in this receipt.',
                   limitations=['Retrieval matches carry written guards only.', 'No-hit is bounded by the pinned library, literal query and display cap.', 'Historical Source query remains unavailable in the live changed AGENTS policy.', 'No new native Source ports or mathematical claims are created.'])
    put(out + '/search-review.json', receipt)
    print(json.dumps({k: receipt[k] for k in ('status', 'measured_written_service_records', 'measured_linked_unique_services', 'measured_new_records')}))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('mode', choices=['services', 'search'])
    p.add_argument('--out', required=True)
    p.add_argument('--workers', type=int, default=2)
    a = p.parse_args()
    if '/' in a.out or a.out in ('.', '..') or not 1 <= a.workers <= 4:
        raise ValueError('Simple owned output directory and one to four workers required')
    if not (ROOT / CONFIG).is_file():
        raise ValueError('Installed immutable428 configuration required')
    (services if a.mode == 'services' else search)(a.out, a.workers)


if __name__ == '__main__':
    main()
