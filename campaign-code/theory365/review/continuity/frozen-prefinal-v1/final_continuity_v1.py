"""Independent read-only Theory365 branch, question, and history review.

No Source construction, mathematical replay, corpus download, promotion, global
write, or commit. The only output is a new advisory receipt in this directory.
Record checks do not prove source theorems or adjudicate a broad parent closed.
"""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import json
import subprocess

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
BASELINE = 'f327d1b241c78a07a5a02bc30fb1e30521afd296'
OPENING = 'campaign-code/theory365/execution-scope-v1.json'
INHERITED = 'planning/after-theory364/scope-v1.json'
SUCCESSOR = 'planning/after-theory365/scope-v1.json'
LEDGER = 'discovery-frontier/commitments-v1.jsonl'
ADJUDICATION = 'theory365-commitment-adjudication-v1.json'
BOOK = 'theory365-discovery-candidates-v2.json'
PORTFOLIO = 'campaign-code/theory365/discovery-prep/prospective-portfolio-v1.json'
PROSPECTIVE = 'campaign-code/theory365/discovery-prep/runs/prospective-v1/receipt.json'
CURRENT = 'campaign-code/theory365/postchange/receipt.json'
CHECKED_PINS = set()


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def digest(value):
    return sha256(canonical(value)).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    raw = (ROOT / path).read_bytes()
    return json.loads(gzip.decompress(raw) if str(path).endswith('.gz') else raw)


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def verify_pin(ref):
    path, expected = ref['path'], ref['sha256']
    key = (path, expected)
    if key in CHECKED_PINS:
        return
    raw = (ROOT / path).read_bytes()
    require(sha256(raw).hexdigest() == expected, 'pin changed: ' + path)
    if 'bytes' in ref:
        require(len(raw) == ref['bytes'], 'byte count changed: ' + path)
    if 'uncompressed_sha256' in ref:
        unpacked = gzip.decompress(raw)
        require(sha256(unpacked).hexdigest() == ref['uncompressed_sha256'],
                'uncompressed pin changed: ' + path)
        require(len(unpacked) == ref['uncompressed_bytes'], 'uncompressed bytes changed')
    CHECKED_PINS.add(key)


def walk(value):
    if type(value) is dict:
        yield value
        for child in value.values():
            yield from walk(child)
    elif type(value) is list:
        for child in value:
            yield from walk(child)


def facets(scope):
    variants, attachments, operative, candidates = defaultdict(set), set(), set(), defaultdict(set)
    for parent in scope['questions']:
        cid = parent['commitment_id']
        for row in walk(parent):
            if 'facet_id' in row:
                variants[row['facet_id']].add(digest(row))
                attachments.add((cid, row['facet_id']))
        for row in parent.get('current_facet_receiver_interpretations', []):
            operative.add((cid, row['facet_id']))
        for row in parent.get('pending_candidate_extensions', []):
            candidates[row['facet_id']].add(digest(row))
    return variants, attachments, operative, candidates


def original_context(ref, parents):
    manifest = ref.get('scope') or ref.get('manifest')
    require(manifest, 'missing pinned full context manifest')
    verify_pin(manifest)
    obj = read(manifest['path'])
    for part in ref['json_pointer'].split('/')[1:]:
        part = part.replace('~1', '/').replace('~0', '~')
        obj = obj[int(part)] if type(obj) is list else obj[part]
    cid = obj['commitment_id']
    require(obj == parents[cid], 'full original context replaced: ' + cid)
    return obj


def authority_zero(value):
    for row in walk(value):
        if 'automatic_promotions' in row:
            require(type(row['automatic_promotions']) is int and row['automatic_promotions'] == 0,
                    'automatic promotion boundary changed')


