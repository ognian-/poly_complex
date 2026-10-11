"""Bounded entrypoint and pinned source boundary for the reviewed CM11 services."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
DEPENDENCY = ROOT / 'campaign-code/theory380/geometry/cm11-integral-tate-probe-v1.json'
DEPENDENCY_SHA256 = '8fed7b88929743f50f548d7a6cde00facd045891db8cdad634587f3232141242'
MAX_INPUT_BYTES = 10000

class DependencyRejected(ValueError):
    pass

def pinned_frobenius_rows(path=None, expected_digest=DEPENDENCY_SHA256):
    path = DEPENDENCY if path is None else Path(path)
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise DependencyRejected('pinned Frobenius artifact unavailable') from exc
    if hashlib.sha256(raw).hexdigest() != expected_digest:
        raise DependencyRejected('pinned Frobenius artifact digest mismatch')
    return json.loads(raw)['rows']

def unique_object(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError('duplicate JSON key: ' + key)
        data[key] = value
    return data

def read_bounded_input(path):
    with open(path, 'rb') as stream:
        raw = stream.read(MAX_INPUT_BYTES+1)
    if len(raw) > MAX_INPUT_BYTES:
        raise ValueError('input exceeds 10000-byte budget')
    data = json.loads(raw, object_pairs_hook=unique_object,
                      parse_constant=lambda value: (_ for _ in ()).throw(ValueError('nonfinite JSON number')))
    if type(data) is not dict:
        raise ValueError('input must be a JSON object')
    return data

def main(run):
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        output = run(read_bounded_input(args.input))
        output['service_entrypoint_version'] = 2
        output['dependency_sha256'] = DEPENDENCY_SHA256
        output['authority_boundary'] = 'Exact computation on pinned accepted CM11 data; geometric theorem imports and receiver marking remain independently required.'
        output['native_composable'] = False
        code = 0
    except DependencyRejected as exc:
        output = {'status': 'DEPENDENCY-REJECTED', 'reason': str(exc), 'automatic_promotions': 0}
        code = 2
    except (OSError, ValueError, TypeError, KeyError, UnicodeError, RecursionError) as exc:
        output = {'status': 'GUARD-REJECTED', 'reason': str(exc), 'automatic_promotions': 0}
        code = 2
    print(json.dumps(output, indent=2))
    sys.exit(code)
