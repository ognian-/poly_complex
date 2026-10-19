"""Bounded supplied-instance wrappers; written geometry remains separately admitted."""
from pathlib import Path
from hashlib import sha256
import json
import math
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
SPEC = Path(__file__).with_name('specifications-v2.json')
SPEC_SHA256 = '97cec4939ae913071cedee4dfc63c9b77ca2a256ac14991ba98759c085b0b920'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def strict(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            need(key not in result, 'Duplicate JSON key')
            result[key] = value
        return result
    def finite(value):
        result = float(value)
        need(math.isfinite(result), 'Nonfinite JSON number')
        return result
    return json.loads(raw, object_pairs_hook=pairs, parse_float=finite,
                      parse_constant=lambda _: need(False, 'Nonfinite JSON'))


def verify(ref):
    need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'}, 'Literal dependency pin required')
    name = ref['path']
    need(type(name) is str and name, 'Missing dependency path')
    relative = Path(name)
    target = ROOT / relative
    need(not relative.is_absolute() and '..' not in relative.parts and str(relative) == name and
         target.resolve() == target and target.is_file(), 'Noncanonical dependency')
    raw = target.read_bytes()
    need(type(ref['bytes']) is int and len(raw) == ref['bytes'] and
         sha256(raw).hexdigest() == ref['sha256'], 'Changed dependency: ' + name)


def execute(identifier, input_path):
    raw = Path(input_path).read_bytes()
    need(0 < len(raw) <= 65536, 'Input byte budget')
    request = strict(raw)
    body = SPEC.read_bytes()
    need(sha256(body).hexdigest() == SPEC_SHA256, 'Changed/unbound service specifications')
    spec = strict(body)
    need(spec['schema'] == 'Theory439ServiceSpecifications-v1' and
         type(spec['automatic_promotions']) is int and spec['automatic_promotions'] == 0 and
         identifier in spec['services'], 'Unknown exact service or authority')
    row = spec['services'][identifier]
    need(type(request) is dict and request.get('schema') == row['input_schema'], 'Wrong receiver schema')
    required, optional = set(row['required_input_keys']), set(row.get('optional_input_keys', []))
    need(not required & optional and required <= set(request) <= required | optional,
         'Exact admitted request fields required')
    dependencies = [row['child'], *row['dependencies']]
    for ref in dependencies:
        verify(ref)
    with tempfile.TemporaryDirectory(prefix='poly439-checked-') as directory:
        frozen, output = Path(directory) / 'input.json', Path(directory) / 'output.json'
        frozen.write_bytes(raw)
        arguments = [str(frozen) if a == '{input}' else str(output) if a == '{output}' else a
                     for a in row['arguments']]
        need(type(row['output_file']) is bool and row['arguments'].count('{input}') == 1 and
             row['arguments'].count('{output}') == int(row['output_file']), 'Wrong child placeholders')
        process = subprocess.run(['bash', 'campaign-code/theory361/run-python.sh',
            row['child']['path'], *arguments], cwd=ROOT, capture_output=True, timeout=240)
        need(frozen.read_bytes() == raw, 'Frozen request changed')
        need(process.returncode in (0, 2), 'Unknown child exit/failure')
        success = process.returncode == 0
        channel = row['child_success_channel' if success else 'child_reject_channel']
        need(channel in ('stdout', 'stderr'), 'Unknown child response channel')
        output_raw = output.read_bytes() if row['output_file'] else getattr(process, channel)
        need(0 < len(output_raw) <= 8_000_000, 'Output byte budget')
        value = strict(output_raw)
    need(SPEC.read_bytes() == body, 'Service specifications changed during call')
    for ref in dependencies:
        verify(ref)
    need(type(value) is dict and type(value.get('automatic_promotions')) is int and
         value['automatic_promotions'] == 0, 'Child output authority mismatch')
    def exact(field, expected):
        return field not in value if expected is None else (
            type(value.get(field)) is type(expected) and value[field] == expected)
    need(exact('schema', row['child_output_schema' if success else 'child_reject_output_schema']) and
         exact('status', row['child_success_status' if success else 'child_reject_status']) and
         exact('accepted', row['child_success_accepted' if success else 'child_reject_accepted']),
         'Unknown child response contract')
    return dict(schema='Theory439CheckedServiceResponse-v1',
        status='checked' if success else 'guard-rejected', service=identifier,
        child_output=value, child_returncode=process.returncode, child_output_channel=channel,
        authority='Finite exact execution against pinned receiver data; geometric/source proofs require separate root admission.',
        native_composable=False, native_source_port=False, automatic_promotions=0,
        atlas_mutations=0), 0 if success else 2


if __name__ == '__main__':
    try:
        need(len(sys.argv) == 3, 'Exact service ID and literal request path required')
        result, code = execute(sys.argv[1], sys.argv[2])
    except subprocess.TimeoutExpired as exc:
        result = dict(schema='Theory439CheckedServiceResponse-v1', status='budget-stop',
            reason=str(exc), mathematical_obstruction_claimed=False, automatic_promotions=0)
        code = 3
    except (ValueError, TypeError, KeyError, OSError, SyntaxError, RecursionError, OverflowError) as exc:
        result = dict(schema='Theory439CheckedServiceResponse-v1', status='guard-rejected',
                      reason=str(exc), automatic_promotions=0)
        code = 2
    print(json.dumps(result, allow_nan=False))
    raise SystemExit(code)
