"""Lossless Theory365 opening inventory and adaptable successor coverage audit.

Reads committed scope/ledger/software only. Never imports or constructs Source,
queries a backend, reads mirrored corpus contents, or replays mathematical tests.
Record consistency is advisory; root alone decides substantive mathematical scope.
"""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import importlib.util
import json
import re

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
OPENING = 'planning/after-theory364/scope-v1.json'
BASELINE = 'f327d1b241c78a07a5a02bc30fb1e30521afd296'
LEDGER = 'discovery-frontier/commitments-v1.jsonl'
GUARD_KEYS = frozenset(('guard', 'guards', 'expected_guards', 'retained_guards',
                        'surprise_guard', 'guard_only_parents', 'current_compact_guard_refinement'))


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=False, allow_nan=False).encode()


def read(path):
    file = ROOT / path
    raw = file.read_bytes()
    return json.loads(gzip.decompress(raw) if file.suffix == '.gz' else raw)


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def require(value, message):
    if not value:
        raise ValueError(message)


def walk(value, pointer=''):
    if type(value) is dict:
        yield pointer, value
        for key, child in value.items():
            yield from walk(child, pointer + '/' + key.replace('~', '~0').replace('/', '~1'))
    elif type(value) is list:
        for index, child in enumerate(value):
            yield from walk(child, pointer + '/' + str(index))


def zero(value):
    for pointer, row in walk(value):
        if 'automatic_promotions' in row:
            require(type(row['automatic_promotions']) is int and row['automatic_promotions'] == 0,
                    'nonzero promotion at ' + pointer)


def reconstruct(scope):
    variants, occurrences, current, candidates = defaultdict(dict), set(), set(), defaultdict(dict)
    parents = {row['commitment_id']: row for row in scope['questions']}
    require(len(parents) == len(scope['questions']), 'duplicate original question')
    for cid, parent in parents.items():
        for pointer, row in walk(parent):
            if 'facet_id' in row:
                raw = canonical(row)
                digest = sha256(raw).hexdigest()
                item = variants[row['facet_id']].setdefault(digest, dict(
                    canonical_sha256=digest, full_record=row, parent_occurrences=[]))
                item['parent_occurrences'].append(dict(commitment_id=cid, json_pointer=pointer))
                occurrences.add((cid, row['facet_id']))
        current.update((cid, row['facet_id']) for row in parent.get('current_facet_receiver_interpretations', []))
        for row in parent.get('pending_candidate_extensions', []):
            digest = sha256(canonical(row)).hexdigest()
            item = candidates[row['facet_id']].setdefault(digest, dict(
                canonical_sha256=digest, full_record=row, receiver_parent_occurrences=[]))
            item['receiver_parent_occurrences'].append(cid)
    return parents, variants, occurrences, current, candidates


def literal_packet(candidates):
    projector = candidates['t361-cm-rational-projector-successor']
    cp, actions = None, None
    for variant in projector.values():
        row = variant['full_record']
        tests = {item['id'].split('-', 1)[0]: item for item in row['advisory_literal_tests']}
        if cp is None:
            cp, actions = tests, row['next_actions']
        require(tests == cp and row['next_actions'] == actions, 'inconsistent full projector literal packet')
    prym = candidates['t361-actual-nodal-conic-cover']
    texts = {item['full_record']['all_literal_tests_full_text'] for item in prym.values()}
    require(len(texts) == 1, 'inconsistent original full Prym packet')
    full_text = next(iter(texts))
    matches = list(re.finditer(r'^\* (P[1-9])\. ', full_text, re.M))
    ptests = {m.group(1): full_text[m.start():(matches[i + 1].start() if i + 1 < len(matches)
              else full_text.index('\n\nRelevant parent questions', m.start()))].strip()
              for i, m in enumerate(matches)}
    require(set(cp) == {'CP' + str(i) for i in range(1, 10)}, 'missing CP literal test')
    require(set(ptests) == {'P' + str(i) for i in range(1, 10)}, 'missing Prym literal test')
    require(len(actions) == 5, 'missing original projector action')
    return dict(cp_tests=cp, prym_tests=ptests, prym_full_text=full_text, projector_actions=actions)


