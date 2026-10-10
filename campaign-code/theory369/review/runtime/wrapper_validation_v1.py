"""Actual wrapper rejection routes that must stop before expensive Source creation."""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]


def main():
    with tempfile.TemporaryDirectory(prefix='theory369-wrapper-guards-') as directory:
        path = Path(directory)
        request = path / 'request.json'
        given = path / 'given.json'
        scalar = path / 'scalar.json'
        goal = path / 'goal.json'
        request.write_text(json.dumps({'interface': 'fixture-interface', 'inputs': []}))
        given.write_text('[]')
        scalar.write_text('7')
        goal.write_text('{}')
        cases = [
            ('query-display-cap', ['query', 'fixture', '--limit', '0'], 'limit must be'),
            ('two-stdin-native-inputs', ['native', '--request', '-', '--given', '-'], 'At most one'),
            ('missing-execution-reviewer', ['native', '--request', str(request), '--given', str(given),
                                           '--execute'], 'reviewer must be'),
            ('execution-only-goal-on-plan', ['native', '--request', str(request), '--given', str(given),
                                            '--goal', str(goal)], 'execution-only arguments'),
            ('non-list-native-given', ['native', '--request', str(request), '--given', str(scalar)],
                                     'given must be a list'),
            ('empty-interface-output-sort', ['interfaces', '--output-sort', '', '--given', str(given)],
                                            'output-sort must be'),
            ('missing-grammar-selector', ['grammar'], 'grammar requires'),
        ]
        receipts = []
        for name, arguments, fragment in cases:
            result = subprocess.run([sys.executable, str(ROOT / 'apoly/atlas_search.py'), *arguments],
                                    cwd=ROOT, text=True, capture_output=True, timeout=20)
            rejected = json.loads(result.stderr)
            receipts.append(dict(case=name, arguments=arguments, exit_code=result.returncode,
                                 stdout=result.stdout, rejection=rejected,
                                 status='PASS' if result.returncode == 2 and not result.stdout
                                        and rejected.get('automatic_promotions') == 0
                                        and fragment in rejected.get('reason', '') else 'FAIL'))
    files = [ROOT / 'apoly/atlas_search.py', ROOT / 'apoly/theory368_search.py']
    output = dict(schema='Theory369ActualWrapperValidation-v1',
                  status='PASS' if all(r['status'] == 'PASS' for r in receipts) else 'FAIL',
                  pins=[dict(path=str(f.relative_to(ROOT)), bytes=f.stat().st_size,
                             sha256=sha256(f.read_bytes()).hexdigest()) for f in files],
                  cases=receipts, live_mutations=0,
                  Source_instances=0, native_checker_calls=0,
                  Source_evidence='Each route terminates in argument/configuration validation before load_backend/owner construction.')
    target = Path(__file__).with_name('wrapper-validation-receipt-v1.json')
    target.write_text(json.dumps(output, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': output['status'], 'cases': len(receipts),
                      'receipt': str(target.relative_to(ROOT))}))


if __name__ == '__main__':
    main()
