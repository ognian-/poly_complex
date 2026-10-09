"""Actual362 eager-source and public-CLI review; no receiver execution."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
import theory362_live_search_current as backend
import theory362_search as operator
from continuation_search_extension import question_context
from theory261_search import ObjectRegistry, GuardError


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def pin(path):
    return dict(path=str(path.relative_to(ROOT)), sha256=digest(path))


def save(name, value):
    path = BASE / name
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return pin(path)


checks, outputs = [], []


def passed(name, **details):
    checks.append(dict(name=name, status='PASS', **details))


cfg_path = ROOT / 'theory362-search-current-v1.json'
config, ref = operator.load_config(cfg_path)
activation = json.loads((ROOT / 'theory362-search-activation-v1.json').read_text())
manifest = json.loads((ROOT / backend.EXTENSION_PATH).read_text())
assert backend.EXTENSION_SHA == digest(ROOT / backend.EXTENSION_PATH) == 'e829b7769483c84a154044812f5125eafd982445c29917768338d5085b545c51'
assert config['data'] == backend.CURRENT == manifest['current']
assert cfg_path.read_bytes() == (ROOT / 'search-current.json').read_bytes()
active_source = (ROOT / backend.BACKEND_PATH).read_text()
literal = "EXTENSION_SHA='" + backend.EXTENSION_SHA + "'"
assert active_source.count(literal) == 1
assert sha256(active_source.replace(literal, "EXTENSION_SHA='PENDING'", 1).encode()).hexdigest() == manifest['reviewed_unactivated_backend']['sha256']
backend.verify_revision()
passed('sole actual digest activation and exact configured current data')

start = perf_counter()
live = backend.AtlasObjectBoundSearch(use_catalogue=False, config=config['data'])
try:
    assert live.native.registry.snapshot()['objects'] == {}
    assert len(live.native._rules) == 420 and len(live.native._interfaces) == 432
    source = live.source
    first_path = BASE / 'first-source-query-v1.json'
    continuing = first_path.is_file()
    first = (json.loads(first_path.read_text()) if continuing else
             source.query('conic incidence odd prime generation normalized lattice', limit=4))
    assert first['automatic_promotions'] == 0
    assert first['current_root_adjudication'] == 'theory362-commitment-adjudication-v1.json'
    assert first['current_source_context_manifest'] == 'theory362-source-context-manifest-v1.json'
    assert first['continuation_authority_boundary']['new_native_rules'] == 0
    assert first['continuation_authority_boundary']['written_recipes_are_native_ports'] is False
    assert first['reviewed_external_source_candidates']['native_input_inferred'] is False
    eager = live._eager
    assert eager is not None
    for path, expected in eager.pins.items():
        assert live._pins.get(path) == expected, path
        assert digest(ROOT / path) == expected, path
    for path, expected in eager.configured_source_pins.items():
        assert live._pins[path] == expected
    assert first['source_versions'] == eager.pins
    outputs.append(pin(first_path) if continuing else save('first-source-query-v1.json', first))
    source_pin_value = dict(
        configured=eager.configured_source_pins, eager=eager.pins,
        all_eager_pins_present_in_backend=True, source_cache='/tmp/poly-complex/theory361-atlas',
        automatic_promotions=0)
    pin_map_path = BASE / 'actual-source-pin-map-v1.json'
    if pin_map_path.is_file():
        assert json.loads(pin_map_path.read_text()) == source_pin_value
        source_pin_ref = pin(pin_map_path)
    else:
        source_pin_ref = save('actual-source-pin-map-v1.json', source_pin_value)
    passed('actual eager source pins match verified backend map',
           eager_pin_count=len(eager.pins), configured_pin_count=len(eager.configured_source_pins),
           source_initialization_seconds=eager.initialization_seconds)
    print(json.dumps(dict(event='SOURCE_CONTINUATION_PASS' if continuing else 'FIRST_ACTUAL_SOURCE_QUERY_PASS', elapsed_seconds=perf_counter()-start,
                          eager_pin_count=len(eager.pins), native_checker_calls=0)), flush=True)

    new_nodes = [json.loads(line)['payload'] for line in
                 (ROOT / 'atlas-deltas/theory362/atlas/nodes.jsonl').read_text().splitlines() if line]
    assert len(new_nodes) == 80
    assert all(row['id'] in eager.metadata.rows for row in new_nodes)
    metadata_sources = {eager.metadata.rows[row['id']]['source']['path'] for row in new_nodes}
    assert metadata_sources == {'atlas-deltas/theory362/atlas/nodes.jsonl'}
    new_coordinates = [json.loads(line) for line in
                       (ROOT / 'theory362-coordinate-delta.jsonl').read_text().splitlines() if line]
    assert len(new_coordinates) == 3
    coordinate_ids = {r['id'] for r in eager.global_index.coordinates}
    assert {r['id'] for r in new_coordinates} <= coordinate_ids
    passed('actual current index exposes every new node and coordinate', nodes=80, coordinates=3)

    external = live.source.query('0806.1507v2', limit=4)
    arm = external['reviewed_external_source_candidates']
    approved = json.loads((ROOT / backend.EXTERNAL_PATH).read_text())
    assert len(arm['portfolio']) == 4
    assert [r['id'] for r in arm['portfolio']] == [r['id'] for r in approved['cards']]
    assert arm['automatic_promotions'] == 0 and arm['native_input_inferred'] is False
    assert arm['mirrored_corpus_counts_changed'] is False
    assert all(c['executable'] is False and c['input_sort'] == 'SourceCard' for c in arm['portfolio'])
    outputs.append(save('external-source-query-v1.json', external))
    passed('actual separate external arm exposes all four reviewed versioned cards',
           card_ids=[c['id'] for c in arm['portfolio']])

    context = json.loads((ROOT / backend.CONTEXT_PATH).read_text())
    assert len(context['rows']) == 63
    for row in context['rows']:
        assert question_context(backend.CONTEXT_PATH, row['question'])['rows'] == [row]
        assert question_context(backend.CONTEXT_PATH, row['question'] + ' ')['rows'] == []
    selected = min(context['rows'], key=lambda r: len(r['question']))
    exact = live.source.query(selected['question'], limit=1)
    assert exact['retained_question_context']['rows'] == [selected]
    assert exact['automatic_promotions'] == 0
    outputs.append(save('exact-original-question-query-v1.json', exact))
    passed('all63 exact contexts and actual source original-question attachment',
           original_contexts=63, actual_source_commitment=selected['commitment_id'])

    for sort in ['SourceCard', 'UnregisteredConstruction362']:
        try:
            ObjectRegistry([dict(id='source', type=sort, value=approved['cards'][0])],
                           extra_raw_types=live.native.registry.raw_types)
        except GuardError as error:
            passed('actual inherited raw-sort guard rejects ' + sort, rejection=str(error))
        else:
            raise AssertionError('unregistered raw sort accepted')
    envelope = live.propose(dict(interface='actual-root-curve-graph-cycle', inputs=['source']))
    assert envelope['translation']['status'] == 'unresolved-input'
    assert envelope['translation']['checker_calls'] == 0
    assert envelope['construction_plan'] is None
    assert envelope['source_retrieval']['status'] == 'not-requested'
    assert live.native.registry.snapshot()['objects'] == {}
    passed('source visibility supplies no native occurrence or planning input',
           translation=envelope['translation'], mathematical_receiver_calls=0)
    live.verify()
finally:
    live.close()


def cli(name, argv, positive=True):
    start = perf_counter()
    completed = subprocess.run([str(ROOT / 'campaign-code/theory361/run-python.sh'),
        str(ROOT / 'apoly/theory362_search.py'), '--config', str(cfg_path), *argv],
        cwd=ROOT, text=True, capture_output=True, timeout=180)
    value = json.loads(completed.stdout if positive else completed.stderr)
    assert completed.returncode == (0 if positive else 2), (name, completed.stderr)
    if positive:
        assert value['backend'] == 'theory362_live_search_current'
        assert value['data'] == config['data'] and value['automatic_promotions'] == 0
        assert value['atlas_mutated'] is False
    else:
        assert value['status'] == 'rejected' and value['automatic_promotions'] == 0
    outputs.append(save('cli-' + name + '-v1.json', value))
    passed('public CLI ' + name, returncode=completed.returncode, elapsed_seconds=perf_counter()-start)
    return value


info = cli('info', ['info'])['result']
assert info['backend_declared_current'] == backend.CURRENT
grammar = cli('new-grammar', ['grammar', '--output-sort', 'RelativeATAndAverageChannel', '--limit', '4'])['result']
assert len(grammar['matches']) == 1
assert grammar['matches'][0]['declaration']['semantic_executable'] is False
assert grammar['matches'][0]['execution_binding_admitted_by_this_command'] is False
coordinate = cli('new-coordinate', ['coordinates', '--id', 'coord-t362-conic-full-normalized-smith', '--limit', '2'])['result']
assert len(coordinate['matches']) == 1
assert coordinate['matches'][0]['declaration']['values'] == [1, 1, 1, 1, 1, 1, 2, 2, 2, 2]
assert coordinate['matches'][0]['scalar_equality_is_not_semantic_equivalence'] is True
query = cli('external-query', ['query', '0806.1507v2', '--limit', '4'])['result']
assert len(query['reviewed_external_source_candidates']['portfolio']) == 4
assert query['reviewed_external_source_candidates']['native_input_inferred'] is False
assert query['continuation_authority_boundary']['automatic_promotions'] == 0

request_path = BASE / 'native-unsupplied-request-v1.json'
empty_path = BASE / 'native-empty-given-v1.json'
sourcecard_path = BASE / 'native-sourcecard-given-v1.json'
request_path.write_text(json.dumps(dict(interface='actual-root-curve-graph-cycle', inputs=['source'])) + '\n')
empty_path.write_text('[]\n')
sourcecard_path.write_text(json.dumps([dict(id='source', type='SourceCard', value=approved['cards'][0])]) + '\n')
hostile = cli('sourcecard-hostile', ['native', '--request', str(request_path), '--given', str(sourcecard_path)], False)
assert 'raw input sort not registered' in hostile['reason']
planned = cli('unsupplied-native', ['native', '--request', str(request_path), '--given', str(empty_path)])['result']
assert planned['mode'] == 'planning-only'
assert planned['envelope']['translation']['status'] == 'unresolved-input'
assert planned['envelope']['translation']['checker_calls'] == 0
assert planned['envelope']['construction_plan'] is None

receipt = dict(schema='Theory362IndependentActivatedRuntimeReview-v1', status='PASS', checks=checks,
               activation=pin(ROOT / 'theory362-search-activation-v1.json'),
               dependencies=pin(ROOT / backend.EXTENSION_PATH), backend=pin(ROOT / backend.BACKEND_PATH),
               config=pin(cfg_path), manual=pin(ROOT / 'theory362-search-manual-v1.md'),
               source_pin_receipt=source_pin_ref, outputs=outputs,
               native_rules=420, native_interfaces=432, new_native_rules=0,
               original_question_count=63, native_receiver_calls=0, native_checker_calls=0,
               automatic_promotions=0, authoritative_data_mutated=False,
               source_mirror_mutated=False, positive_mathematical_profiles_replayed=False,
               limitations=['Written receiver proofs and source applicability remain root-adjudicated mathematics.',
                            'Native GL10 markings, affine fillings and standing benchmark gates are not inferred from visibility.'])
save('activated-receipt-v1.json', receipt)
print(json.dumps(dict(status='PASS', checks=len(checks), eager_pins=len(eager.pins),
                      receipt='campaign-code/theory362/review/runtime/activated-receipt-v1.json')), flush=True)
