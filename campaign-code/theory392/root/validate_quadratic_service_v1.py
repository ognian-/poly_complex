"""Positive, changed-state and hostile public-envelope invocations."""
from pathlib import Path
from hashlib import sha256
import copy
import json
import os
import subprocess

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
A = R/'campaign-code/theory392/analytic'
def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())
tests = [(name, A/f'pb-{name}-input-v1.json', expected) for name, expected in
         [('bulk', 0), ('endpoint', 0), ('wrong-state', 2), ('physical-event', 2),
          ('uniform-spectrum', 2), ('rounded', 2)]]
base = json.loads(tests[0][1].read_bytes())
for label, change in [('boolean-depth', lambda d: d.update(depth=True)),
                      ('exponent-coefficient', lambda d: d['initial'][0].__setitem__(0, '1e999999')),
                      ('oversize-rational', lambda d: d['initial'][0].__setitem__(0, str(2**130))),
                      ('extra-field', lambda d: d.update(unchecked=True))]:
    data = copy.deepcopy(base)
    change(data)
    path = D/f'experiments/pb-public-{label}-input-v1.json'
    path.write_text(json.dumps(data)+'\n')
    tests.append((label, path, 2))
path = D/'experiments/pb-public-duplicate-input-v1.json'
path.write_text(json.dumps(base)[:-1]+',"depth":3}\n')
tests.append(('duplicate-key', path, 2))
rows = []
for name, path, expected in tests:
    argv = ['./campaign-code/theory361/run-python.sh',
            'campaign-code/theory392/root/quadratic_pb_service_v1.py', '--input', str(path.relative_to(R))]
    proc = subprocess.run(argv, cwd=R, env=dict(os.environ, OPENBLAS_NUM_THREADS='1'),
                          capture_output=True, timeout=30)
    if proc.returncode != expected:
        raise ValueError((name, proc.returncode, proc.stdout, proc.stderr))
    result = json.loads(proc.stdout)
    if expected == 0 and (result['schema'] != 'Theory392QuadraticPBResult-v1' or result['native_composable']):
        raise ValueError('Envelope mismatch')
    rows.append(dict(name=name, input=pin(path), argv=argv, expected_returncode=expected,
                     actual_returncode=proc.returncode, result=result, stderr=proc.stderr.decode()))
out = dict(schema='Theory392QuadraticPublicValidation-v1', status='PASS',
           implementation=pin(D/'quadratic_pb_service_v1.py'),
           finite_checker=pin(A/'quadratic_pb_v1.py'), cases=rows,
           no_infinite_claim_proved_by_finite_checks=True, automatic_promotions=0)
(D/'experiments/quadratic-service-validation-v1.json').write_text(json.dumps(out, sort_keys=True, indent=2)+'\n')
print(f'{len(rows)} actual public envelope calls passed')
