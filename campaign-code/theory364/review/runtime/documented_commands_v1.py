"""Run actual changed current4 manual recipes, preserving every command output.

Unchanged historical entrypoints are read as documented boundaries. They are
not replayed as a trust ritual. One native recipe is changed-CLI compatibility.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import gzip
import json
import shlex
import subprocess
import time

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
OUT = OWN / 'cli-v1'


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def write_new(path, raw):
    with path.open('xb') as stream:
        stream.write(raw)


def zero(value):
    if type(value) is dict:
        if 'automatic_promotions' in value:
            assert type(value['automatic_promotions']) is int and value['automatic_promotions'] == 0
        for child in value.values():
            zero(child)
    elif type(value) is list:
        for child in value:
            zero(child)


def selector(args, name):
    return args[args.index(name) + 1]


def run(number, args):
    commands = {'info', 'query', 'grammar', 'coordinates', 'interfaces', 'native', 'mechanisms', 'chart'}
    command = next(arg for arg in args[2:] if arg in commands)
    stem = f'{number:02d}-{command}'
    started = time.monotonic()
    process = subprocess.run(args, cwd=ROOT, capture_output=True)
    stdout = process.stdout
    rawpath = OUT / (stem + '.stdout.gz')
    errpath = OUT / (stem + '.stderr')
    write_new(rawpath, gzip.compress(stdout, mtime=0))
    write_new(errpath, process.stderr)
    row = dict(number=number, command=args, subcommand=command,
               returncode=process.returncode, elapsed_seconds=time.monotonic()-started,
               stdout_sha256=sha256(stdout).hexdigest(), stdout_bytes=len(stdout),
               raw_compressed=pin(rawpath), stderr=pin(errpath),
               raw_result_captured=True, native_positive_checker_calls=0)
    try:
        assert process.returncode == 0, process.stderr.decode(errors='replace')
        actual = json.loads(stdout)
        assert actual['backend'] == 'theory364_live_search_current'
        assert actual['atlas_mutated'] is False
        zero(actual)
        result = actual['result']
        if command == 'info':
            assert result['backend'] == 'theory364_live_search_current'
            assert result['data'] == result['backend_declared_current']
        if command == 'query':
            assert result['current_root_adjudication'] == 'theory364-commitment-adjudication-v1.json'
            assert result['current_source_context_manifest'] == 'theory364-source-context-manifest-v1.json'
            assert result['current_manual_receiver_bindings']['native_checker_calls'] == 0
            assert result['current_manual_receiver_bindings']['native_input_inferred_from_question'] is False
            assert result['reviewed_external_source_candidates']['inventory']['path'] == 'theory364-external-sourcecards-v1.json'
        if command == 'grammar':
            expected = selector(args, '--output-sort')
            assert result['matches'] and all(r['declaration']['output_sort'] == expected for r in result['matches'])
            assert all(r['execution_binding_admitted_by_this_command'] is False for r in result['matches'])
        if command == 'coordinates' and '--id' in args:
            assert [r['declaration']['id'] for r in result['matches']] == [selector(args, '--id')]
        if command == 'interfaces':
            assert result['checker_calls'] == 0 and result['matched_interfaces']
        if command == 'native':
            assert result['mode'] == 'explicit-native-execution'
            execution = result['result']
            assert execution['status'] == 'constructed' and execution['checker_calls'] == 1 and execution['certificate'] is not None
            row['native_positive_checker_calls'] = 1
        row.update(status='PASS_ACTUAL_CHANGED_CURRENT4_OUTPUT', backend=actual['backend'])
    except Exception as error:
        row.update(status='FAIL_SAVED_ACTUAL_OUTPUT', error_type=type(error).__name__, error=str(error))
    write_new(OUT / (stem + '.receipt.json'), (json.dumps(row, indent=2, sort_keys=True)+'\n').encode())
    print(json.dumps(dict(checkpoint='documented-command', number=number, subcommand=command, status=row['status'], elapsed_seconds=row['elapsed_seconds'])), flush=True)
    return row


def main():
    config = json.loads((ROOT / 'search-current.json').read_text())
    assert config['backend'] == 'theory364_live_search_current', 'root current4 readiness required'
    assert (ROOT / 'search-current.json').read_bytes() == (ROOT / 'theory364-search-current-v1.json').read_bytes()
    manual = (ROOT / 'search-manual.md').read_bytes()
    assert manual == (ROOT / 'theory364-search-manual-v1.md').read_bytes()
    all_commands = [shlex.split(line) for line in manual.decode().splitlines() if line.startswith('./campaign-code/theory361/run-python.sh')]
    commands = [args for args in all_commands if len(args) > 1 and args[1] == 'apoly/theory364_search.py' and '--config' not in args]
    historical = [args for args in all_commands if args not in commands]
    assert commands and any('native' in args for args in commands)
    OUT.mkdir()
    freeze = dict(schema='Theory364IndependentDocumentedCommandFreeze-v1',
                  created_utc=datetime.now(timezone.utc).isoformat(), commands=commands,
                  current_command_count=len(commands), automatic_promotions=0,
                  checker_boundary='Exactly one explicit documented native compatibility execution; no new mathematical origin',
                  intentionally_unreplayed_historical_commands=historical,
                  historical_reason='Historical entrypoint/config/source paths unchanged; boundaries read from current manual, no unchanged trust replay',
                  inputs=[pin(ROOT / p) for p in ('search-current.json', 'theory364-search-current-v1.json',
                            'search-manual.md', 'theory364-search-manual-v1.md', 'apoly/theory364_search.py',
                            'campaign-code/theory364/review/runtime/documented_commands_v1.py')])
    write_new(OUT / 'freeze.json', (json.dumps(freeze, indent=2, sort_keys=True)+'\n').encode())
    start = time.monotonic()
    rows = []
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(run, number, args) for number, args in enumerate(commands, 1)]
        for future in as_completed(futures):
            rows.append(future.result())
    rows.sort(key=lambda row: row['number'])
    status = 'PASS' if all(row['status'] == 'PASS_ACTUAL_CHANGED_CURRENT4_OUTPUT' for row in rows) else 'FAIL_WITH_CAPTURED_COMMAND_OUTPUTS'
    receipt = dict(schema='Theory364IndependentActualDocumentedCommands-v1', status=status,
                   created_utc=datetime.now(timezone.utc).isoformat(),
                   authority='Actual changed current4 CLI recipe outputs; one native checker is compatibility only',
                   automatic_promotions=0, freeze=pin(OUT / 'freeze.json'), commands=rows,
                   documented_native_positive_compatibility_executions=sum(row['native_positive_checker_calls'] for row in rows),
                   original63_queries_replayed=0, historical_unchanged_commands_replayed=0,
                   mathematical_discovery_claimed=False, elapsed_seconds=time.monotonic()-start)
    write_new(OUT / 'documented-commands-receipt-v1.json', (json.dumps(receipt, indent=2, sort_keys=True)+'\n').encode())
    print(json.dumps(dict(status=status, commands=len(rows), elapsed_seconds=receipt['elapsed_seconds'])), flush=True)
    assert status == 'PASS'


if __name__ == '__main__':
    main()
