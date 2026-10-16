"""Bounded candidate dispatcher. Root alone can admit these services."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json, re, subprocess, sys, tempfile
ROOT = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
MANIFEST_SHA = '8b5df185311fb8fb1d7aea7eda1554c6480f7638b2080a1be43cf5f5c765497e'
SCHEMA = 'Theory424CheckedServiceRequest-v1'
OUTPUT_SCHEMA = 'Theory424PublishedCandidateResponse-v1'

def strict(raw):
    def pairs(xs):
        out = {}
        for key, value in xs:
            if key in out:
                raise ValueError('Duplicate JSON field: ' + key)
            out[key] = value
        return out
    def bad(value):
        raise ValueError('Nonfinite JSON constant: ' + value)
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=bad)

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()

def check_pin(p):
    path = (ROOT / p['path']).resolve()
    if Path(p['path']).is_absolute() or not path.is_relative_to(ROOT):
        raise ValueError('Contained dependency required')
    data = path.read_bytes()
    if len(data) != p['bytes'] or sha256(data).hexdigest() != p['sha256']:
        raise ValueError('Changed declared dependency: ' + p['path'])

def specs():
    raw = (D / 'dependency-lock-v1.json').read_bytes()
    if sha256(raw).hexdigest() != MANIFEST_SHA:
        raise ValueError('Changed dependency manifest')
    return strict(raw)['services']

def rational(x):
    if type(x) is not str or len(x) > 40 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?', x) is None:
        raise ValueError('Canonical rational string required')
    q = Fraction(x)
    if str(q) != x or abs(q.numerator) > 1000000 or q.denominator > 1000000:
        raise ValueError('Canonical bounded rational required')
    return q

def validate_parameters(service, x):
    if type(x) is not dict:
        raise ValueError('Parameter object required')
    if service == 'cubic-inverse':
        if set(x) != {'receiver', 'coefficient_basis'} or x['receiver'] != 'original-four-quadrics':
            raise ValueError('Exact original cubic receiver and fields required')
        matrix = x['coefficient_basis']
        if type(matrix) is not list or len(matrix) != 4 or any(type(row) is not list or len(row) != 21 for row in matrix):
            raise ValueError('Four by twenty-one rational basis required')
        for row in matrix:
            for value in row:
                rational(value)
    elif service == 'octic-period':
        if set(x) != {'schema', 'receiver', 'rho', 'k', 'cells', 'orientation'} or x['schema'] != 'Theory424OcticPeriodRequest-v1' or x['receiver'] != 'actual-octic-positive-rho-tail-cycle':
            raise ValueError('Exact selected smooth octic receiver required')
        if not 0 < rational(x['rho']) <= Fraction(1, 2):
            raise ValueError('Smooth positive rho in (0, 1/2] required')
        for key, values in [('k', [0, 1, 2]), ('cells', [8, 16, 32]), ('orientation', [-1, 1])]:
            if type(x[key]) is not int or x[key] not in values:
                raise ValueError('Invalid bounded ' + key)
    elif service == 'c49-cycle':
        if set(x) != {'schema', 'receiver', 'left', 'right', 'deck'} or x['schema'] != 'Theory424C49MarkedCycleRequest-v1' or x['receiver'] != 'actual-C49-geometric-basis-v2':
            raise ValueError('Exact actual C49 geometric basis receiver required')
        for key in ['left', 'right']:
            rows = x[key]
            if type(rows) is not list or len(rows) > 98:
                raise ValueError('Bounded sparse coordinates required')
            last = -1
            for row in rows:
                if type(row) is not list or len(row) != 2:
                    raise ValueError('Coordinate pairs required')
                i, a = row
                if type(i) is not int or type(a) is not int or not last < i < 98 or not 0 < abs(a) <= 1000000:
                    raise ValueError('Sorted unique bounded integer coordinates required')
                last = i
        if type(x['deck']) is not list or len(x['deck']) != 3 or any(type(e) is not int or not 0 <= e < m for e, m in zip(x['deck'], [2, 3, 3])):
            raise ValueError('Canonical C2 x C3 x C3 deck exponents required')
    else:
        raise ValueError('Unknown service')

def execute(service, path):
    path = Path(path)
    raw = path.read_bytes()
    if len(raw) > 100000:
        raise ValueError('Input byte cap')
    request = strict(raw)
    if type(request) is not dict or set(request) != {'schema', 'service', 'parameters'} or request['schema'] != SCHEMA or request['service'] != service:
        raise ValueError('Exact outer service envelope required')
    spec = specs().get(service)
    if spec is None:
        raise ValueError('Unknown service')
    validate_parameters(service, request['parameters'])
    for dependency in spec['dependencies']:
        check_pin(dependency)
    with tempfile.TemporaryDirectory(prefix='theory424-candidate-') as temporary:
        inner = Path(temporary) / 'parameters.json'
        inner.write_bytes(canonical(request['parameters']))
        command = [*spec['command'], str(inner)]
        proc = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=90)
        value = strict(proc.stdout)
    for dependency in spec['dependencies']:
        check_pin(dependency)
    if path.read_bytes() != raw:
        raise ValueError('Caller input changed during execution')
    if proc.returncode != 0 or value.get('status') not in ['PASS', 'checked-instance']:
        return dict(schema=OUTPUT_SCHEMA, status='guard-rejected', service=service,
                    reason_kind='bounded-mathematical-or-domain-refusal', result=value,
                    mathematical_obstruction=False, automatic_promotions=0)
    if value.get('automatic_promotions') != 0 or value.get('native_composable') is not False:
        raise ValueError('Child authority boundary changed')
    return dict(schema=OUTPUT_SCHEMA, status='CHECKED-INSTANCE', service=service,
                request_sha256=sha256(raw).hexdigest(), parameter_sha256=sha256(canonical(request['parameters'])).hexdigest(),
                canonical_parameters=request['parameters'], result=value,
                dependency_manifest_sha256=MANIFEST_SHA, root_admission_pending=True,
                native_composable=False, automatic_promotions=0)

def safe_execute(service, path):
    try:
        return execute(service, path)
    except subprocess.TimeoutExpired as error:
        return dict(schema=OUTPUT_SCHEMA, status='guard-rejected', reason_kind='bounded-operational-refusal', reason=str(error), mathematical_obstruction=False, automatic_promotions=0)
    except (ValueError, KeyError, TypeError, IndexError, OSError, RecursionError) as error:
        return dict(schema=OUTPUT_SCHEMA, status='guard-rejected', reason_kind='request-or-guard-refusal', reason=str(error), mathematical_obstruction=False, automatic_promotions=0)

if __name__ == '__main__':
    result = safe_execute(sys.argv[1], sys.argv[2])
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result['status'] == 'CHECKED-INSTANCE' else 2)
