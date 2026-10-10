"""Cheap actual new-address written retrieval; never construct a Source owner."""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def main():
    target = HERE / 'installed-validation-receipt-v4.json'
    if target.exists():
        raise FileExistsError('Review evidence is append-only: ' + str(target))
    config = json.loads((ROOT / 'search-current.json').read_text())
    manifest = json.loads((ROOT / config['reviewed_frontier']['manifest']['path']).read_text())
    records = [row for library in manifest['libraries']
               for row in json.loads((ROOT / library['records']['path']).read_text())['records']]
    address = records[0]['id']
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    recipes = [
        ('actual-current-reviewed-only-query', 'apoly/current_atlas_search.py',
         ['query', address, '--reviewed-only', '--limit', '1'], 0),
        ('actual-standalone-info', 'apoly/reviewed_frontier_search.py', ['info'], 0),
        ('actual-current-invalid-display-cap', 'apoly/current_atlas_search.py',
         ['query', address, '--reviewed-only', '--limit', '0'], 2),
        ('actual-current-no-implicit-reviewed-receiver-binding', 'apoly/current_atlas_search.py',
         ['query', address, '--reviewed-only', '--receiver-scope', 'fixture-scope'], 2),
    ]
    rows = []
    for name, entrypoint, arguments, expected_code in recipes:
        process = subprocess.run([sys.executable, str(ROOT / entrypoint), *arguments],
                                 cwd=ROOT, env=environment, capture_output=True, text=True, timeout=30)
        output = json.loads(process.stdout if expected_code == 0 else process.stderr)
        passed = process.returncode == expected_code and output.get('automatic_promotions') == 0
        if name == 'actual-current-reviewed-only-query':
            reviewed = output['result']['reviewed_frontier']
            passed = (passed and reviewed['matches'][0]['id'] == address
                      and reviewed['library_records'] == len(records)
                      and reviewed['native_checker_calls'] == 0 and reviewed['Source_instances'] == 0
                      and reviewed['receiver_scope_binding'] is False
                      and reviewed['Source_receiver_scope_applies_to_this_arm'] is False
                      and reviewed['matches'][0]['record']['semantic_executable'] is False)
        elif name == 'actual-standalone-info':
            passed = passed and output['records'] == len(records) and output['native_execution'] is False
        else:
            passed = passed and not process.stdout and output['status'] == 'rejected'
        rows.append(dict(case=name, entrypoint=entrypoint, arguments=arguments,
                         exit_code=process.returncode, output=output,
                         opposite_stream_empty=not (process.stderr if expected_code == 0 else process.stdout),
                         status='PASS' if passed else 'FAIL'))
    output = dict(schema='Theory369ActualNewAddressWrittenReview-v4',
                  status='PASS' if all(row['status'] == 'PASS' for row in rows) else 'FAIL',
                  review_script=pin(Path(__file__)), configuration=pin(ROOT / 'search-current.json'),
                  immutable_configuration=pin(ROOT / config['immutable_configuration']),
                  installed_operators=[pin(ROOT / ref['path'])
                                       for ref in config['reviewed_frontier']['operator_dependencies']],
                  reviewed_records=len(records), exact_record_address=address, cases=rows,
                  Source_instances=0, native_checker_calls=0, live_mutations=0,
                  scope='Actual installed new entrypoint reviewed-only arm and standalone info; no combined Source replay',
                  zero_Source_basis='Reviewed-only branch bypasses frozen.dispatch; standalone service imports no Source backend; rejected inputs stop before dispatch')
    target.write_text(json.dumps(output, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status=output['status'], records=len(records),
                          cases=len(rows), receipt=str(target.relative_to(ROOT))), indent=2))


if __name__ == '__main__':
    main()
