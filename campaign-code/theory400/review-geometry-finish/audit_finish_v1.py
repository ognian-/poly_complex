"""Bounded independent review checks. Writes only this review directory."""
from pathlib import Path
from fractions import Fraction
import hashlib
import importlib.util
import json
import math
import random
import subprocess
import sys

P = Path(__file__).resolve().parent
ROOT = P.parents[2]
G = ROOT / 'campaign-code/theory400/geometry'

def pin(path):
    path = Path(path)
    data = path.read_bytes()
    return {'path': str(path), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}

def write(name, value):
    (P / name).write_text(json.dumps(value, indent=2) + '\n')

freeze = json.loads((P / 'question-freeze-v1.json').read_text())
pins = []
for row in freeze['pins']:
    got = pin(ROOT / row['path'])
    assert got['sha256'] == row['sha256'] and got['bytes'] == row['bytes']
    pins.append({'path': row['path'], 'matches': True})

packet = json.loads((G / 'advisory-packet-v1.json').read_text())
packet_pins = []
for key, row in packet.items():
    if isinstance(row, dict) and {'path', 'sha256', 'bytes'} <= set(row):
        path = Path(row['path'])
        if not path.is_absolute():
            path = ROOT / path
        got = pin(path)
        assert got['sha256'] == row['sha256'] and got['bytes'] == row['bytes']
        packet_pins.append({'field': key, 'matches': True})

spec = importlib.util.spec_from_file_location('service', G / 'puncture_one_motive_service_v1.py')
service = importlib.util.module_from_spec(spec)
spec.loader.exec_module(service)
def request(points, primes):
    return {'schema': 'Theory400PunctureOneMotiveRequest-v1',
            'receiver': 'marked-complex-abelian-surface-period-basis4',
            'points': [[str(a) for a in p] for p in points], 'invert_primes': primes}

rng = random.Random(4000914)
cases = []
for trial in range(30):
    denominator = [3, 5, 7, 11, 13, 24, 35, 55, 77, 120][trial % 10]
    points = set()
    while len(points) < 2 + trial % 11:
        points.add(tuple(Fraction(rng.randrange(denominator), denominator) for _ in range(4)))
    points = sorted(points)
    primes = [2, 3, 5, 7, 11][:trial % 6]
    result = service.check(request(points, primes))
    # Independent all-pairs exponent; the service computes only anchored differences.
    pair_orders = [math.lcm(*[(a - b).denominator for a, b in zip(p, q)])
                   for p in points for q in points]
    exponent = math.lcm(*pair_orders)
    remaining = exponent
    for prime in primes:
        while remaining % prime == 0:
            remaining //= prime
    assert result['extension_exponent'] == exponent
    assert result['remaining_exponent_after_localization'] == remaining
    assert len(result['difference_orders']) == len(points) - 1
    translated = [tuple((a + Fraction(1, 2)) % 1 for a in p) for p in points]
    # Some translated denominators exceed the service's deliberately finite input domain.
    if all(a.denominator <= 120 for p in translated for a in p):
        assert service.check(request(translated, primes))['extension_exponent'] == exponent
    cases.append({'trial': trial, 'n': len(points), 'denominator': denominator,
                  'all_pair_exponent': exponent, 'remaining': remaining, 'passed': True})