def ledger_prefix(scope):
    raw = (ROOT / LEDGER).read_bytes()
    prefix = b''.join(raw.splitlines(keepends=True)[:scope['opening_event_count']])
    require(len(prefix) == scope['opening_prefix']['bytes'], 'opening ledger byte prefix changed')
    require(sha256(prefix).hexdigest() == scope['opening_prefix']['sha256'], 'opening ledger digest changed')
    return [json.loads(line) for line in prefix.splitlines()]


def guard_profile(record):
    return {pointer + '/' + key: value for pointer, row in walk(record)
            for key, value in row.items() if key in GUARD_KEYS}


def initial_inventory():
    opening = read(OPENING)
    events = ledger_prefix(opening)
    parents, variants, incidences, current, candidates = reconstruct(opening)
    require(set(parents) == set(opening['carried_commitment_ids']) == set(opening['must_attempt_commitment_ids']),
            'opening full-question conservation failed')
    registers = {e['commitment_id']: e for e in events if e['event'] == 'register'}
    for cid, row in parents.items():
        original = registers[cid]
        require(row['question'] == original['question'], 'original question changed: ' + cid)
        require(row['completion_test'] == original['completion_test'], 'original completion test changed: ' + cid)
        require(row['original_registered_next_action'] == original['next_action'], 'original action changed: ' + cid)
    first_occurrences = {}
    for event in events:
        for pointer, row in walk(event):
            fid = row.get('facet_id')
            if fid in variants and fid not in first_occurrences:
                first_occurrences[fid] = dict(event_sequence=event['sequence'], event_kind=event['event'],
                    json_pointer=pointer, full_record=row, canonical_sha256=sha256(canonical(row)).hexdigest(),
                    guards=guard_profile(row), qualification='First complete ledger occurrence; not inferred mathematical admission')
    registered364 = opening['new_discoveries_from_theory364']['full_first_registered_variants']
    reviewed364 = {row['facet_id']: row for row in opening['new_discoveries_from_theory364']['facets']}
    guard_comparisons = []
    for first in registered364:
        reviewed = reviewed364[first['facet_id']]
        guard_comparisons.append(dict(facet_id=first['facet_id'], full_first_registered=first,
            full_root_reviewed=reviewed, first_guards=first['guards'], reviewed_guards=reviewed['guards'],
            removed_first_guards=sorted(set(first['guards']) - set(reviewed['guards'])),
            added_reviewed_guards=sorted(set(reviewed['guards']) - set(first['guards']))))
        require(not guard_comparisons[-1]['removed_first_guards'], 'first registered guard removed')
    primary, guarded = set(), set()
    for fid, packet in candidates.items():
        for row in packet.values():
            declared = set(row['full_record']['parents'])
            actual = set(row['receiver_parent_occurrences'])
            primary.update((cid, fid) for cid in actual & declared)
            guarded.update((cid, fid) for cid in actual - declared)
    summary = dict(original_questions=len(parents), historical_root_alias_facet_ids=len(variants),
        complete_facet_object_variants=sum(map(len, variants.values())), parent_facet_incidences=len(incidences),
        current_facet_ids=len({fid for _, fid in current}), current_parent_facet_incidences=len(current),
        candidate_packets=len(candidates), candidate_primary_incidences=len(primary),
        candidate_guard_only_incidences=len(guarded), cp_tests=9, prym_tests=9, projector_actions=5,
        theory364_first_registered_variants=len(registered364), theory364_author_alias_ids=3)
    require(summary == dict(original_questions=63, historical_root_alias_facet_ids=118,
        complete_facet_object_variants=256, parent_facet_incidences=771, current_facet_ids=76,
        current_parent_facet_incidences=454, candidate_packets=6, candidate_primary_incidences=62,
        candidate_guard_only_incidences=2, cp_tests=9, prym_tests=9, projector_actions=5,
        theory364_first_registered_variants=19, theory364_author_alias_ids=3), 'unexpected baseline inventory')
    mismatch = []
    for cid, row in parents.items():
        mismatch.append(dict(commitment_id=cid,
            operative_current_parent_remaining_operand=row['current_parent_remaining_operand'],
            operative_root_theory364_next_action=row['root_theory364_next_action'],
            retained_historical_exact_missing_operand=row['exact_missing_operand'],
            retained_historical_concrete_new_probe=row['concrete_new_probe'],
            warning='A fresh query must use the operative current operand and retain historical fields as full context; these old fields alone do not encode all Theory364 residuals'))
    inventory = dict(schema='Theory365IndependentFullConservationInventory-v1', automatic_promotions=0,
        opening_scope=pin(OPENING), full_original_parent_records=parents,
        all_full_facet_variants={fid: list(rows.values()) for fid, rows in variants.items()},
        first_full_ledger_facet_occurrences=first_occurrences,
        first_ledger_occurrence_absent_ids=sorted(set(variants) - set(first_occurrences)),
        first_registered_vs_reviewed_theory364_guards=guard_comparisons,
        full_candidate_packet_variants={fid: list(rows.values()) for fid, rows in candidates.items()},
        literal_packets=literal_packet(candidates), summary=summary,
        alias_map=opening['new_discoveries_from_theory364']['author_facet_aliases'])
    zero(inventory)
    compressed = OWN / 'full-opening-inventory-v1.json.gz'
    with compressed.open('xb') as stream:
        stream.write(gzip.compress(canonical(inventory), mtime=0))
    routing = dict(schema='Theory365RetainedHistoricalOperandRouting-v1', automatic_promotions=0,
        original_fields_rewritten=False, rows=mismatch,
        other_material_fields=[dict(field='clean_campaign_baseline', preserved_value=opening['clean_campaign_baseline'],
            qualification='Inherited Theory362 baseline reference, not the fresh Theory365 clean baseline; add a separately pinned campaign opening baseline'),
            dict(field='search-current.json/status', preserved_value=read('search-current.json')['status'],
                 qualification='Historical activation-time pending wording; software routes by backend/data, not status; actual final Theory364 receipts exist')])
    with (OWN / 'routing-mismatch-inventory-v1.json').open('x') as stream:
        stream.write(json.dumps(routing, sort_keys=True, indent=2) + '\n')
    output = dict(schema='Theory365IndependentOpeningConservation-v1', status='PASS_OPENING',
        created_utc=datetime.now(timezone.utc).isoformat(), authority='Independent record conservation; no proof or source admission',
        automatic_promotions=0, baseline_commit=BASELINE, opening_event_count=opening['opening_event_count'],
        opening_ledger_prefix=opening['opening_prefix'], summary=summary,
        source_backend_instances=0, mathematical_replays=0, corpus_contents_read=0,
        original_question_test_action_identity_checked=63,
        theory364_original_guard_deletions=0,
        full_inventory=pin(str(compressed.relative_to(ROOT))),
        routing_inventory=pin(str((OWN / 'routing-mismatch-inventory-v1.json').relative_to(ROOT))),
        source_guards='Full original parent records and all 256 facet variants retained verbatim; physical mirrored sources were not re-read',
        pending=['New actual scope and root discoveries', 'Changed receiver/API runtime review',
                 'Fresh prospective/current observed branches', 'Substantive passes after watched changes',
                 'Complete adaptive successor and closure validation'],
        pins=[pin(path) for path in (OPENING, 'AGENTS.md', 'research-continuity-protocol.md',
            'search-current.json', 'theory364-question-context-v1.json', 'theory364-source-context-manifest-v1.json')])
    with (OWN / 'opening-conservation-packet-v1.json').open('x') as stream:
        stream.write(json.dumps(output, sort_keys=True, indent=2) + '\n')
    return output