def run():
    inherited, opening, successor = read(INHERITED), read(OPENING), read(SUCCESSOR)
    old = {q['commitment_id']: q for q in opening['questions']}
    next_parents = {q['commitment_id']: q for q in successor['questions']}
    require(len(old) == len(next_parents) == 63 and set(old) == set(next_parents),
            'original parent set changed')
    require(opening['questions'] == inherited['questions'], 'opening lost inherited full records')
    raw_ledger = (ROOT / LEDGER).read_bytes()
    events = [json.loads(line) for line in raw_ledger.splitlines()]
    require(len(events) == 707 and [e['sequence'] for e in events] == list(range(1, 708)),
            'ledger final sequence differs')
    require(opening['opening_event_count'] == 635, 'original event count differs')
    prefix = b''.join(raw_ledger.splitlines(keepends=True)[:635])
    require(len(prefix) == opening['opening_prefix']['bytes'] and
            sha256(prefix).hexdigest() == opening['opening_prefix']['sha256'],
            'original ledger prefix rewritten')
    require(successor['opening_event_count'] == 707, 'successor was frozen before final attempts')
    verify_pin(successor['opening_prefix'])
    attempts = events[644:]
    require(len(attempts) == 63 and {a['commitment_id'] for a in attempts} == set(old),
            'final actual watched attempts do not cover all parents')
    require(all(a['event'] == 'attempt' and a['outcome'] == 'partial' and
                a['adjudicated_by'] == 'root' and a['sequence'] > 644 for a in attempts),
            'invalid final attempt or broad closure')
    for cid, before in old.items():
        after = next_parents[cid]
        require(after['status'] == 'partial', 'broad original parent closed: ' + cid)
        require(after['historical_theory364_complete_record'] == before,
                'full original parent omitted: ' + cid)
        for key in ('question', 'completion_test', 'original_registered_next_action'):
            require(after[key] == before[key], 'registered field changed: ' + cid + '/' + key)
        for key in ('retained_guards', 'source_ids', 'source_context_refs', 'watch_inputs', 'watch_lines'):
            require(after[key][:len(before[key])] == before[key],
                    'inherited guard/source/watch prefix changed: ' + cid + '/' + key)
        require(after['current_parent_remaining_operand'] and after['root_theory365_next_action'],
                'no live remaining operand: ' + cid)
    oldfac, oldatt, oldop, oldcand = facets(opening)
    newfac, newatt, newop, newcand = facets(successor)
    require(len(oldfac) == 118 and sum(map(len, oldfac.values())) == 256, 'old facet inventory differs')
    for fid, records in oldfac.items():
        require(records <= newfac[fid], 'old full facet variant removed: ' + fid)
    require(oldatt <= newatt and oldop <= newop, 'inherited facet attachment removed')
    require(oldcand.keys() == newcand.keys(), 'candidate packet IDs changed')
    for fid, records in oldcand.items():
        require(records <= newcand[fid], 'literal pending candidate packet removed: ' + fid)
    for key in ('new_discoveries_from_theory364', 'new_discoveries_from_theory363',
                'new_discoveries_from_theory362'):
        require(successor[key] == opening[key], 'historical first variants/aliases changed: ' + key)
    for key in ('current_cp_remaining_operands', 'current_prym_remaining_operands'):
        require(successor[key].keys() == opening[key].keys() and all(successor[key].values()),
                'literal CP/P test remaining operand omitted')
    require(len(successor['current_projector_action_remaining_operands']) == 5,
            'one of five projector actions omitted')
    book = read(BOOK)
    require(len(book['facets']) == len(book['full_first_registered_variants']) == 30,
            'first/root discovery variants incomplete')
    first = {f['facet_id']: f for f in book['full_first_registered_variants']}
    reviewed = {f['facet_id']: f for f in book['facets']}
    require(set(first) == set(reviewed), 'first/root discovery IDs differ')
    first_ledger = {}
    for event in events[635:644]:
        for facet in event.get('persistent_candidate_extensions', []):
            first_ledger.setdefault(facet['facet_id'], facet)
    require(first_ledger == first, 'not the full first ledger registration variants')
    for fid in first:
        for facet in (first[fid], reviewed[fid]):
            require(digest(facet) in newfac[fid], 'first/root full discovery facet omitted: ' + fid)
            require(all((cid, fid) in newatt for cid in facet['parents']),
                    'new facet original parent attachment omitted: ' + fid)
        require(set(first[fid]['guards']) <= set(reviewed[fid]['guards']),
                'first registration guards weakened: ' + fid)
        require(reviewed[fid]['status'] in ('partial', 'pending'), 'new broad question closed: ' + fid)
        require(not reviewed[fid]['native_producer_inferred'], 'source/question implies native producer')
        require(successor['current_remaining_operands_from_theory365'][fid] ==
                reviewed[fid]['remaining_operands'], 'new facet live operand map changed: ' + fid)
        for cid in reviewed[fid]['parents']:
            require(all(operand in next_parents[cid]['root_theory365_next_action']
                        for operand in reviewed[fid]['remaining_operands']),
                    'new attached facet action lost from parent live action: ' + cid + '/' + fid)
    adjudication = read(ADJUDICATION)
    adj = {r['commitment_id']: r for r in adjudication['rows']}
    require(set(adj) == set(old) and not adjudication['full_parent_closures'], 'root parent coverage differs')
    role_counts = Counter()
    root_only = []
    for cid, row in adj.items():
        require(row['question'] == old[cid]['question'] and
                row['completion_test'] == old[cid]['completion_test'] and
                row['original_registered_next_action'] == old[cid]['original_registered_next_action'],
                'root full registered question/test/action mismatch: ' + cid)
        require(not row['full_parent_closed'] and row['status'] == 'partial', 'root broad parent closure')
        original_context(row['full_opening_record'], old)
        require(row['source_mechanisms'] and row['receiver_local_adjudication'] and row['next_action'],
                'missing substantive source/guard/root pass: ' + cid)
        verify_pin(row['prospective_search'])
        for proof in row['proofs']:
            verify_pin(proof)
        if not row['full_substantive_advisory_passes']:
            root_only.append(cid)
        for advisory in row['full_substantive_advisory_passes']:
            role_counts[advisory['role']] += 1
            verify_pin(advisory['record'])
            if 'pass_record' in advisory:
                require(advisory['pass_record']['commitment_id'] == cid, 'advisory parent misattached')
    portfolio = read(PORTFOLIO)
    prospective = read(PROSPECTIVE)
    planned = {r['request_id']: r for r in portfolio['requests']}
    prior = {r['request_id']: r for r in prospective['requests']}
    require(len(planned) == len(prior) == 168 and planned.keys() == prior.keys(),
            'actual prospective request coverage differs')
    for rid, plan in planned.items():
        row = prior[rid]
        verify_pin(row['raw']); verify_pin(row['query_receipt'])
        trace = read(row['raw']['path'])
        require(trace['actual_query'] is not None and trace['status'] == 'PASS',
                'prospective branch not actual returned source query: ' + rid)
        require(row['query'] == plan['query'] and row['frozen_proposal_sha256'] == digest(plan),
                'prospective request changed after freeze: ' + rid)
        require(not row['full_question_closed'] and row['native_checker_calls'] == 0,
                'search acquired mathematical authority')
    current = read(CURRENT)
    freeze = read('campaign-code/theory365/postchange/freeze.json')
    verify_pin(current['freeze'])
    watched = {r['id']: r for r in current['requests']}
    frozen = {r['id']: r for r in freeze['requests']}
    cards = read('theory365-external-sourcecards-v1.json')['cards']
    external = {c['paper_id'] for c in cards}
    expected = set(planned) | {'new-facet.' + fid for fid in reviewed} | {'external.' + pid for pid in external}
    require(watched.keys() == frozen.keys() == expected and len(watched) == 205,
            '205 actual current inherited/new/external branches not fully covered')
    counts = Counter()
    for rid, row in watched.items():
        verify_pin(row['raw'])
        trace = read(row['raw']['path'])
        request = trace['request']
        require(request == frozen[rid], 'actual current request differs from freeze: ' + rid)
        require(trace['source_query_branch_captured'] is True and row['source_query_branch_captured'] is True,
                'uncaptured current source branch: ' + rid)
        require(trace['execution_origin'] == 'fresh-root-current-query', 'current branch borrowed/replayed')
        result, error = trace['result'], trace['error']
        require((result is None) != (error is None), 'ambiguous returned/error current branch: ' + rid)
        if result is None:
            require(row['status'] == 'bounded-literal-intent-rejection' and
                    error['type'] == 'ValueError' and error['reason'] in
                    ('declared-intent-not-visible', 'conflicting-declared-intent'),
                    'unguarded current failure: ' + rid)
            require('bounded' in error['authority'].lower() and 'no-path theorem' in error['authority'],
                    'intent rejection lacks explicit bounded nonclaim')
        else:
            require(row['status'] == 'returned-full-portfolio' and
                    result['current_root_adjudication'] == ADJUDICATION and
                    result['literature_candidates']['native_checker_calls'] == 0,
                    'returned branch uses wrong current review or executes native checker')
            if row['kind'] == 'external-source':
                require(len(result['reviewed_external_source_candidates']['portfolio']) ==
                        sum(c['paper_id'] == row['query'] for c in cards), 'external source cards lost')
        if row['kind'] == 'parent':
            cid = rid[len('parent.'):]
            require(row['query'] == old[cid]['question'] and row['exact_context_verified'] == 1,
                    'actual watch does not use exact original full question: ' + cid)
            direct = trace['exact_context']
            require(len(direct['rows']) == 1 and direct['rows'][0]['commitment_id'] == cid,
                    'exact original current context missing: ' + cid)
            original_context(direct['rows'][0]['full_opening_record'], old)
        counts[row['status']] += 1
        authority_zero(trace)
    for value in (successor, book, adjudication, current, prospective):
        authority_zero(value)
    # Historical mathematical records/deltas are immutable. Runtime pointers
    # and maintained manuals may change, with their old campaign pins preserved.
    changed = subprocess.check_output(['git', 'diff', '--name-status', BASELINE, '--'],
                                      cwd=ROOT, text=True).splitlines()
    forbidden = []
    for line in changed:
        status, path = line.split('\t', 1)
        if status != 'A' and (path.startswith(('atlas-deltas/', 'evidence/', 'coordinates/')) or
                              path.startswith('work-') or path.startswith('theory364-') or
                              path in ('planning/after-theory364/scope-v1.json',
                                       'theory364.md')):
            forbidden.append(line)
    require(not forbidden, 'historical mathematical evidence changed: ' + str(forbidden))
    source = read('theory365-source-context-manifest-v1.json')
    verify_pin(source['parent_manifest'])
    require(source['mirrors_read_only'] and source['source_paper_theorems_are_not_receiver_maps'],
            'source authority/ownership guard lost')
    return dict(schema='Theory365IndependentFinalContinuity-v1', status='PASS',
                created_utc=datetime.now(timezone.utc).isoformat(), automatic_promotions=0,
                authority='Independent record/source-guard/order review; root mathematical admission remains separate',
                original_parent_questions=63, broad_parent_closures=0, old_facet_ids=len(oldfac),
                old_full_facet_variants=sum(map(len, oldfac.values())),
                old_parent_facet_incidences=len(oldatt), old_operative_parent_facet_incidences=len(oldop),
                successor_facet_ids=len(newfac), successor_full_facet_variants=sum(map(len, newfac.values())),
                original_candidate_packets=len(oldcand), first_registered_new_facets=30,
                root_reviewed_new_facets=30, prospective_actual_branches=168,
                current_actual_branches=len(watched), current_branch_counts=dict(counts),
                exact_original_current_contexts=63, external_paper_ids=len(external),
                fresh_author_parent_passes=dict(role_counts), root_orthogonal_parent_ids=root_only,
                opening_ledger_events=635, closing_ledger_events=707, historical_evidence_changes=forbidden,
                verified_pins=len(CHECKED_PINS), source_backend_instances=0, corpus_contents_reinterpreted=0,
                mathematical_replays=0, native_checker_calls=0,
                limits=['Source statements remain source-scoped until receiver-local reconstruction.',
                        'Saved search results and bounded intent rejection are not proofs or no-path theorems.',
                        'All original broad questions and newly accepted broader facets remain pending.'],
                pins=[pin(p) for p in (OPENING, SUCCESSOR, ADJUDICATION, BOOK, CURRENT, LEDGER,
                                      'theory365-source-context-manifest-v1.json')])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='final-continuity-receipt-v1.json')
    args = parser.parse_args()
    destination = OWN / args.output
    require(destination.parent.resolve() == OWN.resolve(), 'output must stay inside owned continuity directory')
    require(not destination.exists(), 'append-only output already exists')
    try:
        result = run()
    except Exception as exc:
        result = dict(schema='Theory365IndependentFinalContinuity-v1', status='FAIL',
                      exception_type=type(exc).__name__, failure=str(exc), automatic_promotions=0,
                      created_utc=datetime.now(timezone.utc).isoformat(), verified_pins=len(CHECKED_PINS))
        destination.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
        raise
    destination.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'original_parent_questions',
          'old_facet_ids', 'old_full_facet_variants', 'successor_facet_ids',
          'successor_full_facet_variants', 'current_branch_counts', 'verified_pins')}, sort_keys=True))


if __name__ == '__main__':
    main()