base = request([(0, 0, 0, 0), (Fraction(1, 7), 0, 0, 0)], [])
hostiles = {}
for label, raw in [
    ('duplicate_schema', json.dumps(base)[:-1] + ',"schema":"bad"}'),
    ('nonfinite', json.dumps(base).replace('"0"', 'NaN', 1)),
    ('boolean_prime', json.dumps({**base, 'invert_primes': [True]})),
    ('wrong_receiver', json.dumps({**base, 'receiver': 'characteristic3'})),
    ('extra_key', json.dumps({**base, 'extra': 1})),
    ('numeric_coordinate', json.dumps({**base, 'points': [[0, 0, 0, 0], ['1/7', '0', '0', '0']]})),
    ('collision_mod_period', json.dumps({**base, 'points': [['0'] * 4, ['1', '0', '0', '0']]})),
    ('denominator_121', json.dumps({**base, 'points': [['0'] * 4, ['1/121', '0', '0', '0']]})),
    ('unsupported_localization13', json.dumps({**base, 'invert_primes': [13]})),
    ('unsorted_primes', json.dumps({**base, 'invert_primes': [5, 3]})),
    ('zero_denominator', json.dumps({**base, 'points': [['0'] * 4, ['1/0', '0', '0', '0']]})),
    ('oversize', ' ' * 65537),
]:
    path = P / ('request-' + label + '-v1.json')
    path.write_text(raw)
    cp = subprocess.run([sys.executable, str(G / 'puncture_one_motive_service_v1.py'), str(path)], capture_output=True, text=True)
    output = json.loads(cp.stdout)
    assert cp.returncode == 2 and output['status'] == 'rejected'
    hostiles[label] = {'returncode': cp.returncode, 'output': output, 'request': pin(path)}

old = json.loads((ROOT / 'campaign-code/theory400/review-geometry/independent-probes-v1.json').read_text())
current = json.loads((G / 'moment-normal-v1.json').read_text())
assert old['moment']['pulled_back_metric'] == current['P1_moment_normal_Gram']
assert old['moment']['nonzero_Christoffels'] == current['normal_connection_Christoffel']
assert old['moment']['determinant'] == current['det_P1_Gram']
assert all(r['trace_equals_56_average'] for r in old['hermitian']['rows'])
assert old['HH_minus2'] == {'0,2': 2, '1,3': 24, '2,4': 2}

# The prescribed CM19 type is primitive: no nonidentity unit stabilizes it.
target = {1, 2, 4, 5, 7, 8, 9, 13, 16}
stabilizer = [u for u in range(1, 19) if {u * a % 19 for a in target} == target]
assert stabilizer == [1]
donors = json.loads((G / 'changed-cm-families-v1.json').read_text())['CM19_CM57_Prym']['rows']
for row in donors:
    ex = row['exponents57']
    assert (57 + 2 - sum(math.gcd(57, x) for x in ex)) // 2 == 27
    units = [k for k in range(1, 57) if math.gcd(k, 57) == 1]
    actual = {k for k in units if sum((-k * x) % 57 for x in ex) == 114}
    assert actual == set(row['primitive_CM_type57'])
    assert not any(all((k in actual) == ((u * k) % 19 in target) for k in units) for u in range(1, 19))

out = {'schema': 'Theory400GeometryReviewFinishAudit-v1', 'automatic_promotions': 0,
       'native_ports': 0, 'freeze_pins': pins, 'packet_pins': packet_pins,
       'service_independent_all_pair_cases': cases, 'service_cli_hostiles': hostiles,
       'service_qualification': 'difference_orders lists p_i-p_0 for i>0; its lcm equals the exponent from every pair. It does not enumerate all ordered pairs.',
       'prior_review_receipt_reuse': {'attribution': '/root/t400_geometry_skeptic',
           'rerun': False, 'verification': 'Inspected independent reconstruction source, verified exact pinned receipt, and compared metric/connection against primary artifact. Full norm-averaging computation is predecessor evidence, not counted as a fresh run.',
           'receipt': pin(ROOT / 'campaign-code/theory400/review-geometry/independent-probes-v1.json')},
       'CM19_type_stabilizer': stabilizer, 'CM57_donors_reconstructed': len(donors),
       'changed_service_cases': len(cases), 'hostile_cli_cases': len(hostiles)}
write('independent-audit-v1.json', out)
print('PASS exact pins, 30 changed all-pairs service cases, 12 CLI hostile cases, predecessor receipt consistency, and 17 CM57 signatures')
