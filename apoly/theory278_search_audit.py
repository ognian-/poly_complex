"""Post-freeze read-only accounting; cannot rerank or replace source reviews."""
import copy
import json
from collections import Counter
from theory278_search import (ROOT, FREEZE, DESIGN, REGISTRY, INPUTS, read,
                              verify_freeze, source_exposed, all_returned)
from theory274_search import sha, write_new
from atlas_search_driver_v2 import digest


def events(path):
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    for row in rows:
        raw = copy.deepcopy(row); expected = raw.pop('event_sha256')
        if digest(raw) != expected: raise AssertionError('event digest mismatch')
    return rows


def main():
    verify_freeze()
    path = ROOT / 'theory278-search-attempt-001.jsonl'
    probe_paths = [ROOT / ('theory278-search-probe-attempt-%03d.jsonl' % n) for n in (1,2)]
    rows = events(path)
    native = [r for p in probe_paths for r in events(p)]
    assert read(path.with_suffix('.json'))['status'] == 'completed'
    assert read(probe_paths[0].with_suffix('.json'))['status'] == 'failed-retained'
    assert read(probe_paths[1].with_suffix('.json'))['status'] == 'completed'
    correction = read(ROOT / 'theory278-search-probe-correction-freeze.json')
    for p, expected in correction['files'].items():
        assert sha(ROOT / p) == expected
    cards = read(REGISTRY)['cards']; families = read(INPUTS)['families']
    by_id = {c['id']: c for c in cards}
    assert len(rows) == 12
    summaries = []
    for q in read(DESIGN)['questions']:
        block = {r['arm']: r for r in rows if r['question']['id'] == q['id']}
        assert set(block) == {'parent-unary','reviewed-mechanisms'}
        parent, contract = block['parent-unary'], block['reviewed-mechanisms']
        assert parent['request'] == contract['request']
        assert parent['parent_full_result'] == contract['parent_full_result']
        for row in block.values():
            assert row['display_cap'] == 4 and len(row['portfolio']) <= 4
            assert row['manual_review_slots'] == 2 and row['native_checker_calls'] == 0
            assert all(not r['execution_authority'] and not r['source_to_object_cast'] for r in row['portfolio'])
        pids = {rid for r in parent['portfolio'] for rid in r['ids']}
        cids = {rid for r in contract['portfolio'] if r['kind'] == 'parent-candidate' for rid in r['ids']}
        aliases = {rid for r in contract['portfolio'] if r['kind'] == 'reviewed-contract' for rid in r['ids']}
        unknown = next((r for r in parent['portfolio'] if r['semantic_status'] == 'unknown'), None)
        assert unknown is None or unknown in contract['portfolio']
        summaries.append({'question': q['id'],
            'parent_portfolio_ids': sorted(pids),
            'contract_portfolio_parent_contacts': sorted(cids),
            'manual_contract_aliases_not_new_retrieval': sorted(aliases),
            'parent_display_contacts_displaced': sorted(pids-cids-aliases),
            'unknown_reserved': unknown is not None,
            'exposure': {arm: source_exposed(row['portfolio'], by_id[families[q['probe_family']]['mechanism']])
                         for arm,row in block.items()} if q['probe_family'] else None})
    expected_attempts = 0
    for exposure in rows:
        q = exposure['question']; selected = [r for r in native if r['question'] == q['id'] and r['arm'] == exposure['arm']]
        if q['probe_family']:
            family = families[q['probe_family']]
            exposed = source_exposed(exposure['portfolio'], by_id[family['mechanism']])
            if exposed:
                assert [r['case'] for r in selected] == [c['id'] for c in family['cases']]
                expected_attempts += len(family['cases'])
                assert sum(r['checker_calls'] for r in selected) <= 2
                assert all(not r['source_index_materialized'] for r in selected)
                for r in selected:
                    assert r['exposure_event_sha256'] == exposure['event_sha256']
            else:
                assert len(selected) == 1 and selected[0]['status'] == 'source-not-exposed'
        else:
            assert len(selected) == 1 and selected[0]['status'] == 'missing-native-producer'
    assert sum('case' in r for r in native) == expected_attempts
    queue = read(ROOT / 'theory278-search-source-cards.json')
    assert len(queue['cards']) == 12 and queue['reservations'] == 24
    populated = sum(s['card'] is not None for r in queue['cards'] for s in r['reservations'])
    identity_slots = sum(r['reservations'][0]['card'] == r['reservations'][1]['card'] and
                         r['reservations'][0]['card'] is not None for r in queue['cards'])
    out = {'schema':'Theory278PostRunAudit-v1', 'freeze_sha256':sha(FREEZE),
        'retrieval_events':len(rows), 'native_events':len(native),
        'all_event_digests_valid':True, 'equal_requests_and_parent_source_results':True,
        'fixed_review_reservations':24, 'populated_review_reservations':populated,
        'same_card_first_and_unknown_reservations':identity_slots,
        'no_substitution_for_unhelpful_results':True,
        'native_attempts':expected_attempts,
        'checker_calls':sum(r.get('checker_calls',0) for r in native),
        'detector_probes':sum(r.get('detector') is not None for r in native),
        'native_statuses':dict(Counter(r['status'] for r in native)),
        'primitive_checker_statuses':dict(Counter(e['result']['status'] for r in native
            for e in r.get('result',{}).get('events',[]))),
        'original_status_assertion_failure_retained':True,
        'completed_native_cases_replayed':0,
        'three_known_calibration_families_not_independent_arm_examples':True,
        'questions':summaries,
        'source_usefulness':'main independent review, not decided by this audit',
        'automatic_promotions':0}
    write_new(ROOT / 'theory278-search-audit.json', out)
    print(json.dumps({k:v for k,v in out.items() if k != 'questions'}, sort_keys=True))


if __name__ == '__main__': main()
