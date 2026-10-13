"""Run actual root inputs and all publication stages entirely in memory.

A read-only Path facade exposes serialized root inputs as if installed; writes
remain publication_io.PLAN only. No lock, install, activation, or ledger commit.
"""
from contextlib import redirect_stdout
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch
import importlib.util
import io as stream_io
import json
import runpy
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CODE = ROOT / 'campaign-code/theory397/closure-extension'
sys.path.insert(0, str(ROOT / 'campaign-code/theory397/publication-prep'))
sys.path.insert(0, str(CODE))
import publication_io_v1 as publication_io
from whole_binding_closure_v1 import exact_partition

plan_name = sys.argv[1] if len(sys.argv) > 1 else 'candidate-plan-v1.json'
seal_name = sys.argv[2] if len(sys.argv) > 2 else 'seal-v2.json'
assert Path(plan_name).name == plan_name and Path(seal_name).name == seal_name
candidate_plan = json.loads((CODE / plan_name).read_bytes())


def code_role(stem):
    matches = [row['candidate']['path'] for row in candidate_plan['outputs']
               if Path(row['candidate']['path']).name.startswith(stem + '_v')]
    assert len(matches) == 1, 'Candidate code role missing or ambiguous: ' + stem
    return ROOT / matches[0]


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


spec = importlib.util.spec_from_file_location('review_actual_authorized_serializer', code_role('assemble_authorized_inputs'))
serializer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(serializer)
plan = serializer.Plan(selection_path='campaign-code/theory397/root/selected-records-input-v2.json',
                       decisions_path='campaign-code/theory397/root/publication-decisions-v2.json',
                       continuity_inputs='campaign-code/theory397/continuity-review/advisory-packet-v3.json')
for stage in ('inputs', 'continuity', 'services'):
    getattr(serializer, 'prepare_' + stage)(plan)
print('Actual authorized inputs serialized in memory', flush=True)
publication_io.PLAN.update(plan.outputs)
publication_io.ACTIVE = True
original_read_bytes, original_read_text, original_exists = Path.read_bytes, Path.read_text, Path.exists


def planned_path(path):
    try:
        return str(path.absolute().relative_to(ROOT))
    except ValueError:
        return None


def read_bytes(path):
    relative = planned_path(path)
    return publication_io.PLAN[relative] if relative in publication_io.PLAN else original_read_bytes(path)


def read_text(path, encoding=None, errors=None, newline=None):
    relative = planned_path(path)
    if relative in publication_io.PLAN:
        return publication_io.PLAN[relative].decode(encoding or 'utf-8', errors or 'strict')
    return original_read_text(path, encoding=encoding, errors=errors)


def exists(path):
    return planned_path(path) in publication_io.PLAN or original_exists(path)


def refuse_write(*args, **kwargs):
    raise AssertionError('Direct filesystem write attempted by in-memory publication')


logs = []
with patch.object(Path, 'read_bytes', read_bytes), patch.object(Path, 'read_text', read_text), \
     patch.object(Path, 'exists', exists), patch.object(Path, 'write_bytes', refuse_write), \
     patch.object(Path, 'write_text', refuse_write):
    for stem in ('publish_scoped_math', 'assemble_records', 'finalize_continuity'):
        code_path = code_role(stem)
        name = code_path.name
        output = stream_io.StringIO()
        with redirect_stdout(output):
            runpy.run_path(str(code_path), run_name='__independent_in_memory_review__')
        logs.append(dict(stage=name, output=output.getvalue()))
        print('In-memory publication stage passed: ' + name, flush=True)
    prefix = 'campaign-code/theory397/root/'
    read = publication_io.read
    scope = read('campaign-code/theory397/execution-scope-v1.json')
    local = read(prefix + 'local-binding-completion-v1.json')
    result = exact_partition(read(scope['local_debt_lifecycle']['path']), read(prefix + 'local-debt-lifecycle-v1.json'),
        read(scope['operative_binding_view']['path']), read(prefix + 'operative-successor-view-v1.json'), local,
        read(local['independent_review']['path']), read(prefix + 'root-residual-decisions-v1.json'))
    assert result == dict(parents=63, facets=555, bindings=2288, completed_inputs=96, new_whole_binding_closures=2)
    publication = read('theory397-scoped-math-publication-v1.json')
    conservation = read(prefix + 'continuity-conservation-v1.json')
    relations = read(prefix + 'local-discharge-relations-v1.json')['rows']
    edges = [json.loads(line)['payload'] for line in publication_io.raw_bytes('atlas-deltas/theory397/atlas/edges.jsonl').splitlines()]
    answers = [row for row in edges if row['kind'] == 'answers-binding-local-test']
    assert len(relations) == len(answers) == 2
    assert {(r['parent_commitment_id'], r['closed_facet_id']) for r in answers} == {(r['commitment_id'], r['target']) for r in relations}
    assert local['prospective_binding_investigations'] == conservation['inherited_bindings'] == 2290
    assert conservation['successor_bindings'] == 2288 and conservation['successor_facets'] == 555
    assert conservation['inherited_contexts'] == conservation['successor_contexts'] == 5307
    assert conservation['successor_active_contexts'] == 5211
    assert len(read(prefix + 'complete-receiver-coverage-v1.json')['rows']) == 2290
    assert publication['scoped_mathematical_records'] == 74 and publication['pending_new_questions'] == 0
    assert publication_io.LEDGER_CHANGE is not None
    before, after = publication_io.LEDGER_CHANGE
    assert after.startswith(before) and len(after.splitlines()) - len(before.splitlines()) == 64
    assert all(len(raw) < 100_000_000 for raw in publication_io.PLAN.values())
    artifacts = [dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest()) for path, raw in publication_io.PLAN.items()]
    largest = max(artifacts, key=lambda row: row['bytes'])

for path in plan.outputs:
    assert not original_exists(ROOT / path), 'A root input was unexpectedly installed during preview'
assert original_read_bytes(ROOT / publication_io.LEDGER) == before, 'Actual commitment ledger changed'
receipt = dict(schema='Theory397IndependentFullInMemoryPublicationReview-v1', status='PASS-ADVISORY',
    automatic_promotions=0, authoritative_writes_performed=False, actual_publication_performed=False,
    read_facade='Path reads resolve already validated root input bytes and publication PLAN; source code is unmodified.',
    root_decisions=pin(plan.decisions_path), selected=pin(plan.selected_path), continuity=pin(plan.continuity_inputs),
    candidate_seal=pin('campaign-code/theory397/closure-extension/' + seal_name),
    candidate_plan=pin('campaign-code/theory397/closure-extension/' + plan_name),
    partition=result, opening_binding_investigations=2290, historical_contexts=5307, successor_active_contexts=5211,
    exact_local_discharge_relations=2, atlas_local_answer_edges=2, scoped_records=74,
    publication_counts={key: publication[key] for key in ('new_counts', 'global_counts', 'cumulative_reviewed_records',
        'cumulative_scoped', 'cumulative_pending', 'new_checked_services', 'total_checked_services')},
    planned_ledger_append_events=64, root_input_files=len(plan.outputs), total_planned_artifacts=len(artifacts),
    largest_artifact=largest, logs=logs, outputs=artifacts,
    limits=['Actual installation, live alias activation, official closure commands, clean closure and push were not performed.'])
destination = HERE / 'publication-preview-v1.json'
payload = json.dumps(receipt, indent=2, sort_keys=True) + '\n'
assert not destination.exists() or destination.read_text() == payload
destination.write_text(payload)
print(json.dumps(dict(status=receipt['status'], partition=result, artifacts=len(artifacts), exact_local_edges=2, largest_artifact=largest)))
