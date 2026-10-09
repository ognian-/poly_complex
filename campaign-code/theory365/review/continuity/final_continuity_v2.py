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
import re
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
    final_attempts = {a['commitment_id']: a for a in attempts}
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
        for key in ('retained_facets', 'retained_guards', 'dependencies', 'source_ids',
                    'source_context_refs', 'watch_inputs', 'watch_lines', 'accepted_source_facets',
                    'accepted_actual_math_facets', 'accepted_cross_facets'):
            require(after[key][:len(before[key])] == before[key],
                    'inherited guard/source/watch prefix changed: ' + cid + '/' + key)
        require(after['current_parent_remaining_operand'] and after['root_theory365_next_action'],
                'no live remaining operand: ' + cid)
    readable_successor = (ROOT / 'next-campaign-after-theory365.md').read_text()
    for cid, parent in next_parents.items():
        require(cid in readable_successor and parent['question'] in readable_successor and
                parent['root_theory365_next_action'] in readable_successor,
                'readable successor omits full parent question/live action: ' + cid)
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
    attached_parents = {cid for facet in reviewed.values() for cid in facet['parents']}
    for cid in set(old) - attached_parents:
        require(old[cid]['current_parent_remaining_operand'] in
                next_parents[cid]['root_theory365_next_action'],
                'untouched operative parent operand routed to older unrelated action: ' + cid)
    require('actual original affine Fermat metric/volume/source-cube response map' in
            next_parents['t356-source-cube-prior']['root_theory365_next_action'],
            'cube-prior live receiver-action correction absent')
    route_path = 'campaign-code/theory365/root/final/pending-cross-line-routes-v1.json'
    route_record = read(route_path)
    routes = route_record['routes']
    require(len(routes) == 2 and route_record['automatic_promotions'] == 0,
            'pending cross-line route set changed')
    retained_routes = successor['retained_pending_cross_line_routes_from_theory365']
    verify_pin(retained_routes['record'])
    require(retained_routes['routes'] == routes, 'full pending cross-line routes omitted')
    for route in routes:
        require(set(route['existing_facets']) <= set(reviewed) and route['guards'] and
                route['status'] == 'pending actual construction/adjudication on successor pass',
                'cross-line route became a new admitted construction or lost guards')
        for producer in route['producer_inputs']:
            require((ROOT / producer).exists(), 'route producer input absent')
        for cid in route['parents']:
            require(route in next_parents[cid]['retained_pending_cross_line_routes'] and
                    route in final_attempts[cid]['retained_pending_cross_line_routes'],
                    'pending route omitted from parent/successor attempt: ' + cid)
            require(route['first_test'] in next_parents[cid]['root_theory365_next_action'] and
                    route['first_test'] in final_attempts[cid]['next_action'],
                    'pending route first test is unscheduled: ' + cid)
            require(any(ref.get('path') == route_path for ref in final_attempts[cid]['evidence']),
                    'pending route provenance not pinned in final attempt')
            watched_route_inputs = {route_path, *route['producer_inputs']}
            require(watched_route_inputs <= set(next_parents[cid]['watch_inputs']) and
                    watched_route_inputs <= set(final_attempts[cid]['watch_inputs']) and
                    watched_route_inputs <= set(final_attempts[cid]['revisit_triggers']),
                    'pending route producer/watch scheduling link omitted: ' + cid)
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
                pass_row = advisory['pass_record']
                require(pass_row.get('commitment_id', pass_row.get('parent')) == cid,
                        'advisory parent misattached')
                require(pass_row['question'] == old[cid]['question'],
                        'advisory changed original parent question')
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
        require(trace['frozen_proposal'] == plan and trace['full_context'] == plan['full_context'],
                'actual prospective context/proposal differs from frozen request: ' + rid)
        require(not row['full_question_closed'] and row['native_checker_calls'] == 0,
                'search acquired mathematical authority')
    current = read(CURRENT)
    freeze = read('campaign-code/theory365/postchange/freeze.json')
    verify_pin(current['freeze'])
    require(current['status'] == 'PASS' and current['request_count'] ==
            current['fresh_root_query_calls'] == 205 and current['uncaptured_branches'] == 0 and
            current['consumed_actual_independent_queries'] == 0,
            'current watch receipt does not record all fresh actual branches')
    require(freeze['native_checker_budget'] == 0 and freeze['first_origin_claimed'] is False,
            'current watched pass recast as constructor discovery')
    watched = {r['id']: r for r in current['requests']}
    frozen = {r['id']: r for r in freeze['requests']}
    cards = read('theory365-external-sourcecards-v1.json')['cards']
    external = {c['paper_id'] for c in cards}
    expected = set(planned) | {'new-facet.' + fid for fid in reviewed} | {'external.' + pid for pid in external}
    require(watched.keys() == frozen.keys() == expected and len(watched) == 205,
            '205 actual current inherited/new/external branches not fully covered')
    require([row['id'] for row in current['requests']] ==
            [row['id'] for row in freeze['requests']], 'current execution order differs from freeze')
    counts = Counter()
    for rid, row in watched.items():
        verify_pin(row['raw'])
        trace = read(row['raw']['path'])
        request = trace['request']
        require(request == frozen[rid], 'actual current request differs from freeze: ' + rid)
        if rid in planned:
            plan = planned[rid]
            require(request['kind'] == plan['kind'] and request['parents'] == plan['target_parent_ids'] and
                    request['full_context'] == plan['full_context'],
                    'inherited watched receiver/full context changed: ' + rid)
            if request['kind'] != 'parent':
                require(request['query'] == plan['query'], 'inherited facet/test/action watch query changed')
        elif request['kind'] == 'new-facet':
            facet = reviewed[rid[len('new-facet.'):]]
            require(request['query'] == facet['watch_query'] and request['parents'] == facet['parents'],
                    'new facet watched operand/receiver changed')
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
        historical_theory = re.match(r'theory(\d+)(?:[-.]|$)', path)
        historical_client = re.match(r'benchmark-clients/.*-v(\d+)\.json$', path)
        if status != 'A' and (path.startswith(('atlas-deltas/', 'evidence/', 'coordinates/')) or
                              path.startswith('work-') or path.startswith('theory364-') or
                              (historical_theory and int(historical_theory.group(1)) < 365) or
                              (historical_client and int(historical_client.group(1)) < 32) or
                              path in ('planning/after-theory364/scope-v1.json',
                                       'theory364.md')):
            forbidden.append(line)
    require(not forbidden, 'historical mathematical evidence changed: ' + str(forbidden))
    source = read('theory365-source-context-manifest-v1.json')
    verify_pin(source['parent_manifest'])
    require(source['mirrors_read_only'] and source['source_paper_theorems_are_not_receiver_maps'],
            'source authority/ownership guard lost')
    line_spans, byte_spans = [], []
    for row in source['new_sources']:
        for ref in walk(row):
            if 'path' in ref and 'sha256' in ref:
                verify_pin(ref)
            for key in ('source_theorem_imported', 'full_source_theorem_verified'):
                if key in ref:
                    require(ref[key] is False, 'source-scoped intake promoted full theorem')
        if 'source' in row:
            for excerpt in row['excerpts']:
                line_spans.append((row['source']['path'], excerpt['path'],
                                   excerpt['source_start_line'], excerpt['source_end_line']))
        if 'full_source' in row:
            excerpt = row['span']
            line_spans.append((row['full_source']['path'], excerpt['passage']['path'],
                               excerpt['start_line'], excerpt['end_line']))
        if 'primary' in row and 'excerpt' in row:
            line_spans.append((row['primary']['path'], row['excerpt']['path'],
                               row['start_line'], row['end_line']))
        if 'selected_anchor' in row:
            byte_spans.append(row['selected_anchor'])
    for primary, excerpt, start, end in line_spans:
        original = (ROOT / primary).read_bytes().splitlines(keepends=True)
        require(b''.join(original[start - 1:end]) == (ROOT / excerpt).read_bytes(),
                'source snapshot differs from literal selected original lines: ' + excerpt)
    for anchor in byte_spans:
        original = (ROOT / anchor['path']).read_bytes()
        require(sha256(original[anchor['byte_start']:anchor['byte_end_exclusive']]).hexdigest() ==
                anchor['span_sha256'], 'selected source byte anchor changed')
    publication = read('theory365-publication.json')
    specification = read('theory365-publication-spec.json')
    verify_pin(publication['specification']); verify_pin(publication['publisher'])
    require(len(specification['works']) == publication['work_addresses'] == 30,
            'fine-grain work recovery addresses incomplete')
    for index in range(30):
        address = specification['first_work'] + index
        work = ROOT / ('work-' + str(address) + '.md')
        require(work.exists() and work.stat().st_size > 0, 'missing work recovery address')
        evidence = read('evidence/Theory365-work-' + str(address) + '-v1.json')
        require(evidence['work'] == address and evidence['automatic_promotions'] == 0,
                'work evidence identity mismatch')
        verify_pin(evidence['source']); verify_pin(evidence['main_review'])
    atlas = read(publication['current']['atlas'])
    verify_pin(dict(path=atlas['parent_manifest'], sha256=atlas['parent_manifest_sha256']))
    for name, ref in atlas['deltas'].items():
        verify_pin(dict(path=ref['path'], sha256=ref['file_sha256']))
        rows = [json.loads(line) for line in (ROOT / ref['path']).read_bytes().splitlines()]
        require(len(rows) == ref['record_count'] == atlas['collections'][name]['delta_length'],
                'typed append-only atlas delta count mismatch')
        require(atlas['collections'][name]['target_length'] ==
                atlas['collections'][name]['parent_length'] + len(rows), 'atlas parent count rewritten')
        authority_zero(rows)
    grammar = read(publication['current']['grammar'])
    verify_pin(dict(path=grammar['parent_manifest'], sha256=grammar['parent_manifest_sha256']))
    verify_pin(dict(path=grammar['delta_path'], sha256=grammar['delta_sha256']))
    require(grammar['target_length'] == grammar['parent_length'] + grammar['delta_length'] and
            len((ROOT / grammar['delta_path']).read_bytes().splitlines()) == grammar['delta_length'],
            'typed append-only grammar delta count mismatch')
    return dict(schema='Theory365IndependentFinalContinuity-v2', status='PASS',
                created_utc=datetime.now(timezone.utc).isoformat(), automatic_promotions=0,
                authority='Independent record/source-guard/order review; root mathematical admission remains separate',
                original_parent_questions=63, broad_parent_closures=0, old_facet_ids=len(oldfac),
                readable_successor_full_questions_and_actions=63,
                old_full_facet_variants=sum(map(len, oldfac.values())),
                old_parent_facet_incidences=len(oldatt), old_operative_parent_facet_incidences=len(oldop),
                successor_facet_ids=len(newfac), successor_full_facet_variants=sum(map(len, newfac.values())),
                original_candidate_packets=len(oldcand), first_registered_new_facets=30,
                root_reviewed_new_facets=30, prospective_actual_branches=168,
                retained_pending_cross_line_routes=len(routes),
                current_actual_branches=len(watched), current_branch_counts=dict(counts),
                exact_original_current_contexts=63, external_paper_ids=len(external),
                fresh_author_parent_passes=dict(role_counts), root_orthogonal_parent_ids=root_only,
                new_source_entries_hashed=len(source['new_sources']), fine_grain_work_records_checked=30,
                exact_primary_line_spans=len(line_spans), exact_primary_byte_spans=len(byte_spans),
                atlas_delta_records=sum(r['record_count'] for r in atlas['deltas'].values()),
                grammar_delta_records=grammar['delta_length'],
                opening_ledger_events=635, closing_ledger_events=707, historical_evidence_changes=forbidden,
                verified_pins=len(CHECKED_PINS), source_backend_instances=0, corpus_contents_reinterpreted=0,
                mathematical_replays=0, native_checker_calls=0,
                limits=['Source statements remain source-scoped until receiver-local reconstruction.',
                        'Saved search results and bounded intent rejection are not proofs or no-path theorems.',
                        'All original broad questions and newly accepted broader facets remain pending.'],
                pins=[pin(p) for p in (OPENING, SUCCESSOR, ADJUDICATION, BOOK, CURRENT, LEDGER,
                                      route_path,
                                      'next-campaign-after-theory365.md',
                                      'theory365-source-context-manifest-v1.json',
                                      str(Path(__file__).relative_to(ROOT)))])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='final-continuity-receipt-v2.json')
    args = parser.parse_args()
    destination = OWN / args.output
    require(destination.parent.resolve() == OWN.resolve(), 'output must stay inside owned continuity directory')
    require(not destination.exists(), 'append-only output already exists')
    try:
        result = run()
    except Exception as exc:
        result = dict(schema='Theory365IndependentFinalContinuity-v2', status='FAIL',
                      exception_type=type(exc).__name__, failure=str(exc), automatic_promotions=0,
                      created_utc=datetime.now(timezone.utc).isoformat(), verified_pins=len(CHECKED_PINS),
                      script=pin(str(Path(__file__).relative_to(ROOT))))
        destination.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
        raise
    destination.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'original_parent_questions',
          'old_facet_ids', 'old_full_facet_variants', 'successor_facet_ids',
          'successor_full_facet_variants', 'current_branch_counts', 'verified_pins')}, sort_keys=True))


if __name__ == '__main__':
    main()
