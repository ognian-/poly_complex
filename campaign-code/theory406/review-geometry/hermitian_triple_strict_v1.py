"""Strict public boundary for the reviewed, fixed-receiver Hermitian checker.

Usage: python hermitian_triple_strict_v1.py [INPUT.json]
With no input path, read JSON from stdin. This remains a separately callable
checked instance; it does not admit records or construct new geometry.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

AUTHOR = Path(__file__).resolve().parent.parent / 'geometry'
DEPENDENCIES = {
    'hermitian_triple_service_v1.py': 'b6789e4756bf12cc56a720dd64f92bcf4717eed8a3d6f1eaf06c19198b987bed',
    'Hermitian-all2-output-v1.json': 'b5ffef030661fb0e2e78843c5fb1bf20fb910a478d0be9cff2ba7d16f77dfd36',
}

def unique_object(pairs):
    answer = {}
    for key, value in pairs:
        if key in answer:
            raise ValueError('duplicate JSON key: ' + key)
        answer[key] = value
    return answer

def reject_constant(value):
    raise ValueError('nonfinite JSON number: ' + value)

def decode(raw):
    return json.loads(raw, object_pairs_hook=unique_object, parse_constant=reject_constant)

def run(obj):
    for name, expected in DEPENDENCIES.items():
        if hashlib.sha256((AUTHOR / name).read_bytes()).hexdigest() != expected:
            raise ValueError('pinned dependency digest mismatch: ' + name)
    spec = importlib.util.spec_from_file_location('reviewed_hermitian_triple_v1', AUTHOR / 'hermitian_triple_service_v1.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    output = module.run(obj)
    output['strict_wrapper_version'] = 'Theory406GeometryStrictBoundary-v1'
    output['authority'] = 'Separately callable fixed-receiver exact checker; independent review is advisory and root admission is required.'
    return output

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    try:
        if len(args) > 1:
            raise ValueError('expected at most one input JSON path')
        raw = Path(args[0]).read_text() if args else sys.stdin.read()
        output = run(decode(raw))
    except (ValueError, KeyError, TypeError, OSError) as error:
        output = {'status': 'guard-rejected', 'reason': str(error), 'automatic_promotions': 0}
    print(json.dumps(output, indent=2))
    return 0

if __name__ == '__main__':
    sys.exit(main())
