"""Bounded supplied-instance wrappers; written geometric proofs remain separate."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
SPEC = Path(__file__).with_name('specifications-v1.json')
SPEC_SHA256 = '990dd2aa38fc5e1b8b2631c595533008b8434ea2648ad26b2d7746e0795f388e'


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
    return json.loads(raw, object_pairs_hook=pairs,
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
    need(spec['schema'] == 'Theory437ServiceSpecifications-v1' and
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
    with tempfile.TemporaryDirectory(prefix='poly437-checked-') as directory:
        frozen, output = Path(directory) / 'input.json', Path(directory) / 'output.json'
        frozen.write_bytes(raw)
        arguments = [str(frozen) if a == '{input}' else str(output) if a == '{output}' else a
                     for a in row['arguments']]
        need(row['arguments'].count('{input}') == 1 and
             row['arguments'].count('{output}') == int(row['output_file']), 'Wrong child placeholders')
        process = subprocess.run(['bash', 'campaign-code/theory361/run-python.sh',
            row['child']['path'], *arguments], cwd=ROOT, capture_output=True, timeout=240)
        need(frozen.read_bytes() == raw, 'Frozen request changed')
        output_raw = output.read_bytes() if row['output_file'] else process.stdout
        need(len(output_raw) <= 8_000_000, 'Output byte budget')
        value = strict(output_raw)
    need(SPEC.read_bytes() == body, 'Service specifications changed during call')
    for ref in dependencies:
        verify(ref)
    need(type(value) is dict and value.get('schema') == row['child_output_schema'] and
         type(value.get('automatic_promotions')) is int and value['automatic_promotions'] == 0,
         'Child output authority/schema mismatch')
    def exact_status(expected):
        return ('status' not in value) if expected is None else (type(expected) is str and value.get('status') == expected)
    accepted = value.get('accepted') is True and exact_status(row['child_success_status'])
    rejected = value.get('accepted') is False and exact_status(row['child_reject_status'])
    need((accepted and process.returncode == 0) or (rejected and process.returncode == 2),
         'Unknown child status/failure')
    return dict(schema='Theory437CheckedServiceResponse-v1',
        status='checked' if accepted else 'guard-rejected', service=identifier,
        child_output=value, child_returncode=process.returncode,
        authority='Finite exact algebra only; geometric premises and written proofs require separate admission.',
        native_composable=False, native_source_port=False, automatic_promotions=0,
        atlas_mutations=0), 0 if accepted else 2


if __name__ == '__main__':
    try:
        need(len(sys.argv) == 3, 'Exact service ID and literal request path required')
        result, code = execute(sys.argv[1], sys.argv[2])
    except subprocess.TimeoutExpired as exc:
        result = dict(schema='Theory437CheckedServiceResponse-v1', status='budget-stop',
            reason=str(exc), mathematical_obstruction_claimed=False, automatic_promotions=0)
        code = 3
    except (ValueError, TypeError, KeyError, OSError, SyntaxError, RecursionError) as exc:
        result = dict(schema='Theory437CheckedServiceResponse-v1', status='guard-rejected',
                      reason=str(exc), automatic_promotions=0)
        code = 2
    print(json.dumps(result, allow_nan=False))
    raise SystemExit(code)
