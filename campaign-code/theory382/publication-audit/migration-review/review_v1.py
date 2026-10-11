"""Independent pure-function and static review; never executes publication stages."""
from pathlib import Path
from copy import deepcopy
from fractions import Fraction
import ast
import hashlib
import json
import runpy
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PUB = ROOT / 'campaign-code/theory382/publication-prep-v2'
CLOSE = ROOT / 'campaign-code/theory382/closure-prep-v2'
checks = []


def read(path):
    return json.loads((ROOT / path).read_bytes())


def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw),
                sha256=hashlib.sha256(raw).hexdigest())


def ok(name, condition):
    assert condition, name
    checks.append(dict(name=name, status='PASS'))


def helper(directory, stem):
    candidates = [directory / (stem + '_v2.py'), directory / (stem + '_v1.py')]
    paths = [p for p in candidates if p.exists()]
    assert len(paths) == 1, candidates
    return paths[0]


finish = helper(CLOSE, 'finish_campaign')
sys.path.insert(0, str(PUB))
module = runpy.run_path(str(finish))
derive = module['derive_counts']
base = read('theory381-baseline.json')
args = [base, read('theory381-scoped-math-publication-v1.json'),
        read('campaign-code/theory381/root/publication-contract-v1.json'),
        read('campaign-code/theory381/root/continuity-conservation-v1.json'),
        read('campaign-code/theory381/root/local-debt-lifecycle-v1.json'),
        read('campaign-code/theory381/root/official-closure-check-v1.json'),
        read('campaign-code/theory381/root/official-successor-check-v1.json'),
        read('atlas-deltas/theory381/checked-source-services-v1.json'),
        read(base['checked_services']['path']),
        read('campaign-code/theory381/review-runtime/review-v1.json'),
        read('campaign-code/theory381/review-runtime/manual-validation/review-v1.json'),
        read('halo-deltas/theory381/manifest.json'),
        read('campaign-code/theory381/review-runtime/trajectory/evaluation-v1.json'),
        read('campaign-code/theory381/root/paper-execution-effort-reconciliation-v1.json'),
        read('campaign-code/theory381/root/selected-records-input-v1.json')]

known = derive(*args)
ok('frozen predecessor schemas remain accepted',
   known['current_library'] == args[1]['cumulative_reviewed_records'])


def with_effort(protected, total, ratio):
    trial = deepcopy(args)
    trial[13].update(protected_implementation_units=protected,
                     total_substantive_units=total, protected_fraction=ratio)
    return trial


for name, numerator, denominator, expected in [
    ('actual decimal effort', 11.0, 35.5, '22/71'),
    ('integer effort', 3, 10, '3/10'),
    ('decimal tenths avoid binary float ratio', 0.1, 0.3, '1/3'),
    ('minimum boundary', 1, 4, '1/4'),
]:
    result = derive(*with_effort(numerator, denominator, expected))
    ok(name, result['paper_execution_fraction'] == expected)


def rejects(name, trial):
    try:
        derive(*trial)
    except (AssertionError, ValueError, TypeError, ZeroDivisionError, KeyError):
        checks.append(dict(name=name, status='PASS'))
    else:
        raise AssertionError(name + ' accepted')


for name, numerator, denominator, ratio in [
    ('mismatched declared ratio rejected', 11.0, 35.5, '22/70'),
    ('below quarter rejected', 8.0, 35.5, '16/71'),
    ('zero denominator rejected', 11.0, 0, '22/71'),
    ('NaN numerator rejected', float('nan'), 35.5, '22/71'),
    ('infinite denominator rejected', 11.0, float('inf'), '22/71'),
    ('boolean numerator rejected', True, 4, '1/4'),
]:
    rejects(name, with_effort(numerator, denominator, ratio))

for name, index, key, value in [
    ('native promotion rejected', 1, 'new_native_rules', 1),
    ('automatic promotion rejected', 14, 'automatic_promotions', 1),
    ('new whole binding closure rejected', 4, 'new_exact_local_discharges', 1),
    ('training activation rejected', 12, 'training_performed', True),
    ('manual alias mismatch rejected', 10, 'aliases_equal_published_snapshots', False),
]:
    trial = deepcopy(args)
    trial[index][key] = value
    rejects(name, trial)

