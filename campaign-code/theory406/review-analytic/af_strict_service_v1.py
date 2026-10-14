"""Pinned strict front end to the reviewed, bounded AF permutation checker.

python campaign-code/theory406/review-analytic/af_strict_service_v1.py request.json
Required exact fields: receiver, transition, rotation. Rejections exit 2;
dependency/internal failures exit 3; checked-instance exits 0. No native claim.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
DEPENDENCIES = {
    'campaign-code/theory406/analytic/af_repair_v1.py': '10403f3a0ebe2ad8a23f6d892df9637f01b9aa3a78d136fa1b1b838cdeea5672',
    'campaign-code/theory403/root-cantor/af-intertwining-v1.json': '812f3031539d6ff175425053eaef7037c821541eacbf813547a9662f0fe2e8f0',
}
MAX_BYTES = 4096


def no_duplicates(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('duplicate JSON key: ' + key)
        result[key] = value
    return result


def no_constant(value):
    raise ValueError('nonfinite JSON constant: ' + value)


def check_request(request):
    if not isinstance(request, dict):
        raise ValueError('JSON object required')
    if set(request) != {'receiver', 'transition', 'rotation'}:
        raise ValueError('exact required fields: receiver, transition, rotation')
    if request['receiver'] != 'theory403-simple-af':
        raise ValueError('exact receiver required')
    if type(request['transition']) is not int or request['transition'] not in (1, 2, 3):
        raise ValueError('stored transition 1..3 required')
    if (type(request['rotation']) is not list or
            any(type(x) is not int for x in request['rotation']) or
            request['rotation'] != [0, 1, 2]):
        raise ValueError('fixed target labels require exact integer rotation [0,1,2]')
    for relative, digest in DEPENDENCIES.items():
        if hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() != digest:
            raise RuntimeError('dependency digest mismatch: ' + relative)
    path = ROOT / 'campaign-code/theory406/analytic/af_repair_v1.py'
    spec = importlib.util.spec_from_file_location('reviewed_af_kernel', path)
    module = importlib.util.module_from_spec(spec)
    # Avoid creating files outside the review directory.
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    output = module.check(request)
    if output.get('status') != 'checked-instance':
        raise RuntimeError('reviewed kernel did not return checked-instance')
    return dict(output, service_revision='t406-review-analytic-af-strict-v1',
                pinned_dependencies=DEPENDENCIES)


def main(argv):
    try:
        if len(argv) != 1:
            raise ValueError('exactly one JSON request path required')
        path = Path(argv[0])
        with path.open('rb') as stream:
            data = stream.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError('request exceeds 4096 byte limit')
        request = json.loads(data, object_pairs_hook=no_duplicates, parse_constant=no_constant)
        output = check_request(request)
        status = 0
    except (ValueError, UnicodeDecodeError) as error:
        output = {'status': 'rejected', 'guard': str(error), 'automatic_promotions': 0}
        status = 2
    except (OSError, RuntimeError, AssertionError, KeyError, TypeError) as error:
        output = {'status': 'error', 'guard': str(error), 'automatic_promotions': 0}
        status = 3
    print(json.dumps(output, indent=2, allow_nan=False))
    return status


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
