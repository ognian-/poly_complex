"""Review the frozen362 publication and staged runtime closure without activation."""
from hashlib import sha256
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
import theory362_live_search_current as backend
import theory362_search as operator
from theory361_services import pins as inherited_pins


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return dict(path=str(path.relative_to(ROOT)), sha256=digest(path))


staged_path = ROOT / 'campaign-code/theory362/search-prep/theory362-search-revision-dependencies.staged.json'
expected_manifest = 'e829b7769483c84a154044812f5125eafd982445c29917768338d5085b545c51'
assert digest(staged_path) == expected_manifest
staged = json.loads(staged_path.read_text())
assert backend.EXTENSION_SHA == 'PENDING'
assert len(staged['pins']) == len({r['path'] for r in staged['pins']}) == 51
assert staged['new_native_rules'] == staged['new_native_interfaces'] == 0
assert type(staged['automatic_promotions']) is int and staged['automatic_promotions'] == 0
for ref in staged['pins'] + staged['parent_manifests']:
    assert digest(ROOT / ref['path']) == ref['sha256'], ref['path']
inherited = inherited_pins()
assert len(inherited) == staged['inherited_strict_pins_referenced'] == 7069
fresh = {r['path']: r['sha256'] for r in staged['pins']}
assert not set(fresh) & set(inherited)
joined = dict(inherited, **fresh)
for ref in staged['parent_manifests']:
    assert joined.get(ref['path'], ref['sha256']) == ref['sha256']
    joined[ref['path']] = ref['sha256']
required = set()


def need(path, expected=None):
    actual = digest(ROOT / path)
    assert joined.get(path) == actual, ('unpinned live read', path)
    assert expected is None or expected == actual, ('changed declared read', path)
    required.add(path)


def literal(value):
    if type(value) is dict:
        if type(value.get('path')) is str and type(value.get('sha256')) is str:
            need(value['path'], value['sha256'])
        for child in value.values():
            literal(child)
    elif type(value) is list:
        for child in value:
            literal(child)


publication = read('theory362-publication.json')
config, loaded_ref = operator.load_config(ROOT / 'theory362-search-current-v1.json')
assert config['backend'] == 'theory362_live_search_current'
assert publication['current'] == backend.CURRENT == staged['current'] == config['data']
assert config['runtime_revision']['sha256'] == expected_manifest
backend_path = ROOT / backend.BACKEND_PATH
assert staged['reviewed_unactivated_backend'] == dict(path=backend.BACKEND_PATH, sha256=digest(backend_path))
old = read('campaign-code/theory362/review/runtime/preactivation-receipt-v1.json')
old_pins = {r['path']: r['sha256'] for r in old['code_pins']}
current_source = backend_path.read_text()
added_field = "        result['current_source_context_manifest'] = 'theory362-source-context-manifest-v1.json'\n"
assert current_source.count(added_field) == 1
assert sha256(current_source.replace(added_field, '', 1).encode()).hexdigest() == old_pins[backend.BACKEND_PATH]
for path in ['apoly/continuation_search_extension.py', 'apoly/theory362_search.py',
             'campaign-code/theory362/search-prep/preactivation_probe.py']:
    assert digest(ROOT / path) == old_pins[path]
freezer_path = ROOT / 'campaign-code/theory362/search-prep/freeze_extension.py'
freezer = freezer_path.read_text()
freezer_added = "        'theory362-source-context-manifest-v1.json',\n"
freezer_block = ("    source_context = read('theory362-source-context-manifest-v1.json')\n"
                 "    literal_refs(source_context['parent_manifest'])\n"
                 "    for current_source in source_context['new_sources']:\n"
                 "        literal_refs(current_source)\n")
assert freezer.count(freezer_added) == freezer.count(freezer_block) == 1
assert sha256(freezer.replace(freezer_added, '', 1).replace(freezer_block, '', 1).encode()).hexdigest() == old_pins[str(freezer_path.relative_to(ROOT))]

# Enumerate only finite live schema fields, preserving documentary boundaries.
for path in ['apoly/continuation_search_extension.py', 'apoly/theory362_search.py',
             'theory362-main-integration.md', 'theory362-publication-spec.json',
             'theory362-publication.json', backend.CONTEXT_PATH,
             'theory362-commitment-adjudication-v1.json', backend.EXTERNAL_PATH,
             'theory362-source-context-manifest-v1.json', str(freezer_path.relative_to(ROOT))]:
    need(path)
atlas = read(config['data']['atlas'])
need(config['data']['atlas'])
for ref in atlas['deltas'].values():
    need(ref['path'], ref['file_sha256'])
