"""Bounded candidate dispatcher. Root alone can admit these services."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json, re, subprocess, sys, tempfile
ROOT = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
MANIFEST_SHA = '9c5b6982bd7e0f93883dd88d8de315ff560bcf99d1f236bd09d0925183a5c622'
SCHEMA = 'Theory425CheckedServiceRequest-v1'
OUTPUT_SCHEMA = 'Theory425PublishedCandidateResponse-v1'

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
    if service == 'c49-old-loops':
        if set(x) != {'schema','receiver','left','right'} or x['schema'] != 'Theory425C49OldLoopRequest-v1' or x['receiver'] != 'actual-C49-old-six-loop-span-in-geometric98':
            raise ValueError('Exact geometric old6 receiver required')
        from math import gcd
        for key in ['left','right']:
            if type(x[key]) is not list or len(x[key]) != 6:
                raise ValueError('Six coefficient pairs required')
            for pair in x[key]:
                if type(pair) is not list or len(pair) != 2 or any(type(v) is not int for v in pair):
                    raise ValueError('Integer coefficient pairs required')
                a,b=pair
                if not(abs(a)<=1000000 and 1<=b<=1000000 and gcd(a,b)==1):
                    raise ValueError('Canonical bounded coefficient required')
    elif service == 'signed22-filler':
        if set(x) != {'schema','receiver','cycle'} or x['schema'] != 'Theory425Signed22CycleRequest-v1' or x['receiver'] != 'original-signed22-PBW-Moore-d3-kernel':
            raise ValueError('Exact original signed22 receiver required')
        if type(x['cycle']) is not list or len(x['cycle']) != 1206 or any(type(v) is not int or abs(v)>=10**64 for v in x['cycle']):
            raise ValueError('1206 bounded integer coordinates required')
    elif service == 'octic-transport':
        if set(x) != {'schema','receiver','rho','base_rho','k'} or x['schema'] != 'Theory425OcticTransportRequest-v1' or x['receiver'] != 'actual-octic-selected-x2-form-two-sheet-cycle':
            raise ValueError('Exact actual selected-form receiver required')
        for key in ['rho','base_rho']:
            q=rational(x[key])
            if not Fraction(1,8)<=q<=2 or q.denominator>256:
                raise ValueError('rho in [1/8,2], denominator <=256 required')
        if type(x['k']) is not int or x['k'] not in [0,1,2]:
            raise ValueError('k=0,1,2 required')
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
    with tempfile.TemporaryDirectory(prefix='theory425-candidate-') as temporary:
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
    except (ValueError, KeyError, TypeError, IndexError, OSError, RecursionError, OverflowError) as error:
        return dict(schema=OUTPUT_SCHEMA, status='guard-rejected', reason_kind='request-or-guard-refusal', reason=str(error), mathematical_obstruction=False, automatic_promotions=0)

if __name__ == '__main__':
    result = safe_execute(sys.argv[1], sys.argv[2])
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result['status'] == 'CHECKED-INSTANCE' else 2)
