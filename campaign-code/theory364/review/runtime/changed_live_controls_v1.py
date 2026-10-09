"""Bounded actual current4 checks. Root readiness and activation are required.

All63 original watch queries belong to root's fully captured watch runner.
This controls changed data/card guards and does not replay a positive theorem.
"""
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import gzip
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def write(name, value, compressed=False):
    target = OWN / name
    raw = (json.dumps(value, indent=2, sort_keys=True) + '\n').encode()
    if compressed:
        raw = gzip.compress(raw, mtime=0)
    with target.open('xb') as stream:
        stream.write(raw)
    return pin(str(target.relative_to(ROOT)))


def main():
    from theory364_live_search_current import AtlasObjectBoundSearch, CURRENT, EXTENSION_SHA, EXTERNAL_PATH
    from continuation_search_extension import extension_pins, question_context
    from verified_pin_snapshot import SnapshotRejected
    assert EXTENSION_SHA != 'PENDING', 'root activation required'
    config = read('search-current.json')
    assert config['backend'] == 'theory364_live_search_current' and config['data'] == CURRENT
    assert (ROOT / 'search-current.json').read_bytes() == (ROOT / 'theory364-search-current-v1.json').read_bytes()
    context = read('theory364-question-context-v1.json')
    scope = read('campaign-code/theory364/execution-scope-v1.json')
    parents = {r['commitment_id']: r for r in scope['questions']}
    assert len(context['rows']) == len(parents) == 63
    for row in context['rows']:
        old = parents[row['commitment_id']]
        for key in ('question', 'completion_test', 'original_registered_next_action'):
            assert row[key] == old[key]
        assert question_context('theory364-question-context-v1.json', row['question'])['rows'] == [row]
    assert question_context('theory364-question-context-v1.json', context['rows'][0]['question'] + ' ')['rows'] == []
    cards = read(EXTERNAL_PATH)['cards']
    assert all(type(c['text']) is str and c['text'] for c in cards)
    valid = read('search-examples/t361-graph-inputs.json')[0]
    relabelled = dict(id='independent_current4_SourceCard_relabel', type=valid['type'], value=deepcopy(cards[0]))
    start = time.monotonic()
    live = AtlasObjectBoundSearch(given=[valid, relabelled], use_catalogue=False, config=CURRENT)
    controls = []
    try:
        live.verify()
        assert live._snapshot is not None and live._snapshot.statistics['initial_sha_reads'] == len(live._snapshot.expected)
        initial = dict(live._snapshot.statistics)
        retained3 = extension_pins('theory363-search-revision-dependencies-v2.json', 'apoly/theory363_live_search_current_v2.py')
        assert all(live._pins.get(p) == digest for p, digest in retained3.items())
        assert len(live.native._rules) == 420 and len(live.native._interfaces) == 432
        controls.append(dict(name='Complete actual current4 initialization seals every retained3/current4 and eager pin', status='PASS', retained3_pins=len(retained3), sealed_physical_pins=len(live._snapshot.expected), native_rules=420, native_interfaces=432))
        print(json.dumps(dict(checkpoint='initialized-current4', elapsed_seconds=time.monotonic()-start)), flush=True)
        source = live.source
        index = source.global_index
        nodes_path = 'atlas-deltas/theory364/atlas/nodes.jsonl'
        nodes = [json.loads(line)['payload'] for line in (ROOT / nodes_path).read_text().splitlines()]
        for row in nodes:
            assert index.load(index.handle(row['id'])) == row
            assert source.metadata.rows[row['id']]['source']['path'] == nodes_path
            assert row['automatic_promotions'] == 0 and row.get('semantic_executable', False) is False
        coordinates = read('theory364-coordinate-delta.json')['records']
        for row in coordinates:
            assert index.load(index.handle(row['id'])) == row and row['id'] in source.metadata.rows
        controls.append(dict(name='Every newly published current4 node and coordinate resolves from real current4 eager handles', status='PASS', nodes=len(nodes), coordinates=len(coordinates)))
        controls.append(dict(name='Exact63 original current4 contexts conserve question/completion/action; near text abstains', status='PASS', direct_context_checks=63, Source_query_calls=0))
        try:
            live.native.registry.__class__([dict(id='independent_current4_raw_SourceCard', type='SourceCard', value=cards[0])], extra_raw_types=live.native.registry.raw_types)
        except ValueError as error:
            controls.append(dict(name='New actual current4 SourceCard is not a native raw object sort', status='PASS', rejection=str(error), checker_calls=0))
        else:
            raise AssertionError('new actual SourceCard admitted as a native raw input')
        request = read('search-examples/t361-graph-request.json')
        env = live.propose(dict(interface=request['interface'], inputs=[relabelled['id']]), max_steps=1)
        result = live.run(env, goal=env['translation']['goal'], reviewer='Theory364 independent operational reviewer', evidence='Actual newly indexed current4 SourceCard relabelled as supplied graph; no inferred receiver', checker_budget=1)
        rejected = [e for e in result['events'] if e.get('result', {}).get('status') == 'rejected']
        assert result['checker_calls'] == 1 and result['certificate'] is None and rejected
        rejection_pin = write('actual-current4-card-relabel-rejection-v1.json.gz', result, compressed=True)
        controls.append(dict(name='New current4 source payload cannot masquerade as supplied native graph', status='PASS', checker_calls=1, result=rejection_pin))
        before = dict(live._pins)
        snapshot = live._snapshot
        selected = live.source_proposals('Gamma Mellin contour residue', 'mellin-residue-contour', limit=4)
        assert live._strict_source_extension and live._snapshot is snapshot
        assert selected['selected_sources_checked_at_issuance'] is True and selected['aliases_are_native_bindings'] is False
        assert dict(live._pins) == {**live._sealed_pins, **live._authorized_source_expansions}
        assert any(not (ROOT / p).resolve().is_relative_to(ROOT) for p in before)
        for path, digest in selected['issuance_reference_pins'].items():
            assert pin(path)['sha256'] == digest
        live.verify()
        selected_pin = write('actual-current4-selected-source-v1.json.gz', selected, compressed=True)
        controls.append(dict(name='Current4+retained3 authorized external closure supports selected-source permanent exact SHA transition', status='PASS', selected=selected_pin, selected_cards=len(selected['portfolio']), new_pin_count=len(set(live._pins)-set(before)), snapshot_resealed=False))
        # In-memory receiver mutation is an isolated runtime control; no file changes.
        live.config['atlas'] = 'atlas-deltas/theory363/atlas/manifest.json'
        try:
            live.verify()
        except SnapshotRejected as error:
            assert 'configured data identity' in str(error)
        else:
            raise AssertionError('current4 instance silently accepts changed current3 data')
        live.config['atlas'] = CURRENT['atlas']
        try:
            live.verify()
        except SnapshotRejected as error:
            assert 'complete reinitialization' in str(error)
        else:
            raise AssertionError('restored receiver silently healed failed current4 instance')
        controls.append(dict(name='Current4 receiver changed to current3 poisons instance; restoration cannot heal', status='PASS', checker_calls=0))
        receipt = dict(schema='Theory364IndependentChangedLiveRuntimeControls-v1', status='PASS',
                       created_utc=datetime.now(timezone.utc).isoformat(),
                       authority='Actual changed current4 data/pin/card/software controls only; root mathematics remains separate',
                       automatic_promotions=0, controls=controls, initial_snapshot=initial,
                       extension_sha=EXTENSION_SHA, elapsed_seconds=time.monotonic()-start,
                       explicit_Source_query_calls=0, selected_source_API_calls=1,
                       original63_Source_queries_replayed=0, old_positive_native_math_replayed=False,
                       native_rejection_checker_calls=1,
                       inputs=[pin(p) for p in ('search-current.json', 'theory364-search-current-v1.json',
                           'apoly/theory364_live_search_current.py', 'theory364-search-revision-dependencies.json',
                           'theory364-question-context-v1.json', EXTERNAL_PATH,
                           'campaign-code/theory364/review/runtime/changed_live_controls_v1.py')])
        write('changed-live-controls-receipt-v1.json', receipt)
        print(json.dumps(dict(status='PASS', controls=len(controls), elapsed_seconds=receipt['elapsed_seconds'])), flush=True)
    finally:
        live.close()


if __name__ == '__main__':
    main()
