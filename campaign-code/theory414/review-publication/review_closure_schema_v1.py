"""Exercise the actual closure helpers with the exact reviewed nonzero partition.

Adapted from the prior checked fixture harness for the distinct current twelve predicates.
All admission/lifecycle fixtures below are in memory. They are checker tests,
not root decisions and not authoritative lifecycle files.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import gzip, importlib.util, json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory414/'
O = D + 'review-publication/'
CACHE = {}
def read(p):
    if p not in CACHE:
        b = (R/p).read_bytes()
        CACHE[p] = json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
    return CACHE[p]
def pin(p):
    b = (R/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
def check(ref):
    assert pin(ref['path']) == {k: ref[k] for k in ('path', 'bytes', 'sha256')}
def module(name, path):
    spec = importlib.util.spec_from_file_location(name, R/path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
counter_path = D + 'publication-engineering/review_count_view_v2.py'
closure_path = D + 'publication-engineering/whole_binding_closure_v1.py'
counter = module('independent_t414_counter', counter_path)
closure = module('independent_t414_closure', closure_path)
review_ref = pin(O+'local-binding-review-v1.json')
review = read(review_ref['path'])
opening_ref = review['opening_operative_view']
selected_ref = review['selected_records']
opening = read(opening_ref['path'])
view, projection = counter.review_count_view(review, review_ref, opening_ref, selected_ref, read, pin)
assert view == review
assert projection['old_completed_inputs'] == 143
assert projection['total_completed_inputs'] == 155
assert projection['new_completed_bindings'] == 12

admission = dict(schema='Theory414ExactBindingCompletionAdmission-v1',
    automatic_promotions=0, root_adjudicated=True, adjudicated_by='root',
    full_parent_closed=False, all_broad_original_parents_pending=True,
    selected_records=selected_ref, opening_operative_view=opening_ref,
    literal_questions=review['literal_questions'], independent_review=review_ref,
    completed_bindings=deepcopy(review['accepted_bindings']))
fixture_name = 'IN-MEMORY-ROOT-ADMISSION-FIXTURE-NOT-A-PUBLISHED-DECISION'
def fixture_pin(a):
    b = json.dumps(a, sort_keys=True).encode()
    return dict(path=fixture_name, bytes=len(b), sha256=sha256(b).hexdigest())
def validate_fixture(a):
    ref = fixture_pin(a)
    def rd(p):
        return a if p == fixture_name else read(p)
    def ck(r):
        if r['path'] == fixture_name:
            assert r == ref
        else:
            check(r)
    decisions = dict(new_whole_binding_closures=12, new_exact_local_discharges=12,
                     binding_completion_admission=ref)
    return closure.validate_admission(decisions, selected_ref, opening_ref, rd, ck)
assert validate_fixture(admission) == admission

old_lifecycle = read(opening['local_lifecycle']['path'])
old_rows = old_lifecycle['completed_bindings']
lifecycle = deepcopy(old_lifecycle)
lifecycle['completed_bindings'] = deepcopy(old_rows) + deepcopy(admission['completed_bindings'])
assert len(closure.validate_lifecycle(old_rows, lifecycle['completed_bindings'], admission)) == 155
closed = {(r['commitment_id'], r['facet_id']) for r in admission['completed_bindings']}
successor = deepcopy(opening)
successor['completed_local_pairs'] = deepcopy(opening['completed_local_pairs']) + [list(p) for p in sorted(closed)]
successor['operative_pairs'] = [p for p in opening['operative_pairs'] if tuple(p) not in closed]
local = dict(automatic_promotions=0, completed_bindings=admission['completed_bindings'],
    new_whole_binding_closures=12, root_adjudicated=True, adjudicated_by='root',
    full_parent_closed=False, remaining_broader_questions_retained=True,
    record_ids=['t414-analytic-11','t414-analytic-8'], binding_completion_admission=fixture_pin(admission),
    old_completed_inputs=143, new_completed_inputs=155, prospective_binding_investigations=2287)
one_pending = successor['operative_pairs'][0]
residual = dict(automatic_promotions=0, root_adjudicated=True,
    residual_targets={'synthetic-test-residual': dict(full_parent_closed=False, new_pending_records=[],
    existing_bindings=[dict(commitment_id=one_pending[0], facet_id=one_pending[1])], cross_line_guard_bindings=[])})
counts = closure.exact_partition(old_lifecycle, lifecycle, opening, successor, local, review, residual)
assert counts['bindings'] == 2275 and counts['completed_inputs'] == 155
assert counts['new_whole_binding_closures'] == 12

hostiles = []
def rejected(name, fn):
    try:
        fn()
    except (ValueError, AssertionError, KeyError) as e:
        hostiles.append(dict(name=name, rejected=True, reason=str(e)))
    else:
        raise AssertionError('Accepted hostile: ' + name)

x = deepcopy(admission); x['completed_bindings'][0]['literal_facet_question'] += ' CHANGED'
rejected('changed literal question', lambda: validate_fixture(x))
x = deepcopy(admission); x['completed_bindings'][0]['literal_guards'] = []
rejected('erased original guards', lambda: validate_fixture(x))
x = deepcopy(admission); x['completed_bindings'][0]['proof_evidence'] = []
rejected('missing mathematical proof evidence', lambda: validate_fixture(x))
x = deepcopy(admission); x['completed_bindings'][0]['record_ids'] = ['unselected-historical-id']
rejected('unselected current admission consumer', lambda: validate_fixture(x))
x = deepcopy(admission); x['completed_bindings'][0]['full_parent_closed'] = True
rejected('literal completion promoted to broad parent', lambda: validate_fixture(x))
x = deepcopy(admission); x['completed_bindings'].pop()
rejected('count substituted for exact accepted set', lambda: validate_fixture(x))
x = deepcopy(lifecycle['completed_bindings']); x[0]['facet_id'] += '-CHANGED'
rejected('rewritten completed historical prefix', lambda: closure.validate_lifecycle(old_rows, x, admission))
x = deepcopy(successor); x['operative_pairs'].append(list(next(iter(closed))))
rejected('recovered pair left pending', lambda: closure.exact_partition(old_lifecycle, lifecycle, opening, x, local, review, residual))
x = deepcopy(residual); p = next(iter(closed)); x['residual_targets']['synthetic-test-residual']['existing_bindings'] = [dict(commitment_id=p[0], facet_id=p[1])]
rejected('closed pair retained as pending residual', lambda: closure.exact_partition(old_lifecycle, lifecycle, opening, successor, local, review, x))

result = dict(schema='Theory414IndependentClosureSchemaReview-v1', status='PASS-ADVISORY',
    automatic_promotions=0, independent_of_primary=True,
    review=review_ref, selected_records=selected_ref, opening_operative_view=opening_ref,
    implementations=[pin(counter_path), pin(closure_path)], derived_projection=projection,
    counts_from_exact_partition=counts, recovered_bindings=12,
    historical_prefix_preserved=True, review_fields_and_bytes_unchanged=True,
    actual_authority_mutations=0, synthetic_root_fixtures_only=True,
    fixture_scope='In-memory root admission and lifecycle objects exercise exact original reviewed pins and accepted rows. This tests the bridge; it does not authorize or mutate the atlas, lifecycle or root decision.',
    positive_checks=['Actual read-only count bridge derives143+12=155 from exact independently reviewed sets.',
                     'Actual whole-binding admission helper accepts only the exact12 original guarded predicates with current selected8/11 consumers.',
                     'Actual lifecycle/partition helper preserves all143 previous rows and produces2275 pending/155 completed.'],
    hostile_checks=hostiles)
path = R/O/'closure-schema-review-v1.json'
b = (json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False)+'\n').encode()
if path.exists():
    assert path.read_bytes() == b
else:
    path.write_bytes(b)
print(json.dumps(dict(status='PASS', positive_checks=3, hostile_checks=len(hostiles), counts=counts)))
