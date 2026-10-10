"""Independently conserve every inherited parent, binding, context and action.

This check compares frozen current inputs and actual fresh constructor packets.
It does not replay old mathematical constructions or confer claim authority.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from functools import lru_cache
import gzip
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def canonical(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def pin(p):
    b = (ROOT / p).read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=sha256(b).hexdigest())


def read(p):
    raw = (ROOT / p).read_bytes()
    return json.loads(gzip.decompress(raw) if raw.startswith(b'\x1f\x8b') else raw)


@lru_cache(maxsize=12)
def checked(refpath, size, hashvalue):
    path = (ROOT / refpath).resolve()
    assert path.is_relative_to(ROOT.resolve()), refpath
    b = path.read_bytes()
    assert len(b) == size and sha256(b).hexdigest() == hashvalue, refpath
    return json.loads(gzip.decompress(b) if b.startswith(b'\x1f\x8b') else b)


def pointer(value, path):
    assert path.startswith('/')
    for seg in path[1:].split('/'):
        seg = seg.replace('~1', '/').replace('~0', '~')
        value = value[int(seg)] if isinstance(value, list) else value[seg]
    return value


def resolve(ref, documents):
    d = documents[ref['document']]
    value = pointer(checked(d['path'], d['bytes'], d['sha256']), ref['json_pointer'])
    raw = canonical(value)
    assert len(raw) == ref['canonical_bytes'] and sha256(raw).hexdigest() == ref['canonical_sha256']
    return value


def original_row(row, contexts, documents):
    if row.get('inherited_operative_record'):
        return resolve(row['inherited_operative_record'], documents)
    current = contexts[-1]
    return dict(commitment_id=row['commitment_id'], facet_id=row['facet_id'],
                remaining_operand=current['current_remaining_operand'],
                guards=current['literal_registered_guards'],
                prior_receiver=dict(manifest=documents['opening_scope'],
                                    json_pointer=row['latest_context_ref']['json_pointer'],
                                    full_record_preserved=True))


def main():
    inv = read('campaign-code/theory372/continuity-prep/operative-inventory-v1.json')
    context_inv = read('campaign-code/theory372/continuity-prep/all-context-occurrences-v1.json')
    action_inv = read('campaign-code/theory372/continuity-prep/all-literal-source-actions-v1.json')
    documents = inv['documents']
    opening = checked(documents['opening_scope']['path'], documents['opening_scope']['bytes'], documents['opening_scope']['sha256'])
    previous = checked(documents['predecessor_scope']['path'], documents['predecessor_scope']['bytes'], documents['predecessor_scope']['sha256'])
    assert opening['questions'] == previous['questions']
    parents = {q['commitment_id'] for q in opening['questions']}
    assert len(parents) == len(opening['questions']) == 63
    expected = {(r['commitment_id'], r['facet_id']): r for r in inv['incidences']}
    assert len(expected) == len(inv['incidences']) == 1609
    assert len({f for p, f in expected}) == 402
    assert len(context_inv['contexts']) == sum(len(r['context_indices']) for r in expected.values()) == 4525
    literal_actions = Counter((q['commitment_id'], canonical(a)) for q in opening['questions']
                             for a in q['accepted_pending_source_actions_from_theory368'])
    assert sum(literal_actions.values()) == 46
    assert Counter((r['commitment_id'], canonical(r['literal_action'])) for r in action_inv['source_actions']) == literal_actions
    contexts_verified = 0
    actual = {}
    lane_counts = []
    for lane, path, key in [
        ('analytic', 'campaign-code/theory372/analytic/receiver-passes-v1.json.gz', 'receivers'),
        ('geometry', 'campaign-code/theory372/geometry/receiver-passes-v1.json', 'rows'),
        ('integral-history', 'campaign-code/theory372/integral-history/all589-receiver-binding-passes-v1.json.gz', 'rows')]:
        packet = read(path)
        rows = packet[key]
        assignment = read(f'campaign-code/theory372/continuity-prep/assignment-{lane}-v1.json')
        assigned = { (inv['incidences'][i]['commitment_id'], inv['incidences'][i]['facet_id'])
                     for i in assignment['owned_incidence_indices'] }
        found = set()
        for r in rows:
            binding = r.get('binding', r.get('original_operative_row', r))
            pair = (binding['commitment_id'], binding['facet_id'])
            assert pair not in actual and pair not in found, pair
            found.add(pair)
            entry = expected[pair]
            refs = [context_inv['contexts'][i] for i in entry['context_indices']]
            row_refs = r.get('all_context_refs', r.get('complete_context_occurrence_refs'))
            assert row_refs == refs, pair
            contexts = [resolve(ref, documents) for ref in refs]
            contexts_verified += len(contexts)
            original = original_row(entry, contexts, documents)
            if lane == 'analytic':
                assert r['binding'] == entry, pair
                assert r['full_original_literal_guards'] == original['guards'], pair
                assert r['full_original_remaining_operand'] == original['remaining_operand'], pair
                assert r['new_receiver_probe'] and r['parent_specific_new_comparison'] and r['parent_specific_remaining_comparison']
                assert r['automatic_promotions'] == 0 and r['semantic_original_execution'] is False
            else:
                assert r['original_operative_row'] == original, pair
                if lane == 'geometry':
                    current = contexts[-1]
                    current_guards = next((current[k] for k in ['literal_registered_guards', 'current_receiver_guards', 'guards'] if k in current), original['guards'])
                    assert r['current_literal_registered_guards'] == current_guards, pair
                    assert r['current_remaining_operand'] == contexts[-1]['current_remaining_operand'], pair
                    assert r['actual_receiver_investigation'] and r['changed_actual_input_refs']
                    assert r['automatic_promotions'] == 0 and r['actual_native_output_supplied'] is False
                else:
                    assert r['full_context_occurrence_count'] == len(refs), pair
                    probe = r['receiver_specific_new_pass']
                    assert probe['parent_specific_comparison'] and probe['remaining_receiver_operand']
                    assert probe['actual_current_changed_inputs'] and probe['automatic_binding'] is False
            actual[pair] = dict(lane=lane, source_packet=pin(path), context_count=len(refs))
        assert found == assigned, lane
        lane_counts.append(dict(lane=lane, bindings=len(rows), contexts=sum(actual[k]['context_count'] for k in found)))
    assert set(actual) == set(expected) and contexts_verified == 4525
    source_actual = Counter()
    for lane, path, key, actionkey in [
        ('analytic', 'campaign-code/theory372/analytic/source-passes-v1.json', 'source_passes', 'full_literal_action'),
        ('geometry', 'campaign-code/theory372/geometry/source-action-passes-v1.json', 'source_actions', 'literal_source_action'),
        ('integral-history', 'campaign-code/theory372/integral-history/all22-literal-source-action-passes-v1.json.gz', 'rows', 'literal_action')]:
        rows = read(path)[key]
        for r in rows:
            action = r[actionkey]
            if lane == 'analytic':
                assert action['commitment_id'] == r['commitment_id']
                action = action['literal_action']
            source_actual[(r['commitment_id'], canonical(action))] += 1
            if lane == 'analytic':
                assert r['new_actual_source_receiver_probe'] and r['exact_missing_original_adapter']
                assert r['actual_original_receiver_completed'] is False and r['automatic_promotions'] == 0
            elif lane == 'geometry':
                assert r['actual_receiver_role_audit'] and r['actual_prospective_question_freeze']
                assert r['actual_native_output_supplied'] is False and r['automatic_promotions'] == 0
            else:
                assert r['new_receiver_comparison'] and r['remaining_original_action']
                assert r['literal_action_closed'] is False
    assert source_actual == literal_actions
    receipt = dict(schema='Theory372IndependentFullContextConservation-v1', status='PASS',
                   original_broad_parents=63, distinct_inherited_facets=402, inherited_binding_pairs=1609,
                   full_literal_context_occurrences=4525, literal_source_actions=46, lane_counts=lane_counts,
                   all_parent_records_literally_equal_predecessor=True,
                   all_inherited_operative_rows_and_full_context_references_independently_checked=True,
                   all_fresh_source_actions_exact_multiset_equal=True,
                   root_authority_or_original_native_execution_inferred=False, automatic_promotions=0,
                   checker=pin(Path(__file__).relative_to(ROOT)),
                   qualification='Substantive mathematical relevance remains root responsibility; this checks complete literal data conservation and actual fresh packet coverage.')
    out = OUT / 'full-context-conservation-v3.json'
    assert not out.exists()
    out.write_text(json.dumps(receipt, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status='PASS', receipt=pin(out.relative_to(ROOT))), sort_keys=True))


if __name__ == '__main__':
    main()