for campaign in range(381, 386):
    value = module['goal_fields'](campaign)
    ok('intermediate goal remains active at ' + str(campaign),
       value['goal_complete'] is False and value['goal_scope_achieved'] is False
       and value['enclosing_goal_still_active'] is True)

finish_source = finish.read_text()
finish_tree = ast.parse(finish_source)
observe = next(n for n in finish_tree.body
               if isinstance(n, ast.FunctionDef) and n.name == 'observe_clean')
first_assert = next(i for i, node in enumerate(observe.body)
                    if isinstance(node, ast.Assert))
first_put = next(i for i, node in enumerate(observe.body)
                if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call)
                and isinstance(node.value.func, ast.Name) and node.value.func.id == 'put')
ok('actual clean assertion precedes any closure receipt', first_assert < first_put)
ok('strict decimal size cap retained in closure', 'len(content) < 100_000_000' in finish_source)
io_path = helper(PUB, 'publication_io')
io_source = io_path.read_text()
ok('strict decimal size cap retained in publication',
   'CAP = 100_000_000' in io_source and 'len(payload) < CAP' in io_source)
ok('closure prohibits optimized Python', 'if not __debug__:' in finish_source)
ok('publication requires explicit active runner',
   "require(ACTIVE," in io_source and 'require(__debug__,' in io_source)

continuation = ROOT / 'campaign-code/theory381-385/continuation-prep/continuation_v1.py'
source = continuation.read_text()
ok('successor lifecycle is obtained from published scope pin',
   'read_pin(root, scope["local_debt_lifecycle"])' in source)
ok('successor residual decisions and portfolio are obtained from published scope pins',
   'scope[f"theory{previous}_precise_existing_binding_residual_handoff"]' in source
   and 'scope[f"root_theory{previous}_successor_test_portfolio"]' in source)
ok('successor residual handoff is obtained from current pointer pin',
   'latest_residual_handoff=pointer["current_residual_handoff"]' in source)
ok('continuation has no fixed current root v1 path',
   'root/local-debt-lifecycle-v1.json' not in source
   and 'root/root-residual-decisions-v1.json' not in source
   and 'root/successor-test-portfolio-v1.json' not in source
   and 'root/residual-handoff-v1.json' not in source)

