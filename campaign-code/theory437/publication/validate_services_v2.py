#!/usr/bin/env python3
"""Exercise actual public wrappers on changed and hostile supplied receivers."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import subprocess
import sys
from publish_admitted_v1 import ROOT, HERE, encode, pin, need


def write_once(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    need(not path.exists() or path.read_bytes() == raw, 'Different old validation output; version it')
    if not path.exists():
        path.write_bytes(raw)


def run_case(case):
    row, label, request, expected = case
    command = [sys.executable, row['implementation']['path'], row['id'], request]
    proc = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=270)
    out = json.loads(proc.stdout)
    need(out['schema'] == 'Theory437CheckedServiceResponse-v1' and
         type(out['automatic_promotions']) is int and out['automatic_promotions'] == 0,
         'Wrapper output authority failure')
    need(proc.returncode == (0 if expected else 2) and
         out['status'] == ('checked' if expected else 'guard-rejected'),
         'Unexpected receiver outcome: ' + row['id'] + '/' + label)
    output = HERE / 'services/runtime' / (row['id'] + '-' + label + '-output-v1.json')
    write_once(output, encode(out))
    if row['id'] == 't437-octic-pham-descent-checked-v1' and label == 'additional-valid-1':
        need(out['child_output']['ambient_integral_under_written_period_theorem'] is False,
             'Nonintegral separator was incorrectly certified integral')
    return dict(service=row['id'], case=label, request=pin(request), expected_accept=expected,
        exit_code=proc.returncode, status=out['status'], output=pin(str(output.relative_to(ROOT))),
        stderr=proc.stderr.decode(), command=command)


def main():
    candidate_path = HERE / 'candidate-services-v1.json'
    original = candidate_path.read_bytes()
    doc = json.loads(original)
    cases = []
    for row in doc['services']:
        for label in ('positive', 'changed'):
            cases.append((row, label, row[label]['path'], True))
        for i, ref in enumerate(row.get('additional_valid', [])):
            cases.append((row, 'additional-valid-' + str(i + 1), ref['path'], True))
        for i, ref in enumerate(row['hostiles']):
            cases.append((row, 'hostile-' + str(i + 1), ref['path'], False))
    duplicate = HERE / 'services/requests/duplicate-key-v1.json'
    write_once(duplicate, b'{"schema":"wrong","schema":"wrong-again"}\n')
    cases.append((doc['services'][0], 'duplicate-key', str(duplicate.relative_to(ROOT)), False))
    oversized = HERE / 'services/requests/oversized-v1.json'
    write_once(oversized, b' ' * 65537)
    cases.append((doc['services'][0], 'oversized', str(oversized.relative_to(ROOT)), False))
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(run_case, cases))
    need(candidate_path.read_bytes() == original, 'Candidate contracts changed during validation')
    report = dict(schema='Theory437ServiceWrapperValidation-v1', status='PASS',
        candidate_contracts=pin(str(candidate_path.relative_to(ROOT))),
        implementation=pin(str(Path(__file__).relative_to(ROOT))), cases=results,
        accepted=sum(r['expected_accept'] for r in results), rejected=sum(not r['expected_accept'] for r in results),
        root_admission_performed=False, independent_review=False,
        authority='Actual wrapper execution only; mathematics and root admission remain separate.',
        automatic_promotions=0)
    destination = HERE / 'service-validation-v1.json'
    write_once(destination, encode(report))
    print(json.dumps(dict(status='PASS', accepted=report['accepted'], rejected=report['rejected'],
        receipt=pin(str(destination.relative_to(ROOT)))), indent=2))


if __name__ == '__main__':
    main()
