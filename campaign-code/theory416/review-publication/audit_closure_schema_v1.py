"""Independent, read-only tests of the installed Theory416 closure adapters.

The only write is this review's receipt. Synthetic hostile objects exist only
in memory. No official closure command, publication, or root mutation occurs.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import ast
import importlib.util
import json
import gzip
import sys

sys.dont_write_bytecode = True
R = next(p for p in Path(__file__).resolve().parents if (p / 'AGENTS.md').is_file())
D = 'campaign-code/theory416/'
OUT = D + 'review-publication/'


def read(path):
    raw = (R / path).read_bytes()
    return json.loads(gzip.decompress(raw) if str(path).endswith('.gz') else raw)


def pin(path):
    raw = (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def check_tree(value):
    if isinstance(value, dict):
        if {'path', 'bytes', 'sha256'} <= value.keys():
            assert pin(value['path']) == {k: value[k] for k in ('path', 'bytes', 'sha256')}
        for item in value.values():
            check_tree(item)
    elif isinstance(value, list):
        for item in value:
            check_tree(item)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, R / path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


count_path = D + 'publication-engineering/review_count_view_v2.py'
binding_path = D + 'publication-engineering/whole_binding_closure_v1.py'
finish_path = D + 'publication-engineering/finish_campaign_v6.py'
count = module('independent_count', count_path)
binding = module('independent_binding', binding_path)
finish = module('independent_finish', finish_path)
review_path = D + 'review-publication/local-binding-review-v1.json'
review_before = (R / review_path).read_bytes()
review = read(review_path)
opening_ref = review['opening_operative_view']
selected_ref = review['selected_records']
opening = read(opening_ref['path'])
scope_path = D + 'root/execution-scope-v1.json'
scope = read(scope_path)
old_ref = scope['local_debt_lifecycle']
old = read(old_ref['path'])
contract_path = D + 'root/publication-contract-v1.json'
contract = read(contract_path)
input_versions_path = D + 'root/input-versions-v1.json'
input_versions = read(input_versions_path)
lifecycle_path = input_versions['inputs']['local_debt_lifecycle']['path']
local_path = D + 'root/local-binding-completion-v1.json'
residual_path = input_versions['inputs']['residual_decisions']['path']
decisions_path = contract['root_publication_decisions']['path']
lifecycle, local, residual, decisions = map(read, [
    lifecycle_path, local_path, residual_path, decisions_path])
assert input_versions['inputs']['selected_records'] == selected_ref
for ref in [opening_ref, selected_ref, old_ref, decisions['local_binding_independent_review']]:
    check_tree(ref)

tests = []


def passes(name, fn, expected=None):
    result = fn()
    if expected is not None:
        assert result == expected, (name, result, expected)
    tests.append(dict(name=name, expectation='accept', passed=True))
    return result


def rejects(name, fn):
    try:
        fn()
    except (ValueError, AssertionError, KeyError, TypeError) as error:
        tests.append(dict(name=name, expectation='reject', passed=True,
                          rejection_type=type(error).__name__, reason=str(error)))
    else:
        raise AssertionError('Hostile fixture accepted: ' + name)


counted, projection = passes('actual sealed review projection', lambda:
    count.review_count_view(review, pin(review_path), opening_ref, selected_ref, read, pin))
assert set(k for k in review if review[k] != counted[k]) == {'recommendation'}
assert counted['recommendation'] == 'PRESERVE-EXACT-COMPLETED-PREFIX'
assert counted['pending_bindings'] == 2275
assert counted['old_completed_inputs'] == counted['total_completed_inputs'] == 155
assert counted['new_whole_binding_closures'] == counted['broad_parent_closures'] == 0
assert projection['mathematical_claims_and_exact_binding_partition_unchanged'] is True
assert projection['mathematical_authority_expansion'] is False
passes('actual root contract resolves sealed continuity v2, without path clone', lambda:
    finish.independent_review_path(contract, selected_ref, opening_ref), review_path)


def synthetic_count(review_change=None, opening_change=None, stale_pin=False, detached_body=False):
    """Re-pin mutated fixtures, so tests reach content guards, not stale hashes."""
    rv, op = deepcopy(review), deepcopy(opening)
    if opening_change:
        opening_change(op)
    virtual = {OUT + 'synthetic-opening-v1.json': op}
    def vpin(path):
        if path not in virtual:
            return pin(path)
        raw = json.dumps(virtual[path], sort_keys=True, separators=(',', ':')).encode()
        return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    oref = vpin(OUT + 'synthetic-opening-v1.json')
    rv['opening_operative_view'] = oref
    if review_change:
        review_change(rv)
    rpath = OUT + 'synthetic-review-v1.json'
    virtual[rpath] = deepcopy(rv)
    rref = vpin(rpath)
    if stale_pin:
        rref['sha256'] = '0' * 64
    if detached_body:
        rv['pending_bindings'] += 1
    return count.review_count_view(rv, rref, oref, selected_ref,
        lambda p: deepcopy(virtual[p]) if p in virtual else read(p), vpin)


def setkey(key, value):
    return lambda x: x.__setitem__(key, value)


derived, omitted_projection = passes('omitted display counts derive from exact sets', lambda:
    synthetic_count(lambda x: [x.pop(k) for k in ('old_completed_inputs', 'total_completed_inputs')]))
assert derived['old_completed_inputs'] == derived['total_completed_inputs'] == 155
for key, value in [
    ('old_completed_inputs', 154), ('old_completed_inputs', False),
    ('total_completed_inputs', 156), ('pending_bindings', 2274),
    ('pending_bindings', True), ('new_whole_binding_closures', 1),
    ('new_whole_binding_closures', False), ('broad_parent_closures', 1),
    ('broad_parent_closures', False), ('automatic_promotions', 1),
    ('automatic_promotions', False), ('independent_of_primary', False),
    ('recommendation', 'ACCEPT-ALL-SCOPED-RESULTS'), ('status', 'PASS'),
    ('schema', 'Theory414IndependentExactBindingReview-v1'),
    ('accepted_bindings', [{'commitment_id': 'invented', 'facet_id': 'invented'}]),
    ('bindings', [{'commitment_id': 'invented', 'facet_id': 'invented'}]),
    ('record_ids', ['t415-analytic-1']), ('new_producers', ['invented']),
    ('completed_prefix_exactly_preserved', False),
    ('do_not_rewrite_historical_record_or_contexts', False),
    ('preserve_completed_binding_as_input_and_reopen_after_dependency_change', False),
    ('selected_records', opening_ref),
]:
    rejects('review mutation ' + key + '=' + repr(value),
            lambda k=key, v=value: synthetic_count(setkey(k, v)))
rejects('changed review digest', lambda: synthetic_count(stale_pin=True))
rejects('provided review differs from pinned body', lambda: synthetic_count(detached_body=True))
rejects('opening duplicate pending pair', lambda: synthetic_count(opening_change=lambda x:
    x['operative_pairs'].append(x['operative_pairs'][0])))
rejects('opening missing pending pair', lambda: synthetic_count(opening_change=lambda x:
    x['operative_pairs'].pop()))
rejects('opening completed overlaps pending', lambda: synthetic_count(opening_change=lambda x:
    x['completed_local_pairs'].append(x['operative_pairs'][0])))
rejects('opening missing historical pair', lambda: synthetic_count(opening_change=lambda x:
    x['all_historical_pairs'].pop()))
rejects('opening boolean promotion counter', lambda: synthetic_count(opening_change=
    setkey('automatic_promotions', False)))

# Prefer the exact serialized current successor once root has produced it.
# An identity fixture is explicit and grants no official-check authority.
successor_path = D + 'root/operative-successor-view-v1.json'
actual_successor_exercised = (R / successor_path).is_file()
successor = read(successor_path) if actual_successor_exercised else deepcopy(opening)
fixture_kind = ('actual root serialized successor and actual root lifecycle/local/residual inputs' if actual_successor_exercised else 'synthetic identity successor; actual pinned root lifecycle/local/residual inputs')
expected_partition = dict(parents=63, facets=558, bindings=2275,
                          completed_inputs=155, new_whole_binding_closures=0)


def partition_mutation(which=None, change=None):
    documents = [deepcopy(x) for x in [old, lifecycle, opening, successor, local, counted, residual]]
    if which is not None:
        change(documents[which])
    return binding.exact_partition(*documents)


passes('actual root inputs with explicitly identified successor', partition_mutation, expected_partition)
rejects('unprojected recommendation cannot bypass exact_partition schema', lambda:
    binding.exact_partition(old, lifecycle, opening, successor, local, review, residual))
for which, label, mutate in [
    (1, 'completed prefix removed', lambda x: x['completed_bindings'].pop()),
    (1, 'completed historical evidence altered', lambda x: x['completed_bindings'][0].update(audit_hostile=True)),
    (1, 'completed duplicate appended', lambda x: x['completed_bindings'].append(x['completed_bindings'][0])),
    (1, 'lifecycle broad parent closed', setkey('all_broad_original_parents_pending', False)),
    (3, 'successor pending dropped', lambda x: x['operative_pairs'].pop()),
    (3, 'successor completed input reopened', lambda x: x['operative_pairs'].append(x['completed_local_pairs'].pop())),
    (3, 'successor historical order changed', lambda x: x['all_historical_pairs'].reverse()),
    (3, 'successor new pending record introduced', setkey('pending_record_ids', ['invented'])),
    (4, 'local completed count inflated', setkey('new_completed_inputs', 156)),
    (4, 'local old completed count reduced', setkey('old_completed_inputs', 154)),
    (4, 'local pending investigation count reduced', setkey('prospective_binding_investigations', 2274)),
    (4, 'local fake closure count', setkey('new_whole_binding_closures', 1)),
    (4, 'local broad parent claim', setkey('full_parent_closed', True)),
    (4, 'local root authority removed', setkey('root_adjudicated', False)),
    (5, 'review fake whole producer', setkey('new_producers', ['invented'])),
    (6, 'residual root authority removed', setkey('root_adjudicated', False)),
]:
    rejects(label, lambda w=which, m=mutate: partition_mutation(w, m))
rejects('residual unregistered binding introduced', lambda: partition_mutation(6, lambda x:
    next(iter(x['residual_targets'].values()))['existing_bindings'].append(
        {'commitment_id': 'invented', 'facet_id': 'invented'})))

admission = passes('actual zero-discharge decision has no admission', lambda:
    binding.validate_admission(decisions, selected_ref, opening_ref, read, check_tree))
assert admission is None
passes('actual lifecycle exact completed-prefix equality', lambda:
    len(binding.validate_lifecycle(old['completed_bindings'], lifecycle['completed_bindings'], admission)), 155)


def admission_mutation(key, value):
    changed = deepcopy(decisions)
    changed[key] = value
    return binding.validate_admission(changed, selected_ref, opening_ref, read, check_tree)


for key, value in [('binding_completion_admission', pin(review_path)),
                   ('new_whole_binding_closures', False),
                   ('new_exact_local_discharges', False),
                   ('new_whole_binding_closures', 1),
                   ('new_exact_local_discharges', 1)]:
    rejects('admission mutation ' + key + '=' + repr(value),
            lambda k=key, v=value: admission_mutation(k, v))

# Independently derive occurrence counts from the current resolved inventory.
# The raw original manifest alone omits historical discussion addenda.
context_view = finish.context_inventory(scope)
coverage_path = D + 'root/complete-receiver-coverage-v1.json.gz'
coverage = read(coverage_path)
context_counts = passes('actual occurrence partition including historical discussion addenda', lambda:
    finish.derive_counts(context_view, coverage, opening, admission, lifecycle))
assert context_counts == dict(historical_bindings=2430,historical_contexts=5353,
    opening_investigated_bindings=2275,opening_investigated_contexts=5070,
    inherited_completed_bindings=155,inherited_completed_contexts=283,
    new_completed_bindings=0,new_completed_contexts=0,successor_pending_bindings=2275,
    successor_pending_facets=558,successor_active_contexts=5070,
    successor_completed_bindings=155,successor_completed_contexts=283)
for label, mutation in [
    ('duplicate context index', lambda c: c['rows'][0]['all_context_indices'].append(c['rows'][0]['all_context_indices'][0])),
    ('missing context index', lambda c: c['rows'][0]['all_context_indices'].pop()),
    ('missing active coverage row', lambda c: c['rows'].pop()),
    ('duplicate active coverage row', lambda c: c['rows'].append(c['rows'][0])),
]:
    def bad_context(mutation=mutation):
        changed=deepcopy(coverage);mutation(changed)
        return finish.derive_counts(context_view,changed,opening,admission,lifecycle)
    rejects(label,bad_context)

# Read the installed call graph, not a copied substitute or a future gate.
tree = ast.parse((R / finish_path).read_text())
validate = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'validate')
calls = [n for n in ast.walk(validate) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)]
part_calls = [n for n in calls if n.func.id == 'exact_partition']
assert len(part_calls) == 1 and isinstance(part_calls[0].args[5], ast.Name)
assert part_calls[0].args[5].id == 'review_counted'
positions = {name: min(n.lineno for n in calls if n.func.id == name)
             for name in ('review_count_view', 'exact_partition', 'validate_admission', 'validate_lifecycle')}
assert positions['review_count_view'] < positions['exact_partition'] < positions['validate_admission'] < positions['validate_lifecycle']
assert any(isinstance(n, ast.ImportFrom) and n.module == 'review_count_view_v2'
           and any(a.name == 'review_count_view' for a in n.names) for n in tree.body)
assert 'closure-schema-review-v1.json' in ast.get_source_segment((R / finish_path).read_text(), validate)
assert finish.APPLY is False and finish.PLANNED == {}
assert (R / review_path).read_bytes() == review_before
tests.append(dict(name='installed finish uses v2 projection then exact partition and separate admission/lifecycle gates',
                  expectation='static wiring plus actual independent-review resolver', passed=True))

input_paths = ([successor_path] if actual_successor_exercised else []) + [input_versions_path, coverage_path, count_path, binding_path, finish_path, review_path, scope_path,
               opening_ref['path'], selected_ref['path'], old_ref['path'],
               lifecycle_path, local_path, residual_path, decisions_path, contract_path,
               OUT + 'audit_closure_schema_v1.py']
result = dict(
    schema='Theory416IndependentClosureSchemaChecks-v1', status='PASS-ADVISORY',
    automatic_promotions=0, inputs=[pin(p) for p in input_paths],
    tested_real_review_projection=projection,
    exact_partition=expected_partition, context_counts=context_counts, partition_fixture_kind=fixture_kind,
    actual_serialized_successor_exercised=actual_successor_exercised,
    successor_fixture_rule=('No successor fixture: exact serialized current root successor was exercised.' if actual_successor_exercised else 'Deep copy exact pinned opening; no pair changes, no new evidence or closures.'),
    actual_official_successor_or_campaign_closure_executed=False,
    sealed_review_bytes_unchanged=True,
    helpers_called_on_actual_data=['review_count_view', 'independent_review_path', 'validate_admission', 'validate_lifecycle'],
    closure_wiring_line_numbers=positions,
    positive_checks=sum(t['expectation'] != 'reject' for t in tests),
    hostile_checks=sum(t['expectation'] == 'reject' for t in tests), tests=tests,
    authority_limits=[
        'No mathematical proof or whole-binding closure follows from summary projection.',
        'The root closure validator must still consume the actual serialized successor and official conservation checks.',
        'Residual subset validation alone does not prove all-binding coverage; sealed continuity and official coverage checks supply that separate obligation.',
        'These tests cover the actual zero-discharge campaign. They do not certify every possible nonzero admission.',
        'Some equality-based counter checks in exact_partition are not strict types individually; reviewed input and admission gates enforce strict zero/count types on the actual route.',
        'The finish schema-review status guard compares automatic_promotions to zero without a standalone strict-type check. This review supplies a genuine integer zero; no general malformed-schema rejection claim is made.',
    ],
    substantive_research_effort=0, protected_paper_to_execution_effort=0,
    effort_note='Fresh schema/integrity validation is administrative verification. No new mathematical or paper-to-execution implementation is claimed.')
target = R / OUT / 'closure-schema-checks-v1.json'
raw = (json.dumps(result, indent=2, sort_keys=True) + '\n').encode()
if target.exists():
    assert target.read_bytes() == raw, 'Immutable receipt differs'
else:
    target.write_bytes(raw)
print(json.dumps(dict(status=result['status'], positive_checks=result['positive_checks'],
                     hostile_checks=result['hostile_checks'], partition=expected_partition,
                     receipt=pin(str(target.relative_to(R)))), indent=2))