def successor_audit(successor_path, closing_scope=None, discovery_book=None):
    opening, successor = read(OPENING), read(successor_path)
    ledger_prefix(opening)
    old, variants, old_inc, old_current, old_candidates = reconstruct(opening)
    new, new_variants, new_inc, new_current, new_candidates = reconstruct(successor)
    events = [json.loads(line) for line in (ROOT / LEDGER).read_bytes().splitlines()]
    spec = importlib.util.spec_from_file_location('continuity_record_checker365', ROOT / 'apoly/research_commitments.py')
    commitments = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(commitments)
    current = commitments.project(events, ROOT)
    commitments.validate_scope(events, successor, (ROOT / LEDGER).read_bytes())
    require(successor['opening_event_count'] == len(events), 'successor predates latest discoveries')
    require(set(new) == set(successor['carried_commitment_ids']), 'successor missing complete parent records')
    closed = {cid for cid in old if current[cid]['status'] == 'closed'}
    require(set(old) - closed <= set(new), 'unfinished original parent omitted')
    for cid, parent in old.items():
        if cid in closed:
            continue
        target = new[cid]
        for field in ('question', 'completion_test', 'original_registered_next_action'):
            require(parent[field] == target[field], 'original full field changed: ' + cid + '/' + field)
        for field in ('retained_guards', 'source_ids', 'source_context_refs', 'watch_inputs', 'watch_lines'):
            require(target[field][:len(parent[field])] == parent[field], 'inherited source/guard/watch prefix lost: ' + cid + '/' + field)
    for fid, rows in variants.items():
        relevant = any(occurrence['commitment_id'] not in closed for row in rows.values()
                       for occurrence in row['parent_occurrences'])
        if relevant:
            require(set(rows) <= set(new_variants.get(fid, {})), 'lost complete historical/root/alias variant: ' + fid)
    require(old_inc - {(cid, fid) for cid, fid in old_inc if cid in closed} <= new_inc, 'lost parent/facet attachment')
    require(old_current - {(cid, fid) for cid, fid in old_current if cid in closed} <= new_current, 'lost current parent/facet attachment')
    for fid, rows in old_candidates.items():
        if any(cid not in closed for row in rows.values() for cid in row['receiver_parent_occurrences']):
            require(set(rows) <= set(new_candidates.get(fid, {})), 'lost original candidate variant: ' + fid)
    # Full inherited packet variants were checked above. New packet variants may
    # add current outcomes/guards; they are not forced to equal the old ontology.
    literal_packet(old_candidates)
    for field in ('current_cp_remaining_operands', 'current_prym_remaining_operands'):
        require(set(successor[field]) == set(opening[field]), 'lost current literal test operand: ' + field)
        require(all(successor[field].values()), 'empty current literal test operand')
    require(len(successor['current_projector_action_remaining_operands']) == 5,
            'lost current projector action operand')
    fresh_registered = []
    for event in events[opening['opening_event_count']:]:
        for facet in event.get('persistent_candidate_extensions', []):
            fid = facet['facet_id']
            fresh_registered.append((fid, sha256(canonical(facet)).hexdigest()))
            require(sha256(canonical(facet)).hexdigest() in new_variants.get(fid, {}),
                    'newly accepted first/current registration variant absent: ' + fid)
    if discovery_book:
        book = read(discovery_book)
        require(book.get('adjudicated_by') == 'root', 'unadjudicated discovery book')
        for facet in book['facets']:
            fid = facet['facet_id']
            for cid in facet['parents']:
                if cid in new:
                    require((cid, fid) in new_inc, 'new root facet missing receiver attachment')
            require(sha256(canonical(facet)).hexdigest() in new_variants.get(fid, {}), 'new full root facet missing')
    if closing_scope:
        commitments.closure_check(events, read(closing_scope), ROOT)
    zero(successor)
    return dict(schema='Theory365AdaptiveSuccessorCoverage-v1', status='PASS_RECORD_CONSERVATION',
        automatic_promotions=0, authority='Record consistency only; no fixed mathematical outcome or expected discovery count',
        original_questions=len(old), root_closed_original_questions=len(closed), successor_full_questions=len(new),
        successor_facet_ids=len(new_variants), successor_full_variants=sum(map(len, new_variants.values())),
        fresh_registered_facet_variants=len(set(fresh_registered)), source_queries_replayed=0,
        mathematical_receipts_replayed=0, closure_record_consistency_checked=bool(closing_scope),
        pins=[pin(OPENING), pin(successor_path)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--successor')
    parser.add_argument('--closing-scope')
    parser.add_argument('--discovery-book')
    parser.add_argument('--output', help='A new receipt path under this owned continuity directory')
    args = parser.parse_args()
    result = successor_audit(args.successor, args.closing_scope, args.discovery_book) if args.successor else initial_inventory()
    if args.output:
        destination = (ROOT / args.output).resolve()
        require(destination.parent == OWN.resolve(), 'receipt must stay under owned continuity directory')
        with destination.open('x') as stream:
            stream.write(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'automatic_promotions')}
                     | dict(summary=result.get('summary')), sort_keys=True))


if __name__ == '__main__':
    main()
