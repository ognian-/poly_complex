"""Read-only engineering reconstruction against actual frozen Theory397 inputs.

Writes its advisory receipt only beside this script. No publication, authority,
alias, commitment ledger, goal, or Git mutation is performed.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import gzip
import importlib.util
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CODE = ROOT / 'campaign-code/theory397/closure-extension'
sys.path.insert(0, str(ROOT / 'campaign-code/theory397/publication-prep'))
sys.path.insert(0, str(CODE))
import whole_binding_closure_v1 as closure
from compact_questions_v1 import resolve_questions


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def load(path):
    raw = (ROOT / path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)


spec = importlib.util.spec_from_file_location('reviewed_candidate_serializer', CODE / 'assemble_authorized_inputs_v2.py')
serializer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(serializer)
selected_path = 'campaign-code/theory397/root/selected-records-input-v2.json'
admission_path = 'campaign-code/theory397/root/exact-binding-completion-admission-v1.json'
scope_path = 'campaign-code/theory397/execution-scope-v1.json'
plan = serializer.Plan(selection_path=selected_path)
scope = load(scope_path)
admission = load(admission_path)
decisions = dict(new_whole_binding_closures=2, new_exact_local_discharges=2,
                 binding_completion_admission=pin(admission_path))
validated = closure.validate_admission(decisions, pin(selected_path), scope['operative_binding_view'], plan.read, plan.check)
assert validated == admission
questions = resolve_questions(scope)
old_lifecycle = load(scope['local_debt_lifecycle']['path'])
opening = load(scope['operative_binding_view']['path'])
literal = load(admission['literal_questions']['path'])
old_rows = old_lifecycle['completed_bindings']
new_rows = old_rows + admission['completed_bindings']
closure.validate_lifecycle(old_rows, new_rows, admission)
historical = {tuple(row) for row in opening['all_historical_pairs']}
pending = {tuple(row) for row in opening['operative_pairs']}
old_pairs = {(row['commitment_id'], row['facet_id']) for row in old_rows}
closed = {(row['commitment_id'], row['facet_id']) for row in admission['completed_bindings']}
remaining = pending - closed
assert len(historical) == len(opening['all_historical_pairs']) == 2384
assert pending == historical - old_pairs
assert len(closed) == 2 and not old_pairs & closed
assert {row['binding_index'] for row in admission['completed_bindings']} == {195, 1209}
assert {row['facet_id'] for row in admission['completed_bindings']} == {'369-frontier-CM11-good-prime-saturated-stabilizer'}
for row in admission['completed_bindings']:
    original = literal['rows'][row['binding_index']]
    assert row['literal_reference']['json_pointer'] == '/rows/' + str(row['binding_index'])
    assert (row['commitment_id'], row['facet_id']) == (original['commitment_id'], original['facet_id'])
    assert row['literal_facet_question'] == original['literal_facet_question']
    assert row['literal_completion_test'] == original['literal_completion_test']
    assert row['literal_guards'] == original['guards']

census = dict(parents=len(questions), old_completed=len(old_rows), successor_completed=len(new_rows),
              opening_facets=len({f for _, f in pending}), successor_facets=len({f for _, f in remaining}),
              opening_binding_investigations=len(pending), successor_bindings=len(remaining),
              historical_contexts=sum(len(q['current_facet_receiver_interpretations']) for q in questions),
              opening_active_contexts=sum(1 for q in questions for f in q['current_facet_receiver_interpretations']
                                          if (q['commitment_id'], f['facet_id']) in pending),
              successor_active_contexts=sum(1 for q in questions for f in q['current_facet_receiver_interpretations']
                                            if (q['commitment_id'], f['facet_id']) in remaining))
assert census == dict(parents=63, old_completed=94, successor_completed=96, opening_facets=556,
                      successor_facets=555, opening_binding_investigations=2290, successor_bindings=2288,
                      historical_contexts=5307, opening_active_contexts=5213, successor_active_contexts=5211)

controls = []


def reject(name, action):
    try:
        action()
    except (ValueError, KeyError, TypeError, IndexError) as error:
        controls.append(dict(name=name, status='REJECTED', reason=str(error)))
    else:
        raise AssertionError('Hostile input accepted: ' + name)


unadmitted = dict(decisions)
unadmitted.pop('binding_completion_admission')
reject('unadmitted nonzero closure', lambda: closure.validate_admission(unadmitted, pin(selected_path), scope['operative_binding_view'], plan.read, plan.check))
malformed = dict(decisions, new_whole_binding_closures=True)
reject('boolean closure count', lambda: closure.validate_admission(malformed, pin(selected_path), scope['operative_binding_view'], plan.read, plan.check))
wrong_count = dict(decisions, new_whole_binding_closures=1, new_exact_local_discharges=1)
reject('one declared closure cannot authorize two bindings', lambda: closure.validate_admission(wrong_count, pin(selected_path), scope['operative_binding_view'], plan.read, plan.check))
rewrite = deepcopy(new_rows)
rewrite[0]['reviewer_hostile_rewrite'] = True
reject('old 94-row prefix rewritten', lambda: closure.validate_lifecycle(old_rows, rewrite, admission))
reject('missing reviewed append', lambda: closure.validate_lifecycle(old_rows, new_rows[:-1], admission))
reject('duplicate reviewed append', lambda: closure.validate_lifecycle(old_rows, new_rows + new_rows[-1:], admission))
reject('malformed string operative row', lambda: closure.pairs(['ab'], 'malformed', False))
reject('malformed dictionary operative row', lambda: closure.pairs([{'a': 1, 'b': 2}], 'malformed', False))
reject('duplicate operative incidence', lambda: closure.pairs([['a', 'b'], ['a', 'b']], 'duplicate', False))
source_pin = next(ref for ref in admission['completed_bindings'][0]['dependency_evidence'] if ref['path'].startswith('../poly-assist/'))
plan.check(source_pin)
reject('source digest drift', lambda: plan.check(dict(source_pin, sha256='0' * 64)))
reject('source traversal escape', lambda: plan.check(dict(source_pin, path='../poly-assist/sources/../../escape')))
reject('external output attempt', lambda: plan.write('../poly-assist/sources/reviewer-must-not-create.json', {}))
proof_pin = admission['completed_bindings'][0]['proof_evidence'][0]
reject('proof digest drift', lambda: plan.check(dict(proof_pin, sha256='0' * 64)))

paths = ['campaign-code/theory397/closure-extension/candidate-plan-v1.json',
         'campaign-code/theory397/closure-extension/whole_binding_closure_v1.py',
         'campaign-code/theory397/closure-extension/assemble_authorized_inputs_v2.py',
         admission_path, selected_path, scope_path, 'campaign-code/theory397/literal-discharge-review/advisory-v2.json',
         scope['local_debt_lifecycle']['path'], scope['operative_binding_view']['path'],
         admission['literal_questions']['path']]
receipt = dict(schema='Theory397IndependentExactClosureEngineeringReconstruction-v1', status='PASS-ADVISORY',
               repository_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
               automatic_promotions=0, authoritative_writes_performed=False, actual_publication_performed=False,
               pins=[pin(path) for path in paths], census=census, controls=controls,
               completed_prefix_exactly_preserved=True, exact_appended_binding_indices=[195, 1209],
               source_mirror_checked_read_only=True,
               limits=['Reconstructs the authorized successor partition from frozen current data before publication.',
                       'Checks admission serialization and exact evidence identity; mathematical proof is separately adjudicated.',
                       'Does not claim an actual publication, actual clean closure, push, or Theory398 capture.'])
output_name = sys.argv[1] if len(sys.argv) > 1 else 'reconstruction-v1.json'
assert re.fullmatch(r'reconstruction-v[1-9][0-9]*\.json', output_name)
destination = HERE / output_name
payload = json.dumps(receipt, indent=2, sort_keys=True) + '\n'
assert not destination.exists() or destination.read_text() == payload, 'Preserve earlier review evidence; choose a new version'
destination.write_text(payload)
print(json.dumps(dict(status=receipt['status'], census=census, hostile_controls=len(controls))))
