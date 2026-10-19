"""Two guarded finite checkers; written geometric proofs are separate authority."""
from pathlib import Path
from hashlib import sha256
import ast
import json
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
SPEC = Path(__file__).with_name('specifications-v1.json')
SPEC_SHA256 = 'fcdc232deb7123cf5a0c0fc2ec11a208b440c5f9327013280a59028bdbe883fa'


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
    relative = Path(ref['path'])
    target = ROOT / relative
    need(not relative.is_absolute() and '..' not in relative.parts and
         target.resolve() == target and target.is_file(), 'Noncanonical dependency')
    raw = target.read_bytes()
    need(type(ref['bytes']) is int and len(raw) == ref['bytes'] and
         sha256(raw).hexdigest() == ref['sha256'], 'Changed dependency: ' + ref['path'])


def polynomial_guard(expression):
    need(type(expression) is str and 0 < len(expression) <= 8192, 'Polynomial text budget')
    tree = ast.parse(expression.replace('^', '**'), mode='eval')
    need(sum(1 for _ in ast.walk(tree)) <= 1000, 'Polynomial node budget')
    def degree(node, depth=0):
        need(depth <= 40, 'Polynomial depth budget')
        if isinstance(node, ast.Constant):
            need(type(node.value) is int and abs(node.value) <= 10**9, 'Bounded integer coefficient required')
            return 0
        if isinstance(node, ast.Name):
            need(node.id in ['a', *['x'+str(i) for i in range(6)]], 'Unknown polynomial symbol')
            return int(node.id != 'a')
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            return degree(node.operand, depth+1)
        need(isinstance(node, ast.BinOp), 'Only arithmetic polynomial expressions accepted')
        if isinstance(node.op, ast.Pow):
            need(isinstance(node.left, ast.Name) and isinstance(node.right, ast.Constant) and
                 type(node.right.value) is int and 0 <= node.right.value <= 8, 'Bounded symbol powers only')
            return degree(node.left, depth+1) * node.right.value
        if isinstance(node.op, ast.Div):
            need(isinstance(node.right, ast.Constant) and type(node.right.value) is int and
                 1 <= node.right.value <= 10**9, 'Positive integer denominator required')
            return degree(node.left, depth+1)
        need(isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)), 'Unsupported polynomial operation')
        a, b = degree(node.left, depth+1), degree(node.right, depth+1)
        d = a+b if isinstance(node.op, ast.Mult) else max(a,b)
        need(d <= 8, 'Polynomial degree budget')
        return d
    degree(tree.body)


def execute(identifier, input_path):
    raw = Path(input_path).read_bytes()
    need(len(raw) <= 65536, 'Input byte budget')
    request = strict(raw)
    body = SPEC.read_bytes()
    need(sha256(body).hexdigest() == SPEC_SHA256, 'Changed service specification')
    spec = strict(body)
    need(identifier in spec['services'], 'Unknown exact service')
    row = spec['services'][identifier]
    need(type(request) is dict and request.get('schema') == row['input_schema'], 'Wrong receiver schema')
    need(set(request) == set(row['input_keys']), 'Exact request fields required')
    if row['kind'] == 'octic-ci':
        for key in ('f', 'g'):
            need(type(request[key]) is list and len(request[key]) == 3, 'Three polynomial factors required')
            for expression in request[key]:
                polynomial_guard(expression)
    dependencies = [row['child'], *row['dependencies']]
    for ref in dependencies:
        verify(ref)
    with tempfile.TemporaryDirectory(prefix='poly435-checked-') as directory:
        frozen, output = Path(directory)/'input.json', Path(directory)/'output.json'
        frozen.write_bytes(raw)
        arguments = [str(frozen) if a == '{input}' else str(output) if a == '{output}' else a
                     for a in row['arguments']]
        process = subprocess.run(['bash', 'campaign-code/theory361/run-python.sh',
                                  row['child']['path'], *arguments], cwd=ROOT,
                                 capture_output=True, timeout=240)
        need(frozen.read_bytes() == raw, 'Frozen request changed')
        value = strict(output.read_bytes() if row['output_file'] else process.stdout)
    need(SPEC.read_bytes() == body, 'Service specification changed during call')
    for ref in dependencies:
        verify(ref)
    need(type(value) is dict and value.get('schema') == row['child_output_schema'] and
         type(value.get('automatic_promotions')) is int and value['automatic_promotions'] == 0,
         'Child output authority/schema mismatch')
    accepted = value.get('accepted') is True if row['kind'] == 'k3-family' else value.get('status') == 'PASS'
    rejected = value.get('accepted') is False if row['kind'] == 'k3-family' else value.get('status') == 'REJECT'
    need((accepted and process.returncode == 0) or (rejected and process.returncode in (0,2)),
         'Unknown child status/failure')
    return dict(schema='Theory435CheckedServiceResponse-v1',
        status='checked' if accepted else 'guard-rejected', service=identifier,
        child_output=value, child_returncode=process.returncode,
        authority='Finite exact algebra only; geometric premises and written proofs require separate admission.',
        native_composable=False, native_source_port=False, automatic_promotions=0,
        atlas_mutations=0), 0 if accepted else 2


if __name__ == '__main__':
    try:
        need(len(sys.argv) == 3, 'Service ID and literal request path required')
        result, code = execute(sys.argv[1], sys.argv[2])
    except subprocess.TimeoutExpired as exc:
        result = dict(schema='Theory435CheckedServiceResponse-v1', status='budget-stop',
                      reason=str(exc), mathematical_obstruction_claimed=False, automatic_promotions=0)
        code = 3
    except (ValueError, TypeError, KeyError, OSError, SyntaxError, RecursionError) as exc:
        result = dict(schema='Theory435CheckedServiceResponse-v1', status='guard-rejected',
                      reason=str(exc), automatic_promotions=0)
        code = 2
    print(json.dumps(result, allow_nan=False))
    raise SystemExit(code)