versions = runpy.run_path(str(PUB / 'input_versions_v1.py'))
expected = versions['EXPECTED']
validate_versions = versions['validate_input_versions']
with tempfile.TemporaryDirectory(prefix='theory382-version-map-review-') as temp:
    fixture_root = Path(temp)
    directory = fixture_root / 'campaign-code/theory382/root'
    directory.mkdir(parents=True)
    inputs = {}
    for role, name in expected.items():
        raw = json.dumps(dict(role=role, root_adjudicated=True,
                              automatic_promotions=0)).encode()
        (directory / name).write_bytes(raw)
        inputs[role] = dict(path='campaign-code/theory382/root/' + name,
                            bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
    good = dict(schema='Theory382RootInputVersions-v1', root_adjudicated=True,
                automatic_promotions=0, inputs=inputs)
    map_path = fixture_root / versions['MAP']

    def test_map(name, mutation=None):
        value = deepcopy(good)
        if mutation:
            mutation(value)
        map_path.write_text(json.dumps(value))
        try:
            actual = validate_versions(fixture_root)
        except (ValueError, KeyError, FileNotFoundError):
            assert mutation, name
        else:
            assert mutation is None and actual == good, name
        checks.append(dict(name=name, status='PASS'))

    test_map('exact seven-role version map accepted')
    test_map('missing role rejected', lambda x: x['inputs'].pop('selected_records'))
    test_map('unexpected role rejected', lambda x: x['inputs'].update(extra=inputs['selected_records']))
    test_map('root authority absence rejected', lambda x: x.update(root_adjudicated=False))
    test_map('version map automatic promotion rejected', lambda x: x.update(automatic_promotions=1))
    test_map('stale selected v1 path rejected', lambda x: x['inputs']['selected_records'].update(
        path='campaign-code/theory382/root/selected-records-input-v1.json'))
    test_map('false input digest rejected', lambda x: x['inputs']['record_assembly'].update(sha256='0' * 64))
    test_map('false input size rejected', lambda x: x['inputs']['residual_handoff'].update(bytes=1))
    test_map('repository escape rejected', lambda x: x['inputs']['successor_portfolio'].update(path='../escape.json'))

old_pub = ROOT / 'campaign-code/theory382/publication-prep'
old_close = ROOT / 'campaign-code/theory382/closure-prep'
for old_directory, new_directory in [(old_pub, PUB), (old_close, CLOSE)]:
    for new in sorted(new_directory.glob('*.py')):
        old = old_directory / new.name
        if not old.exists():
            continue
        def predecessor_constants(path):
            return sorted(node.value for node in ast.walk(ast.parse(path.read_text()))
                          if isinstance(node, ast.Constant)
                          and isinstance(node.value, str)
                          and ('theory381/' in node.value or node.value.startswith('theory381-')))
        ok('predecessor381 constants unchanged in ' + new.parent.name + '/' + new.name,
           predecessor_constants(old) == predecessor_constants(new))

for name in ['campaign_context_v1.py', 'publication_io_v1.py', 'run_publication_v1.py']:
    ok('unchanged engine bytes for ' + name, (old_pub / name).read_bytes() == (PUB / name).read_bytes())

for name in ['preflight_v1.py', 'publish_scoped_math_v1.py',
             'assemble_records_v1.py', 'finalize_continuity_v1.py']:
    old_source = (old_pub / name).read_text()
    new_source = (PUB / name).read_text()
    def normalized_guards(text):
        result = []
        for node in ast.walk(ast.parse(text)):
            is_assert = isinstance(node, ast.Assert)
            is_require = (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                          and node.func.id in ('require', 'require_runner'))
            if is_assert or is_require:
                expression = ast.unparse(node)
                for filename in expected.values():
                    old_filename = filename.replace('-v3.json', '-v2.json') if filename.startswith('record-assembly') else filename.replace('-v2.json', '-v1.json')
                    expression = expression.replace(filename, old_filename)
                result.append(expression)
        return sorted(result)
    ok('all existing authority and conservation guards retained in ' + name,
       normalized_guards(old_source) == normalized_guards(new_source))

old_finish = (old_close / finish.name).read_text().replace(
    "Fraction(effort['protected_implementation_units'], effort['total_substantive_units'])",
    "Fraction(str(effort['protected_implementation_units'])) / Fraction(str(effort['total_substantive_units']))")
ok('all closure guards preserved apart from reviewed exact-decimal conversion',
   normalized_guards(old_finish) == normalized_guards(finish_source))

receipt = dict(schema='Theory382VersionMigrationIndependentEngineeringReview-v1',
               status='PASS-ENGINEERING-ONLY', automatic_promotions=0,
               root_adjudicated=False, checks=checks,
               publication_stage_executions=0, activation_executions=0,
               closure_stage_executions=0, successor_capture_executions=0,
               actual_campaign_closure_claimed=False,
               exact_decimal_fixture=dict(protected=11.0, total=35.5, fraction='22/71'),
               helper_pins=[pin(p) for p in sorted(PUB.glob('*.py'))]
                           + [pin(p) for p in sorted(CLOSE.glob('*.py'))],
               continuation=pin(continuation), review_implementation=pin(Path(__file__)),
               limitation='Pure functions and static guards only; live publication, manual validation, official continuity checks and actual clean closure remain root obligations.')
(HERE / 'review-v1.json').write_text(json.dumps(receipt, sort_keys=True, indent=2) + '\n')
print(json.dumps(dict(status=receipt['status'], checks=len(checks),
                      publication_stage_executions=0, closure_stage_executions=0)))
