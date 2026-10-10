"""Independent read-only packet, literal binding, and source-byte audit."""
from pathlib import Path
import csv, gzip, hashlib, json, runpy, sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
LANE = ROOT / 'campaign-code/theory374/analytic'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()

def read(path):
    data = path.read_bytes()
    return json.loads(gzip.decompress(data) if path.suffix == '.gz' else data)

def write(name, obj):
    (OUT / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + '\n')

assert digest((LANE / 'seal-v1.json').read_bytes()) == '5eb8c1932ff4d45f15bff9999111bae9053f7a0d910aebdb9ffed591fc7d0823'
manifest = read(LANE / 'manifest-v1.json')
artifact_results = []
for pin in manifest['artifacts']:
    p = ROOT / pin['path']
    data = p.read_bytes()
    assert len(data) == pin['bytes'] and digest(data) == pin['sha256'], pin['path']
    artifact_results.append({'path': pin['path'], 'sha256': pin['sha256'], 'verified': True})

adapter_module = runpy.run_path(str(ROOT / 'campaign-code/theory374/continuity-prep/read_inventory_v1.py'))
adapter = adapter_module['Adapter']()
bindings = read(LANE / 'literal-binding-inputs-v1.json.gz')['bindings']
receivers = read(LANE / 'receiver-passes-v1.json.gz')['receivers']
plans = read(LANE / 'facet-source-role-plans-v1.json')['plans']
qualifications = read(LANE / 'literal-facet-qualifications-v3.json')['qualifications']
facet_by_id = {r['facet_id']: r for r in plans}
q_by_id = {r['facet_id']: r for r in qualifications}
assert len(bindings) == len(receivers) == 645
assert len(plans) == len(facet_by_id) == 205
assert len(qualifications) == len(q_by_id) == 8
binding_results = []
context_count = 0
for b, r in zip(bindings, receivers):
    index, parent, facet = b['lane_ordinal'], b['commitment_id'], b['facet_id']
    assert r['binding'] == dict(lane_ordinal=index, commitment_id=parent, facet_id=facet)
    actual = adapter.binding_payload(parent, facet)
    assert digest(canonical(actual['original_operative_row'])) == b['original_row_canonical_sha256']
    assert digest(canonical(actual['current_context'])) == b['current_context_canonical_sha256']
    assert actual['all_context_refs'] == b['all_context_refs']
    assert r['literal_parent_question'] == b['literal_parent_question']
    assert r['literal_original_guard_projection'] == b['literal_original_guard_projection']
    assert r['literal_original_remaining_operand'] == b['literal_original_remaining_projection']
    assert len(r['complete_context_variant_passes']) == len(b['all_context_refs'])
    for old_ref, passed in zip(b['all_context_refs'], r['complete_context_variant_passes']):
        actual_context = adapter.reader.resolve(old_ref, adapter.documents)
        assert digest(canonical(actual_context)) == passed['canonical_sha256']
        assert passed['full_context_ref'] == old_ref
        assert passed['actual_original_receiver_completed'] is False
        context_count += 1
    assert r['NEW_receiver_local_mathematics'] == facet_by_id[facet]['NEW_mathematical_probe']
    assert r['source_theorem_imported'] is False and r['automatic_promotions'] == 0
    effective = q_by_id.get(facet, facet_by_id[facet])
    binding_results.append(dict(lane_ordinal=index, commitment_id=parent, facet_id=facet,
                               frozen_original_current_contexts_verified=True,
                               controlling_qualification=facet in q_by_id,
                               effective_probe=effective.get('NEW_receiver_local_probe', effective.get('NEW_mathematical_probe')),
                               original_receiver_completed=False))
adapter.verify()
assert context_count == 1599

source = read(LANE / 'source-actions-primary-extracts-v1.json')
source_results = []
for action in source['actions']:
    checks = []
    for item in action['literal_primary_ranges']:
        anchor = item['anchor']
        p = (ROOT / anchor['path']).resolve()
        raw = p.read_bytes()
        assert digest(raw) == anchor['sha256']
        lines = raw.decode().splitlines()[anchor['start_line'] - 1:anchor['end_line']]
        assert len(lines) == item['lines_read']
        assert digest('\n'.join(lines).encode()) == item['text_sha256']
        checks.append({'path': str(p), 'start': anchor['start_line'], 'end': anchor['end_line'],
                       'file_and_selected_text_pins_verified': True})
    source_results.append({'global_ordinal': action['global_inventory_ordinal'],
                           'local_ordinal': action['local_ordinal'],
                           'parent': action['commitment_id'], 'checks': checks})
for item in source['extra_primary_sources']:
    pin = item['file']
    p = Path(pin['path'])
    raw = p.read_bytes()
    assert len(raw) == pin['bytes'] and digest(raw) == pin['sha256']
    lines = raw.decode().splitlines()[item['start_line'] - 1:item['end_line']]
    assert digest('\n'.join(lines).encode()) == item['text_sha256']

source_first = read(LANE / 'questions-proposals-frozen-v1.json.gz')
after = read(LANE / 'afterfeedback-search-v1.json.gz')
changed = read(LANE / 'changed-receiver-afterfeedback-v3.json')
assert len(source_first['queries']) == len(after['queries']) == 678
assert len(changed['queries']) == 8
for r in after['queries'][:645]:
    index = int(r['address'])
    assert r['mathematical_feedback'] == receivers[index]['NEW_receiver_local_mathematics']
    assert r['binding'] == receivers[index]['binding']
for r in changed['queries']:
    assert r['actual_mathematical_feedback'] == q_by_id[r['facet_id']]['NEW_receiver_local_probe']
assert [r['global_inventory_ordinal'] for r in source['actions']] == [3,4,5,6,7,14,28,29,38,39,40,45]
assert all(r['automatic_promotions'] == 0 for r in after['queries'])

write('integrity-and-binding-controls-v1.json', {
    'schema': 'Theory374IndependentAnalyticPacketAudit-v1', 'status': 'PASS',
    'artifact_pins': artifact_results, 'literal_bindings': binding_results,
    'contexts_verified': context_count, 'source_range_results': source_results,
    'source_first_queries': len(source_first['queries']), 'afterfeedback_queries': len(after['queries']),
    'changed_feedback_queries': len(changed['queries']), 'source_bytes_only_read': True,
    'authority': 'independent exact metadata/byte reconstruction; not semantic proof of research completion',
    'automatic_promotions': 0})
print(json.dumps({'status': 'PASS', 'artifacts': len(artifact_results), 'bindings': len(binding_results),
                  'contexts': context_count, 'source_actions': len(source_results)}))
