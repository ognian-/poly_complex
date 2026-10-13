"""Read-only actual-data projection and successor engine reconstruction."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import ast
import gzip
import importlib.util
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
PREFIX = 'campaign-code/theory397/continuity-review/'
transition_name = sys.argv[2] if len(sys.argv) > 2 else 'transition_exact_closure_v1.py'
assert re.fullmatch(r'transition_exact_closure_v[1-9][0-9]*\.py', transition_name)
TRANSITION = 'campaign-code/theory397/closure-extension/' + transition_name


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def load(path):
    raw = (ROOT / path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)


spec = importlib.util.spec_from_file_location('independent_successor_projection_review', ROOT / TRANSITION)
transition = importlib.util.module_from_spec(spec)
spec.loader.exec_module(transition)
paths = dict(coverage=PREFIX + 'complete-binding-supplement-v3.json.gz',
             lifecycle=PREFIX + 'local-debt-lifecycle-advisory-v2.json',
             view=PREFIX + 'operative-binding-view-advisory-v2.json',
             portfolio=PREFIX + 'successor-test-portfolio-v2.json',
             sources=PREFIX + 'source-followups-v2.json',
             scope='campaign-code/theory397/execution-scope-v1.json',
             selected='campaign-code/theory397/root/selected-records-input-v2.json')
coverage, lifecycle, view = [load(paths[key]) for key in ('coverage', 'lifecycle', 'view')]
scope = load(paths['scope'])
# This is a proposed freeze in memory, not an assertion that publication occurred.
scope['actual_theory397_successor_freeze'] = dict(new_whole_binding_closures=2, operative_facets=555,
    operative_bindings=2288, completed_local_bindings=96, active_context_occurrences=5211,
    full_context_occurrences=5307)
opening_digest = sha256(json.dumps(coverage, sort_keys=True).encode()).hexdigest()
projected = transition.operative_coverage(scope, view, coverage, lifecycle)
counts = transition.dynamic_counts(scope, view, coverage, load(paths['portfolio']), load(paths['sources']),
                                   lifecycle, load(paths['selected'])['records'])
assert counts == dict(parents=63, facets=555, bindings=2288, source_actions=46, contexts=5307,
                      completed_inputs=96, inherited_clauses=74, mandatory_tests=74, additional_source_followups=25)
assert projected['rows'] == [row for row in coverage['rows'] if not row['facet_closed']]
assert len(projected['rows']) == 2288 and projected['active_contexts'] == 5211 and projected['completed_input_contexts'] == 96
assert projected['opening_binding_investigations'] == 2290
assert coverage['active_contexts'] == 5213 and coverage['completed_input_contexts'] == 94
assert opening_digest == sha256(json.dumps(coverage, sort_keys=True).encode()).hexdigest()
outputs = transition.engine(398)
assert len(outputs) == 14
for raw in outputs.values():
    ast.parse(raw)
controls = []


def reject(name, mutate):
    values = deepcopy((scope, view, coverage, lifecycle))
    mutate(*values)
    try:
        transition.operative_coverage(*values)
    except (ValueError, KeyError, TypeError, IndexError) as error:
        controls.append(dict(name=name, status='REJECTED', reason=str(error)))
    else:
        raise AssertionError('Hostile input accepted: ' + name)


reject('drop a surviving actual pending row', lambda s, v, c, l: v['operative_pairs'].pop())
reject('reopen an actual completed binding', lambda s, v, c, l: v['operative_pairs'].append(v['completed_local_pairs'][0]))
reject('lose a closing investigation', lambda s, v, c, l: c['rows'].pop())
reject('mark surviving investigation closed', lambda s, v, c, l: next(r for r in c['rows'] if not r['facet_closed']).update(facet_closed=True))
reject('replace full opening context header by successor count', lambda s, v, c, l: c.update(active_contexts=5211, completed_input_contexts=96))
reject('wrong successor active context count', lambda s, v, c, l: s['actual_theory397_successor_freeze'].update(active_context_occurrences=5213))
reject('completed evidence no longer append suffix', lambda s, v, c, l: l['completed_bindings'].reverse())
receipt = dict(schema='Theory397IndependentSuccessorProjectionReview-v1', status='PASS-ADVISORY',
    automatic_promotions=0, authoritative_writes_performed=False, actual_capture_performed=False,
    counts=counts, opening_binding_investigations=2290, opening_active_contexts=5213,
    successor_active_contexts=5211, historical_contexts=5307, exact_row_projection=True,
    full_opening_coverage_unchanged=True, engine_roles=len(outputs), hostile_controls=controls,
    pins={key: pin(path) for key, path in paths.items()}, transition=pin(TRANSITION),
    successor_manifest=pin(transition.MANIFEST_PATH),
    candidate_plan=pin(transition.manifest['candidate_plan']['path']),
    generated_files=[dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest()) for path, raw in outputs.items()],
    limits=['Actual-data projection uses the expected closing freeze in memory.',
            'Actual clean predecessor capture and publication remain root operations.'])
output_name = sys.argv[1] if len(sys.argv) > 1 else 'successor-projection-v1.json'
assert re.fullmatch(r'successor-projection-v[1-9][0-9]*\.json', output_name)
destination = HERE / output_name
payload = json.dumps(receipt, indent=2, sort_keys=True) + '\n'
assert not destination.exists() or destination.read_text() == payload, 'Choose a new version to preserve review evidence'
destination.write_text(payload)
print(json.dumps(dict(status=receipt['status'], counts=counts, hostile_controls=len(controls), engine_roles=len(outputs))))
