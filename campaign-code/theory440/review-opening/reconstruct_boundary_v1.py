#!/usr/bin/env python3
"""Independently reconstruct ledger scheduling; never replay historical mathematics."""
from pathlib import Path
import collections
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BASELINE = '7fdd0a186207189e31b72009c031509e562cad83'


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=digest(raw))


def read(path):
    return json.loads((ROOT / path).read_text())


def verified(ref):
    assert pin(ref['path']) == ref, ref['path']
    return read(ref['path'])


def main():
    manifest_path = 'discovery-frontier/commitment-segments/manifest-v000027.json'
    manifest = read(manifest_path)
    status, registrations, last_events = {}, {}, {}
    sequence = total_bytes = 0
    whole = hashlib.sha256()
    kinds = collections.Counter()
    for segment in manifest['segments']:
        raw = (ROOT / segment['path']).read_bytes()
        assert len(raw) == segment['bytes'] and digest(raw) == segment['sha256']
        assert len(raw) < 100_000_000
        assert segment['global_byte_start'] == total_bytes
        assert segment['first_sequence'] == sequence + 1
        whole.update(raw)
        total_bytes += len(raw)
        count = 0
        for line in raw.splitlines():
            event = json.loads(line)
            sequence += 1
            count += 1
            assert type(event['sequence']) is int and event['sequence'] == sequence
            kind = event['event']
            kinds[kind] += 1
            if kind == 'register':
                cid = event['commitment_id']
                assert cid not in status
                registrations[cid] = event
                status[cid] = event['status']
            elif kind == 'attempt':
                cid = event['commitment_id']
                assert status[cid] != 'closed'
                if event['outcome'] == 'closed':
                    assert event['adjudicated_by'] == 'root'
                    assert event['completion_test_addressed'] == registrations[cid]['completion_test']
                status[cid] = 'closed' if event['outcome'] == 'closed' else 'partial'
            elif kind == 'reopen':
                status[event['commitment_id']] = 'pending'
            else:
                assert kind == 'change'
            if sequence >= 6066:
                last_events[sequence] = event
        assert segment['events'] == count and segment['last_sequence'] == sequence
    assert manifest['logical'] == dict(bytes=total_bytes, events=sequence, sha256=whole.hexdigest())
    assert sequence == 6069 and len(status) == 492

    prior_path = 'campaign-code/theory439/continuity/staged-v1/successor-execution-scope.json'
    prior = read(prior_path)
    conservation = verified(prior['conservation_scope'])
    facets_path = 'campaign-code/theory439/root/facet-handoff-v1.json'
    facets = read(facets_path)
    backlog_path = 'theory439-discovery-backlog-v1.json'
    backlog = read(backlog_path)
    installation = read('campaign-code/theory439/root/closure-installation-v1.json')
    review = verified(installation['coverage_review'])
    assert review['status'] == 'PASS' and review['events'] == 6069
    assert installation['installation']['manifest'] == pin(manifest_path)
    assert prior['opening_prefix']['manifest'] == pin(manifest_path)
    assert prior['opening_prefix']['sha256'] == whole.hexdigest()
    assert prior['opening_prefix']['events'] == 6069 == prior['opening_event_count']

    active = set(prior['active_commitment_ids'])
    deferred = set(prior['deferred_commitment_ids'])
    pending = {cid for cid, state in status.items() if state != 'closed'}
    assert len(prior['active_commitment_ids']) == len(active) == 3
    assert len(prior['deferred_commitment_ids']) == len(deferred) == 275
    assert not active & deferred and active | deferred == pending and len(pending) == 278
    assert set(conservation['carried_commitment_ids']) == pending
    assert set(conservation['must_attempt_commitment_ids']) == pending
    assert set(facets['facets']) == active
    assert sum(len(v) for v in facets['facets'].values()) == 19 == facets['facet_count']
    assert all(len(v) == len({x['facet'] for x in v}) for v in facets['facets'].values())
    assert set(prior['inherited_deferred_watch_changes']) == deferred
    assert set(backlog['original_deferred_ids']) == deferred
    assert prior['inherited_deferred_watch_changes'] == backlog['current_deferred_watch_handoff']
    assert all(prior['inherited_deferred_watch_changes'][cid] == backlog['original_watch_handoff'][cid] + [6066] for cid in deferred)
    assert all(backlog['new_deferred_watch_changes'][cid] == [6066] for cid in deferred)
    assert prior['activated_from_deferred_watch_changes'] == {'search-native-policy-migration-437': [6055]}
    assert prior['activated_from_deferred_watch_changes'] == backlog['activated_operational_watch']
    assert status['search-native-policy-migration-437'] == 'closed'
    assert prior['user_acceptance_recorded'] is False
    assert prior['full_frontier_execution_claimed'] is False
    assert prior['closure'] is None and prior['continuation_gate_required'] is True
    assert type(prior['automatic_promotions']) is int and prior['automatic_promotions'] == 0
    assert last_events[6066]['event'] == 'change'
    assert {last_events[i]['commitment_id'] for i in (6067,6068,6069)} == active
    assert all(last_events[i]['event'] == 'attempt' and last_events[i]['outcome'] == 'partial' for i in (6067,6068,6069))
    assert all(e['scope_id'] == 'theory439-paper-detour' for e in last_events.values())
    completion_digests = {}
    for item in backlog['active']:
        cid = item['commitment_id']
        assert item['original_completion_test'] == registrations[cid]['completion_test']
        assert item['facets'] == facets['facets'][cid]
        completion_digests[cid] = digest(registrations[cid]['completion_test'].encode())
    assert set(completion_digests) == active
    result = dict(
        schema='Theory440IndependentBoundary-v1', status='PASS', baseline_commit=BASELINE,
        events=sequence, commitments=len(status), closed=len(status)-len(pending), pending=len(pending),
        active=len(active), deferred=len(deferred), facets=19, event_kinds=dict(kinds),
        manifest=pin(manifest_path), prior_execution_scope=pin(prior_path), facets_pin=pin(facets_path),
        backlog_pin=pin(backlog_path), reviewed_closure=installation['coverage_review'],
        original_completion_predicate_sha256=completion_digests,
        deferred_watch_sets_preserved=275, appended_watch_sequence=6066,
        activated_closed_watch_preserved=prior['activated_from_deferred_watch_changes'],
        boundary='Closed439 reviewed evidence is trusted; physical ledger and scheduling projection independently reconstructed without historical mathematical replay.',
        mathematics_replayed=False, campaign_executed=False, automatic_promotions=0)
    (HERE / 'independent-boundary-v1.json').write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS', events=sequence, active=3, deferred=275, facets=19)))


if __name__ == '__main__':
    main()