need(atlas['parent_manifest'], atlas['parent_manifest_sha256'])
grammar = read(config['data']['grammar'])
need(config['data']['grammar'])
need(grammar['delta_path'], grammar['delta_sha256'])
need(grammar['parent_manifest'], grammar['parent_manifest_sha256'])
coordinates = read(config['data']['coordinates'])
need(config['data']['coordinates'])
need(coordinates['jsonl'], coordinates['jsonl_sha256'])
literal(coordinates['parent_manifest'])
need(config['data']['registry'])
literal(publication['specification'])
literal(publication['publisher'])
specification = read('theory362-publication-spec.json')
literal(specification['main_review'])
for family in ['components', 'schemas', 'coordinates', 'works']:
    for row in specification[family]:
        need(row['proof'])
context = read(backend.CONTEXT_PATH)
literal(context['scope'])
literal(context['complete_contexts'])
scope = read('campaign-code/theory362/execution-scope-v1.json')
assert len(context['rows']) == len(scope['questions']) == 63
assert {r['question'] for r in context['rows']} == {r['question'] for r in scope['questions']}
for row in context['rows']:
    literal(row['full_opening_record']['scope'])
adjudication = read('theory362-commitment-adjudication-v1.json')
assert adjudication['adjudicated_by'] == 'root' and adjudication['automatic_promotions'] == 0
assert len(adjudication['rows']) == 63 and adjudication['full_parent_closures'] == 0
literal(adjudication['mathematical_evidence'])
source_context = read('theory362-source-context-manifest-v1.json')
literal(source_context['parent_manifest'])
literal(source_context['new_sources'])
literal(source_context['root_receiver_reviews'])
parent_context = read(source_context['parent_manifest']['path'])
parent_paths = {r['physical_source']['path'] for r in parent_context['sources']}
new_paths = {r['source']['path'] for r in source_context['new_sources']}
assert len(parent_context['sources']) == 86 and len(parent_paths) == 67
assert len(source_context['new_sources']) == len(new_paths) == 5 and not parent_paths & new_paths
assert source_context['total_context_identities'] == 91 and len(parent_paths | new_paths) == 72
approved = read(backend.EXTERNAL_PATH)
draft = read('campaign-code/theory362/search-prep/external-sourcecards-draft-v1.json')
assert approved['adjudicated_by'] == 'root' and approved['activation_review_pending'] is False
literal(approved['root_receiver_review'])
assert len(approved['cards']) == 4
for before, card in zip(draft['cards'], approved['cards']):
    changes = {k for k in before.keys() | card.keys() if before.get(k) != card.get(k)}
    assert changes == {'coefficient_guard'}
    assert card['input_sort'] == 'SourceCard' and card['executable'] is False
    assert card['semantic_executable'] is False and card['automatic_promotions'] == 0
    literal(card['source_ref'])
    for span in card['selected_passages']:
        need(span['physical_primary'], span['primary_sha256'])
        need(span['path'], span['sha256'])
literal(approved['selected_source_manifest'])
literal(approved['source_reader_packet'])

receipt = dict(schema='Theory362IndependentStagedRuntimeReview-v1', status='PASS',
               staged=pin(staged_path), backend=pin(backend_path), config=pin(ROOT / 'theory362-search-current-v1.json'),
               manual=pin(ROOT / 'theory362-search-manual-v1.md'), freezer=pin(freezer_path),
               inherited_pin_count=7069, fresh_pin_count=51, selected_live_pin_count=len(required),
               finite_live_closure_complete=True, same_actual_current_data=True,
               incremental_backend_change='one advisory source context pointer only',
               incremental_freezer_change='new source-context header, parent and five-source digest references only',
               source_identity_count=91, source_primary_path_count=72, original_questions=63,
               native_rules=420, new_native_rules=0, backend_activated=False,
               native_receiver_calls=0, native_checker_calls=0, automatic_promotions=0,
               default_routing_mutated=False,
               publication_notes=['Frozen config still points its recurrent_lanes metadata to Theory361; update or explicitly qualify before current publication.',
                                  'Documented recipes currently assume installed default; test against explicit theory362 snapshot before switching default.',
                                  'Positive inherited native recipe is documentation; unchanged native rules do not require replay.'],
               activation_condition='Root installs this exact staged manifest and replaces only the sole PENDING backend digest; actual eager source/config checks follow.')
out = BASE / 'staged-receipt-v1.json'
out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps(dict(status='PASS', fresh_pins=51, selected_live_pins=len(required), staged_sha256=expected_manifest)))
