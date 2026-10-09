"""Independent complete Theory363 continuity and artifact readback.

This audit never constructs mathematics or mutates authoritative campaign data.
Prepare checks the sealed prospective packet and the prospective root script.
Final additionally requires the actual post-change receipts and successor scope.
Only the two record-consistency commands run, once actual closure is warranted.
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
OPEN = 'campaign-code/theory363/execution-scope-v1.json'
SUCCESSOR = 'planning/after-theory363/scope-v1.json'
CONTEXT = 'campaign-code/theory363/discovery-prep/complete-contexts-v2.json.gz'
BOOK = 'theory363-discovery-candidates-v7.json'
ROLLING = ('last_attempt_evidence', 'last_root_result',
           'current_source_context_manifest', 'final_root_adjudication',
           'historical_opening_scope', 'local_debt_transition_note')
UNIONS = ('retained_guards', 'source_ids', 'watch_inputs', 'watch_lines',
          'accepted_cross_facets', 'local_evidence', 'integrated_local_advances',
          'current_facet_receiver_interpretations')
PROSPECTIVE_KINDS = dict(parent=63, facet=41, candidate=6,
                        **{'cp-test': 9, 'prym-test': 9, 'cp-action': 5})
ACTUAL_KINDS = dict(PROSPECTIVE_KINDS, **{'new-facet': 13, 'external-source': 2})
checked_refs = set()
historical_reference_archives = {}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=False, allow_nan=False).encode()


def read(path):
    p = ROOT / path
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == '.gz' else raw)


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def check_ref(ref, default_commit=None):
    commit = ref.get('commit', default_commit)
    key = (ref['path'], ref['sha256'], commit, ref.get('bytes'),
           ref.get('start_line'), ref.get('end_line'), ref.get('uncompressed_sha256'))
    if key in checked_refs:
        return
    if commit and not Path(ref['path']).is_absolute() and not ref['path'].startswith('../'):
        raw = subprocess.check_output(['git', 'show', commit + ':' + ref['path']], cwd=ROOT)
    else:
        raw = (ROOT / ref['path']).read_bytes()
    if 'start_line' in ref and 'end_line' in ref:
        assert 1 <= ref['start_line'] <= ref['end_line'] <= len(raw.splitlines()), ('invalid-source-anchor-range', ref['path'])
    # Corpus mechanism cards pin a whole primary and label a passage. Author
    # excerpt receipts pin the selected bytes. The exact digest decides which
    # declared evidence object is being read; either boundary is kept intact.
    if sha256(raw).hexdigest() != ref['sha256'] and 'start_line' in ref and 'end_line' in ref:
        raw = b''.join(raw.splitlines(keepends=True)[ref['start_line']-1:ref['end_line']])
    assert sha256(raw).hexdigest() == ref['sha256'], ('changed-reference', ref['path'])
    if 'bytes' in ref:
        assert len(raw) == ref['bytes'], ('wrong-reference-size', ref['path'])
    if 'uncompressed_sha256' in ref:
        plain = gzip.decompress(raw)
        assert sha256(plain).hexdigest() == ref['uncompressed_sha256']
        assert len(plain) == ref['uncompressed_bytes']
    checked_refs.add(key)


def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def leaf_counts(value):
    if isinstance(value, dict):
        return sum((leaf_counts(x) for x in value.values()), Counter())
    if isinstance(value, list):
        return sum((leaf_counts(x) for x in value), Counter())
    return Counter({canonical(value): 1})


def refs(value):
    return {canonical(v) for v in walk(value) if 'path' in v and 'sha256' in v}


def check_tree_refs(value, allow_qualified_history=False):
    local_archives = {}
    for parent in walk(value):
        historical = parent.get('historical_proposed_ref')
        archive = parent.get('physical_frozen_draft')
        if isinstance(historical, dict) and isinstance(archive, dict):
            assert historical['sha256'] == archive['sha256']
            check_ref(archive)
            key = (historical['path'], historical['sha256'])
            local_archives[key] = archive
            historical_reference_archives[key] = dict(original_ref=historical, exact_archived_bytes=archive)
    for v in walk(value):
        if 'path' in v and 'sha256' in v:
            archive = local_archives.get((v['path'], v['sha256']))
            if (archive is None
                    and v['path'] == 'apoly/theory363_live_search_current_v2.py'
                    and v['sha256'] == '492f01b48b7d3e2b1d79b36badf14b6143f7ee78bee5993ddb02103611d74140'):
                qualification_path = 'campaign-code/theory363/review/runtime/correction-review-v2.json'
                qualification = read(qualification_path)
                assert canonical(v) in refs(qualification)
                archive = pin('campaign-code/theory363/review/continuity/historical-unactivated-backend-v2.py')
                assert archive['sha256'] == v['sha256'] and archive['bytes'] == v['bytes']
                historical_reference_archives[(v['path'], v['sha256'])] = dict(
                    original_ref=v, exact_archived_bytes=archive,
                    explicit_independent_preactivation_review=pin(qualification_path),
                    reconstruction='Activated v2 bytes with only EXTENSION_SHA reset to PENDING; exact old digest and byte length verified',
                    historical_authority='Reviewed unactivated backend; actual live backend pins remain strict')
            if (archive is None and allow_qualified_history
                    and v['path'] == 'campaign-code/theory361/corpus/receiver-probes-proof.md'
                    and v['sha256'] == 'eba8fe160e800da9138e963820d654d6dba87aac3759d7cf53d0bb285a23e4d6'):
                qualification_path = 'theory361-candidate-evidence-refinement.json'
                qualification = read(qualification_path)
                assert qualification['original_candidate_digest'] == v['sha256']
                assert qualification['root_adjudication_uses_final_only'] is True
                archive = pin(qualification['exact_original_bytes_archived_at'])
                assert archive['sha256'] == v['sha256'] and archive['bytes'] == v['bytes']
                historical_reference_archives[(v['path'], v['sha256'])] = dict(
                    original_ref=v, exact_archived_bytes=archive,
                    explicit_root_qualification=pin(qualification_path),
                    historical_authority=qualification['candidate_observation_status'])
                check_ref(pin(qualification_path))
            check_ref(archive if archive is not None else v)


def zero_auto(value):
    for v in walk(value):
        if 'automatic_promotions' in v:
            assert type(v['automatic_promotions']) is int and v['automatic_promotions'] == 0


def pointer(value, path):
    for token in path.strip('/').split('/'):
        token = token.replace('~1', '/').replace('~0', '~')
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def facets(questions):
    variants = defaultdict(set)
    incidences, current, candidates = set(), set(), defaultdict(set)
    for q in questions:
        cid = q['commitment_id']
        for v in walk(q):
            if 'facet_id' in v:
                variants[v['facet_id']].add(canonical(v))
                incidences.add((cid, v['facet_id']))
        latest = {v['facet_id']: v for v in q.get('current_facet_receiver_interpretations', [])}
        current.update((cid, fid) for fid in latest)
        for v in q.get('pending_candidate_extensions', []):
            candidates[v['facet_id']].add((cid, canonical(v)))
    summary = dict(historical_facet_ids=len(variants),
                   full_facet_object_variants=sum(map(len, variants.values())),
                   parent_facet_incidences=len(incidences),
                   current_facet_ids=len({fid for _, fid in current}),
                   current_parent_facet_incidences=len(current),
                   pending_extension_ids=len(candidates))
    return summary, variants, incidences, current, candidates


def output(name, value):
    path = OWN / name
    assert not path.exists(), ('refuse-overwrite-frozen-review', name)
    path.write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')


def base_checks():
    opening = read(OPEN)
    predecessor = read('planning/after-theory362/scope-v1.json')
    baseline = read('theory363-baseline.json')
    assert baseline['repository_commit'] == '6169c6a6c5d32dce138f755206003d4490d5f655'
    assert baseline['clean_tree_observed'] is True and baseline['git_status_porcelain'] == ''
    for ref in walk(baseline):
        if 'path' in ref and 'sha256' in ref:
            check_ref(ref, baseline['repository_commit'])
    for k, v in predecessor.items():
        if k not in ('scope_id', 'execution_status'):
            assert opening[k] == v, ('opening-does-not-carry-complete-predecessor', k)
    parents = {q['commitment_id']: q for q in opening['questions']}
    assert len(parents) == 63 and len(opening['questions']) == 63
    assert set(parents) == set(opening['carried_commitment_ids']) == set(opening['must_attempt_commitment_ids'])
    summary, variants, incidences, current, candidates = facets(opening['questions'])
    assert summary == dict(historical_facet_ids=83, full_facet_object_variants=127,
                           parent_facet_incidences=508, current_facet_ids=41,
                           current_parent_facet_incidences=191, pending_extension_ids=6)
    contexts = read(CONTEXT)
    assert contexts['full_original_parent_records'] == parents
    assert contexts['full_authoritative_scope'] == opening
    assert set(contexts['all_historical_and_current_facet_records']) == set(variants)
    for fid, record in contexts['all_historical_and_current_facet_records'].items():
        assert {canonical(v['full_record']) for v in record['record_variants']} == variants[fid]
        for variant in record['record_variants']:
            assert sha256(canonical(variant['full_record'])).hexdigest() == variant['canonical_sha256']
        assert {(v['commitment_id'], fid) for v in record['parent_occurrences']} == {(cid, f) for cid, f in incidences if f == fid}
    for fid, record in contexts['full_current_facet_records'].items():
        assert {(cid, fid) for cid in record['parents']} == {(cid, f) for cid, f in current if f == fid}
        for row in record['full_receiver_interpretations']:
            old = parents[row['commitment_id']]
            latest = {v['facet_id']: v for v in old['current_facet_receiver_interpretations']}
            assert row['full_interpretation'] == latest[fid]
    packets = contexts['full_pending_candidate_extensions']
    assert set(packets) == set(candidates)
    primary, guards = set(), set()
    for fid, record in packets.items():
        assert {canonical(v['full_record']) for v in record['full_packet_variants']} == {v for _, v in candidates[fid]}
        assert set(record['receiver_parent_occurrences']) == {cid for cid, _ in candidates[fid]}
        declared = set(record['full_packet_variants'][0]['full_record']['parents'])
        occurrences = set(record['receiver_parent_occurrences'])
        assert declared <= occurrences
        primary.update((cid, fid) for cid in declared)
        guards.update((cid, fid) for cid in occurrences - declared)
    assert len(primary) == 62 and len(guards) == 2
    assert guards == {('hodge-cubic329-target-membership', 't361-cm-rational-projector-successor'),
                      ('compiler-global-retained-choice', 't361-cm-rational-projector-successor')}
    assert set(contexts['full_literal_cp_tests_by_id']) == {'CP' + str(i) for i in range(1, 10)}
    assert set(contexts['full_literal_prym_tests_by_id']) == {'P' + str(i) for i in range(1, 10)}
    assert len(contexts['full_literal_projector_actions']) == 5
    projector = packets['t361-cm-rational-projector-successor']
    for v in projector['full_packet_variants']:
        assert v['full_record']['next_actions'] == contexts['full_literal_projector_actions']
        assert {t['id'].split('-', 1)[0]: t for t in v['full_record']['advisory_literal_tests']} == contexts['full_literal_cp_tests_by_id']

    seal = read('campaign-code/theory363/discovery-prep/sealed-v3/execution-coverage-v1.json')
    assert seal['status'] == 'PASS' and seal['full_parent_closures'] == 0
    assert seal['checks']['current_postpublication_pass_claimed'] is False
    check_tree_refs(seal)
    portfolio = read('campaign-code/theory363/discovery-prep/prospective-portfolio-v3.json')
    receipts = read('campaign-code/theory363/discovery-prep/runs/prospective-v3/receipt.json')
    feedback = read('campaign-code/theory363/discovery-prep/sealed-v3/question-proposal-probe-feedback-v1.json.gz')
    assert receipts['status'] == 'PASS' and receipts['request_count'] == 133
    assert receipts['native_checker_calls'] == 0 and receipts['pending_request_ids'] == []
    assert Counter(q['kind'] for q in portfolio['requests']) == Counter(PROSPECTIVE_KINDS)
    assert len({q['request_id'] for q in portfolio['requests']}) == len({q['query'] for q in portfolio['requests']}) == 133
    by = {q['request_id']: q for q in portfolio['requests']}
    fby = {q['request_id']: q for q in feedback['rows']}
    for receipt in receipts['requests']:
        proposal = by[receipt['request_id']]
        assert receipt['frozen_proposal_sha256'] == sha256(canonical(proposal)).hexdigest()
        assert receipt['kind'] == proposal['kind'] and receipt['query'] == proposal['query']
        assert receipt['parents'] == proposal['target_parent_ids']
        check_ref(proposal['full_context']['manifest'])
        assert sha256(canonical(pointer(contexts, proposal['full_context']['json_pointer']))).hexdigest() == proposal['full_context']['record_canonical_sha256']
        assert sha256(canonical(proposal['current_remaining_operand'])).hexdigest() == proposal['current_operand_canonical_sha256']
        check_ref(receipt['raw']); check_ref(receipt['query_receipt'])
        raw = read(receipt['raw']['path'])
        assert raw['frozen_proposal'] == proposal and raw['full_context'] == proposal['full_context']
        assert raw['actual_query']['question'] == proposal['query']
        assert raw['actual_query']['literature_candidates']['native_checker_calls'] == 0
        qr = read(receipt['query_receipt']['path'])
        assert qr['status'] == 'PASS' and qr['actual_public_source_call'] is True
        assert qr['retrieval_pass_is_mathematical_success'] is False
        fr = fby[receipt['request_id']]
        assert fr['raw'] == receipt['raw'] and fr['complete_context'] == proposal['full_context']
        assert fr['current_remaining_operand'] == proposal['current_remaining_operand']
        zero_auto(raw)

    adj = read('theory363-commitment-adjudication-v1.json')
    rows = {q['commitment_id']: q for q in adj['rows']}
    qctx = read('theory363-question-context-v1.json')
    qrows = {q['commitment_id']: q for q in qctx['rows']}
    assert set(rows) == set(qrows) == set(parents) and adj['full_parent_closures'] == 0
    book = read(BOOK)
    assert len(book['facets']) == 13 and book['full_parent_closures'] == 0
    assert book['new_parent_incidences'] == sum(len(f['parents']) for f in book['facets']) == 86
    assert book['root_written_admission'] is True and book['adjudicated_by'] == 'root'
    check_ref(book['parent'])
    historical = read('theory363-discovery-candidates-v6.json')
    old_facets = {f['facet_id']: f for f in historical['facets']}
    for n in range(1, 7):
        prior = read(f'theory363-discovery-candidates-v{n}.json')
        for f in prior['facets']:
            assert old_facets[f['facet_id']] == f, ('lost-historical-discovery-variant', n, f['facet_id'])
    for f in book['facets']:
        old = old_facets[f['facet_id']]
        for k, v in old.items():
            if k in ('guards', 'parents', 'watch_inputs'):
                assert f[k][:len(v)] == v, ('lost-old-new-facet-list', f['facet_id'], k)
            elif k != 'status':
                assert f[k] == v, ('changed-old-new-facet-literal', f['facet_id'], k)
        assert f['status'] == 'partial' and f['current_local_result']
        check_tree_refs(f)
    reviewed = read('campaign-code/theory363/review/math/reviewed-proof-pins-v2.json')
    for ref in reviewed['proofs']:
        check_ref(ref)
    proof_paths = {ref['path']: ref for ref in reviewed['proofs']}
    assert book['mathematical_evidence'] == adj['mathematical_evidence']
    check_tree_refs(book)
    author_manifests = [read(p) for p in (
        'campaign-code/theory363/geometry/manifest-v1.json',
        'campaign-code/theory363/rdic-density/manifest-v2.json',
        'campaign-code/theory363/work2-fold/manifest-v1.json')]
    author_proof_refs = defaultdict(set)
    for manifest in author_manifests:
        check_tree_refs(manifest)
        for ref in walk(manifest):
            if 'path' not in ref or 'sha256' not in ref:
                continue
            path = ROOT / ref['path']
            normalized = str(path.resolve().relative_to(ROOT)) if path.resolve().is_relative_to(ROOT) else ref['path']
            if normalized in proof_paths:
                author_proof_refs[normalized].add((ref['sha256'], ref.get('bytes')))
    assert set(author_proof_refs) == set(proof_paths)
    for p, records in author_proof_refs.items():
        assert records == {(proof_paths[p]['sha256'], proof_paths[p]['bytes'])}, ('author-independent-proof-pin-mismatch', p)
    check_tree_refs(read('campaign-code/theory363/review/math/author-current-manifests-v1.json'))
    for cid, old in parents.items():
        row, context = rows[cid], qrows[cid]
        for k in ('question', 'completion_test', 'original_registered_next_action'):
            assert row[k] == context[k] == old[k], ('changed-original-field', cid, k)
        assert row['status'] == 'partial' and row['full_parent_closed'] is False
        assert row['native_producer_inferred'] is False
        assert pointer(opening, row['full_opening_record']['json_pointer']) == old
        check_tree_refs(row)
        for ref in row['proofs']:
            if ref['path'] in proof_paths:
                assert ref == proof_paths[ref['path']], ('admission-reviewed-proof-mismatch', cid, ref['path'])
            else:
                assert ref['path'] == 'theory363-main-integration.md', ('unreviewed-author-proof-admission', cid, ref['path'])
        assert row['attached_new_facets'] == [f for f in book['facets'] if cid in f['parents']]

    sources = read('theory363-source-context-manifest-v1.json')
    cards = read('theory363-external-sourcecards-v1.json')
    check_tree_refs(sources); check_tree_refs(cards)
    assert sources['mirrors_read_only'] is True and sources['source_paper_theorems_are_not_receiver_maps'] is True
    assert len(sources['new_sources']) == sources['current_selected_source_entries'] == 18
    for entry in sources['new_sources']:
        for anchor in entry.get('anchors', []):
            if not isinstance(anchor, dict) or 'excerpt_sha256' not in anchor:
                continue
            raw = (ROOT / anchor['path']).read_bytes()
            assert sha256(raw).hexdigest() == anchor['primary_sha256']
            part = b''.join(raw.splitlines(keepends=True)[anchor['start_line']-1:anchor['end_line']])
            assert sha256(part).hexdigest() == anchor['excerpt_sha256'] and len(part) == anchor['excerpt_bytes']
    prior_cards = read('theory362-external-sourcecards-v1.json')
    assert cards['cards'][:len(prior_cards['cards'])] == prior_cards['cards']
    assert len(cards['cards']) == cards['card_count'] == 7 and cards['new_native_rules'] == 0
    assert cards['mirrored_corpus_counts_changed'] is False
    assert all(c['input_sort'] == 'SourceCard' and c['executable'] is False for c in cards['cards'])
    publication = read('theory363-publication.json')
    spec = read('theory363-publication-spec.json')
    check_tree_refs(publication); check_tree_refs(spec)
    assert len(spec['components']) == 76 and len(spec['schemas']) == 13
    assert all(g['executor'] is None for g in spec['schemas'])
    grammar = [json.loads(x)['payload'] for x in (ROOT / 'atlas-deltas/theory363/grammar.jsonl').read_text().splitlines()]
    assert len(grammar) == 13 and all(g['executor'] is None and g['semantic_executable'] is False for g in grammar)
    assert publication['new_counts'] == dict(nodes=83, edges=146, proof_routes=76, residual_signatures=76, higher_cells=0)
    source = (ROOT / 'campaign-code/theory363/root/finish_frontier.py').read_text()
    assert 'item=deepcopy(old)' in source and 'successor=deepcopy(opening)' in source
    assert "'local_debt_transition_note')" in source
    for value in (opening, contexts, seal, portfolio, receipts, feedback, adj, book, sources, cards, publication, spec, grammar):
        zero_auto(value)
    return opening, parents, rows, book, summary, variants, incidences, current, candidates, portfolio


def final_checks(base):
    opening, parents, rows, book, summary, variants, incidences, current, candidates, portfolio = base
    successor = read(SUCCESSOR)
    newer = {q['commitment_id']: q for q in successor['questions']}
    assert set(newer) == set(parents) and len(successor['questions']) == 63
    for k in ('carried_commitment_ids', 'must_attempt_commitment_ids', 'execution_batches',
              'new_discoveries', 'source_obligations', 'required_lanes', 'coverage_rule',
              'inherited_complete_successor', 'clean_campaign_baseline',
              'current_remaining_operands_from_theory362', 'local_tests_integrated_from_theory362'):
        assert successor[k] == opening[k], ('lost-scope-field', k)
    assert successor['new_discoveries_from_theory363']['facets'] == book['facets']
    remaining = successor['current_remaining_operands_from_theory363']
    assert set(f['facet_id'] for f in book['facets']) <= set(remaining)
    assert all(isinstance(v, list) and v for v in remaining.values())
    fields = 0
    for cid, old in parents.items():
        new = newer[cid]
        assert set(old) <= set(new), ('lost-parent-keys', cid)
        for k, v in old.items():
            if k in ROLLING:
                assert new['historical_theory362_rolling_metadata'][k] == v, ('lost-rolling-history', cid, k)
            elif k == 'next_action':
                assert new['historical_theory362_next_action'] == v
            elif k in UNIONS:
                assert new[k][:len(v)] == v, ('non-lossless-parent-union', cid, k)
            else:
                assert new[k] == v, ('changed-inherited-parent-field', cid, k)
            fields += 1
        assert refs(old) <= refs(new), ('lost-parent-source-or-evidence-reference', cid)
        assert not leaf_counts(old) - leaf_counts(new), ('lost-literal-leaf-occurrence', cid)
        assert new['pending_candidate_extensions'] == old['pending_candidate_extensions'] if 'pending_candidate_extensions' in old else True
        assert new['status'] == 'partial' and new['current_parent_remaining_operand'] == new['next_action']
        attached = [f for f in book['facets'] if cid in f['parents']]
        assert new['new_facets_from_theory363'] == new['current_local_inputs_from_theory363'] == attached
        latest = {v['facet_id']: v for v in new['current_facet_receiver_interpretations']}
        old_latest = {v['facet_id']: v for v in old['current_facet_receiver_interpretations']}
        for fid, interpretation in latest.items():
            if fid in remaining:
                assert interpretation['current_remaining_operand'] == remaining[fid], ('stale-current-debt', cid, fid)
                check_ref(interpretation['request_origin']); check_ref(interpretation['actual_current_receipt'])
                assert interpretation['full_raw_facet_preserved'] is True
            else:
                assert interpretation == old_latest[fid], ('changed-untouched-facet', cid, fid)
    new_summary, new_variants, new_inc, new_current, new_candidates = facets(successor['questions'])
    assert incidences <= new_inc and current <= new_current
    assert all(v <= new_variants[f] for f, v in variants.items())
    assert candidates == new_candidates
    assert new_summary == dict(historical_facet_ids=96, full_facet_object_variants=166,
                              parent_facet_incidences=594, current_facet_ids=54,
                              current_parent_facet_incidences=277, pending_extension_ids=6)
    cp = successor['current_cp_remaining_operands']; prym = successor['current_prym_remaining_operands']
    assert set(cp) == {'CP' + str(i) for i in range(1, 10)}
    assert set(prym) == {'P' + str(i) for i in range(1, 10)}
    actions = successor['current_projector_action_remaining_operands']
    assert len(actions) == 5 and all(actions)
    assert any(token in canonical(actions[3]).decode().casefold() for token in ('divisor', 'scoped', 'powers'))
    assert any(token in canonical(actions[4]).decode().casefold() for token in ('complement', 'retained'))
    assert set(successor['pending_candidate_current_remaining_operands']) == set(candidates)
    assert len({canonical(v['missing_receiver_maps']) for v in successor['pending_candidate_current_remaining_operands'].values()}) == 6
    statuses = successor['local_tests_integrated_from_theory363']
    assert set(statuses) == set(cp) | set(prym)
    assert all('pending' in statuses[k].casefold() for k in ('CP7', 'CP8', 'CP9', 'P6', 'P8'))

    raw = (ROOT / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
    events = [json.loads(x) for x in raw.splitlines()]
    assert sha256(raw[:opening['opening_prefix']['bytes']]).hexdigest() == opening['opening_prefix']['sha256']
    frozen_prefix = read('campaign-code/theory363/review/continuity/opening-ledger-prefix-v1.json')
    assert sha256(raw[:frozen_prefix['bytes']]).hexdigest() == frozen_prefix['sha256']
    latest = max(e['sequence'] for e in events if e['event'] == 'change')
    later = [e for e in events if e['sequence'] > latest]
    assert len(later) == 63 and {e['commitment_id'] for e in later} == set(parents)
    change = events[latest-1]
    assert set(change['changes']['commitment_ids']) == set(parents)
    check_tree_refs(change)
    for e in later:
        old = parents[e['commitment_id']]
        assert e['event'] == 'attempt' and e['scope_id'] == opening['scope_id']
        assert e['question_addressed'] == old['question'] and e['completion_test_addressed'] == old['completion_test']
        assert e['outcome'] == 'partial' and e['adjudicated_by'] == 'root'
        assert e['atlas_disposition']['status'] == 'published'
        assert e['changes'] == dict(lines=[], inputs=[], commitment_ids=[])
        assert e['next_action'] == newer[e['commitment_id']]['next_action']
        check_tree_refs(e, allow_qualified_history=True)
    assert successor['opening_event_count'] == len(events)
    check_ref(successor['opening_prefix'])

    frozen = read('campaign-code/theory363/postchange/freeze.json')
    receipt = read('campaign-code/theory363/postchange/receipt.json')
    configuration = read(frozen['configuration']['path'])
    activations = [read(str(p.relative_to(ROOT))) for p in ROOT.glob('theory363-search-activation-v*.json')]
    matching = [a for a in activations if a['configuration'] == frozen['configuration']]
    assert len(matching) == 1, ('actual-postchange-activation-identity', len(matching))
    activation = matching[0]
    activation_path = next(str(p.relative_to(ROOT)) for p in ROOT.glob('theory363-search-activation-v*.json')
                           if read(str(p.relative_to(ROOT))) == activation)
    assert canonical(pin(activation_path)) in refs(change), ('latest-change-does-not-pin-actual-activation', activation_path)
    for historical_activation in activations:
        check_tree_refs(historical_activation)
    failure = read('campaign-code/theory363/review/runtime/initialization-failure-v1.json')
    assert failure['status'] == 'FAIL_ACTUAL_EXTERNAL_CARD_SCHEMA'
    assert failure['dependent_source_queries_executed'] == 0 and failure['native_math_replayed'] is False
    failure_alias_archives = []
    for ref in walk(failure):
        if 'path' not in ref or 'sha256' not in ref:
            continue
        if ref['path'] == 'search-current.json':
            archived = read('theory363-search-activation-v1.json')['configuration']
            assert archived['sha256'] == ref['sha256'] and archived['bytes'] == ref['bytes']
            check_ref(archived)
            failure_alias_archives.append(dict(original_ref=ref, exact_archived_bytes=archived))
        else:
            check_ref(ref)
    cards = read(configuration['reviewed_external_source_branch']['manifest'])
    old_cards = read('theory363-external-sourcecards-v1.json')
    assert cards['card_count'] == len(cards['cards']) == 7
    by_card = {c['id']: c for c in cards['cards']}
    for old_card in old_cards['cards']:
        new_card = by_card[old_card['id']]
        for key, value in old_card.items():
            assert new_card[key] == value, ('lost-original-external-card-field', old_card['id'], key)
        assert new_card['text'] and new_card['executable'] is False and new_card['semantic_executable'] is False
    check_tree_refs(cards)
    assert receipt['status'] == 'PASS' and receipt['request_count'] == 148
    assert Counter(q['kind'] for q in receipt['requests']) == Counter(ACTUAL_KINDS)
    assert receipt['native_checker_calls'] == 0 and receipt['new_mathematical_discoveries_claimed'] is False
    assert receipt['fresh_root_query_calls'] == receipt['full_source_portfolios'] == 83
    assert receipt['consumed_actual_independent_queries'] == receipt['checked_observation_subsets'] == 65
    partition = frozen['execution_partition']
    assert partition['new_frozen_root_queries'] == 83 and partition['consumed_actual_independent_queries'] == 65
    independent = read(partition['independent_receipt']['path'])
    assert independent['status'] == 'COMPLETED_PREFIX_WITH_UNCAPTURED_BRANCHES'
    assert independent['source_query_invocations'] == independent['exact_context_direct_successes'] == 63
    assert independent['positive_native_math_replayed'] is False and independent['replayed_questions'] == 0
    assert independent['known_query_branch_counts'] is None
    assert independent['per_question_return_vs_guard_branch_saved'] is False
    assert independent['full_federated_result_saved'] is False
    assert independent['config']['sha256'] == frozen['configuration']['sha256']
    if 'backend_sha' in independent:
        assert independent['backend_sha'] == activation['backend']['sha256']
    assert 'full_query_successes' not in independent and 'full_query_guard_rejections' not in independent
    check_tree_refs(partition); check_tree_refs(independent)
    independent_script = (ROOT / partition['independent_script']['path']).read_text()
    assert "result['retained_question_context']==direct" in independent_script
    assert "result['current_root_adjudication']=='theory363-commitment-adjudication-v1.json'" in independent_script
    assert "direct['rows']==[row]" in independent_script
    independent_rows = independent['rows']
    origins = Counter()
    assert receipt['actual_backend'] == configuration['backend']
    assert (ROOT / 'search-current.json').read_bytes() == (ROOT / frozen['configuration']['path']).read_bytes()
    assert (ROOT / 'search-manual.md').read_bytes() == (ROOT / frozen['manual']['path']).read_bytes()
    assert successor['current_search_configuration'] == frozen['configuration']
    assert successor['current_manual'] == frozen['manual']
    assert datetime.fromisoformat(frozen['created_utc']) > datetime.fromisoformat(activation['created_utc'])
    check_tree_refs(frozen)
    for proposal, actual in zip(frozen['requests'], receipt['requests'], strict=True):
        assert all(actual[k] == v for k, v in proposal.items())
        check_ref(actual['raw'])
        saved = read(actual['raw']['path'])
        assert saved['request'] == proposal
        result = saved['result']
        assert result['question'] == proposal['query']
        origins[saved['execution_origin']] += 1
        if saved['execution_origin'] == 'consumed-actual-independent-current-query':
            assert saved['full_source_portfolio_captured'] is False and actual['full_source_portfolio_captured'] is False
            assert actual['execution_origin'] == saved['execution_origin']
            assert result['independent_receipt'] == partition['independent_receipt']
            assert result['independent_script'] == partition['independent_script']
            check_ref(result['independent_receipt']); check_ref(result['independent_script'])
            observed = result['observed_row']
            assert observed in independent_rows and observed['question'] == proposal['query']
            assert 'literature_candidates' not in result and 'retained_question_context' not in result
            if proposal['kind'] == 'parent':
                cid = proposal['id'][7:]
                assert observed['kind'] == 'full exact original question' and observed['commitment_id'] == cid
                assert observed['status'] == 'COMPLETED_BRANCH_UNCAPTURED_CONTEXT_EXACT'
                assert observed['context_rows'] == actual['exact_context_verified'] == 1
                assert actual['matched_exact_context'] is None and actual['source_query_branch_captured'] is False
                assert observed['source_query_invoked'] is True and observed['direct_exact_context_verified'] is True
                assert observed['matched_exact_context'] is None and observed['source_query_branch_captured'] is False
                assert observed['full_result_digest_captured'] is False
                assert proposal['query'] == parents[cid]['question']
            else:
                assert proposal['kind'] == 'external-source' and observed['kind'] == 'actual external version address'
                assert observed['status'] == 'ASSERTED_EXPLICIT_ADDRESS_TARGET_PRESENT'
                assert observed['raw_result_captured'] is False
                assert 'original full result not saved' in observed['external_ids_basis']
                assert len(observed['external_ids']) == proposal['expected_external_cards']
                assert set(observed['external_ids']) == {c['id'] for c in cards['cards'] if c['paper_id'] == proposal['query']}
            zero_auto(result)
            continue
        assert saved['execution_origin'] == actual['execution_origin'] == 'fresh-root-current-query'
        assert saved['full_source_portfolio_captured'] is True and actual['full_source_portfolio_captured'] is True
        assert result['current_root_adjudication'] == 'theory363-commitment-adjudication-v1.json'
        assert result['current_source_context_manifest'] == 'theory363-source-context-manifest-v1.json'
        assert result['literature_candidates']['native_checker_calls'] == 0
        assert result['global_coverage']['automatically_executable_records'] == 0
        boundary = result['continuation_authority_boundary']
        assert boundary['new_native_rules'] == 0 and boundary['written_recipes_are_native_ports'] is False
        assert result['reviewed_external_source_candidates']['native_input_inferred'] is False
        if proposal['kind'] == 'parent':
            cid = proposal['id'][7:]
            retained = result['retained_question_context']['rows']
            assert len(retained) == 1 and retained[0]['commitment_id'] == cid
            assert proposal['query'] == parents[cid]['question']
            for k in ('question', 'completion_test', 'original_registered_next_action'):
                assert retained[0][k] == parents[cid][k]
        if proposal['kind'] == 'external-source':
            assert len(result['reviewed_external_source_candidates']['portfolio']) == proposal['expected_external_cards']
        zero_auto(result)
    assert origins == Counter({'consumed-actual-independent-current-query': 65, 'fresh-root-current-query': 83})
    check_tree_refs(read(activation['dependencies']['path']))
    executed = read('campaign-code/theory363/execution-scope-v2.json')
    assert executed['execution_status'] == 'executed' and executed['questions'] == opening['questions']
    check_tree_refs(executed['closure_evidence'])
    blind = read('campaign-code/theory363/blind/freeze-manifest.json')
    assert blind['blind_stage_complete'] is True and blind['literature_conditioning_may_begin'] is True
    assert blind['bounds']['global_targets'] == 4 and blind['atlas_mutated'] is False
    blind_alias_archives = []
    for ref in walk(blind):
        if 'path' not in ref or 'sha256' not in ref:
            continue
        if ref['path'] in ('search-current.json', 'search-manual.md'):
            archived = pin('campaign-code/theory363/blind/frozen/' + ref['path'])
            assert archived['sha256'] == ref['sha256'] and archived['bytes'] == ref['bytes']
            check_ref(archived)
            blind_alias_archives.append(dict(original_ref=ref, exact_archived_bytes=archived))
        else:
            check_ref(ref)
    halo = read('halo-deltas/theory363/manifest.json')
    assert len(halo['clients']) == 4 and halo['hard_discharges'] == 0
    assert halo['standing_specifications_mutated'] is False
    assert halo['native_inventory_and_callable_identities_unchanged'] is True
    check_tree_refs(halo)
    trajectory_supplement = read('campaign-code/theory363/trajectory/manifest-v2.json')
    check_tree_refs(trajectory_supplement)
    assert trajectory_supplement['schema'] == 'Theory363TrajectorySupplementManifest-v2'
    assert trajectory_supplement['no_mathematical_or_model_authority_change'] is True
    trajectory_manifest = read(trajectory_supplement['prior_manifest']['path'])
    assert trajectory_manifest['dataset'] == trajectory_supplement['canonical_dataset']
    trajectory = read('campaign-code/theory363/trajectory/evaluation-v1.json')
    check_tree_refs(trajectory_manifest)
    assert trajectory_manifest['weights_created'] is False and trajectory_manifest['atlas_mutated'] is False
    assert trajectory_manifest['training_performed'] is False and trajectory_manifest['effective_independent_training_samples'] == 0
    assert trajectory_manifest['source_events'] == 281 and trajectory_manifest['finite_actions'] == 40
    assert trajectory['fitted_policy'] is False and trajectory['training_performed'] is False
    assert trajectory['effective_independent_training_samples'] == 0 and trajectory['equal_checker_budget_per_arm'] == 40
    assert trajectory['readiness_gate']['return_conditioning'] == trajectory['readiness_gate']['reinforcement_learning'] == 'closed'
    assert trajectory['temporal_holdout']['trained_on_current_campaign'] is False
    assert trajectory['hostile_abstention']['unknown_queries_are_not_negative_labels'] is True
    dataset = [json.loads(line) for line in (ROOT / trajectory_manifest['dataset']['path']).read_text().splitlines()]
    assert len(dataset) == trajectory_manifest['records']
    current_source_records = [r for r in dataset if r['origin_class'] == 'actual-current-source-after363-activation']
    assert len(current_source_records) == 148
    assert Counter(r['execution_origin'] for r in current_source_records) == origins
    raw_by_id = {r['id']: r['raw'] for r in receipt['requests']}
    for record in current_source_records:
        raw_ref = raw_by_id[record['request_id']]
        assert record['provenance']['actual_output'] == raw_ref
        captured = read(raw_ref['path'])
        feedback = record['steps'][0]['feedback']
        assert record['training_eligible'] is False and record['model'] is None
        if record['full_source_portfolio_captured']:
            assert record['target_sort'] == 'GuardedSourcePortfolio'
            assert feedback['result_sha256'] == sha256(canonical(captured['result'])).hexdigest()
        else:
            assert record['target_sort'] == 'CheckedCurrentSourceObservationSubset'
            assert 'result_sha256' not in feedback
            assert feedback['completed'] != 'success'
            assert feedback['checked_subset_sha256'] == sha256(canonical(captured['result'])).hexdigest()
            assert 'not a full FTS portfolio digest' in feedback['digest_scope']
            if record['request_id'].startswith('parent.'):
                assert feedback['source_branch_status'] == feedback['accepted_versus_bounded_guard'] == 'UNKNOWN'
    model = read('campaign-code/theory363/trajectory/model-card-v1.json')
    policy = read('theory363-policy-lane.json')
    trajectory_adjudication = read('theory363-trajectory-adjudication-v1.json')
    halo_adjudication = read('theory363-halo-adjudication-v1.json')
    observation_boundary = read('theory363-postchange-observation-boundary-v1.json')
    final_trajectory = read('campaign-code/theory363/trajectory/final-audit-v1.json')
    for record in (model, policy, trajectory_adjudication, halo_adjudication,
                   observation_boundary, final_trajectory):
        check_tree_refs(record); zero_auto(record)
    assert model['records'] == policy['canonical_records'] == trajectory_adjudication['canonical_records'] == len(dataset) == 331
    assert model['unknown_current_parent_acceptance_branches'] == policy['uncaptured_original63_acceptance_branches'] == 63
    assert model['63_uncaptured_parent_branches_counted_as_source_successes'] is False
    assert model['65_checked_subset_digests_are_full_fts_digests'] is False
    assert model['companion_independent_sample_increment'] == model['effective_independent_training_samples'] == 0
    assert model['source_execution_partition'] == dict(
        **{'actual-frozen-prospective-query': 133,
           'consumed-actual-independent-current-query': 65,
           'fresh-root-current-query': 83})
    assert model['actual_arms'] == policy['arms'] == trajectory['arms']
    assert all(v['checker_calls'] == 40 and v['accepted'] == 18 and v['rejected'] == 22
               and v['complete_native_routes'] == 0 for v in model['actual_arms'].values())
    assert trajectory_adjudication['original63_query_acceptance_outcomes'] is None
    assert trajectory_adjudication['adjudicated_by'] == halo_adjudication['adjudicated_by'] == observation_boundary['adjudicated_by'] == 'root'
    assert observation_boundary['original63_branch_outcomes'] is None
    assert observation_boundary['receipt'] == pin('campaign-code/theory363/postchange/receipt.json')
    assert observation_boundary['independent_prefix'] == partition['independent_receipt']
    assert observation_boundary['actual_fresh_queries_with_full_outputs'] == 83
    assert observation_boundary['adopted_actual_query_observations'] == 65
    assert observation_boundary['duplicate_original_question_queries'] == observation_boundary['full_parent_closures'] == 0
    assert halo_adjudication['standing_clients'] == 4 and halo_adjudication['standing_native_growth'] == halo_adjudication['standing_deep_triggers'] == 0
    assert final_trajectory['all_original63_parent_contexts_retained'] is True
    assert final_trajectory['dataset'] == trajectory_manifest['dataset']
    runtime = read('campaign-code/theory363/review/runtime/final-packet-v2.json')
    remaining_controls = read('campaign-code/theory363/review/runtime/cli-v2/remaining-controls-receipt-v2.json')
    documented = read('campaign-code/theory363/review/runtime/cli-v2/documented-commands-receipt-v2.json')
    for record in (runtime, remaining_controls, documented):
        check_tree_refs(record); zero_auto(record)
    assert runtime['status'] == 'ACCEPTED_LOCAL_V2_WITH_EXPLICIT_GUARDS_AND_OBSERVATION_LIMITS'
    assert runtime['active_dependency_digest'] == remaining_controls['extension_sha'] == activation['dependencies']['sha256']
    assert remaining_controls['backend_sha'] == activation['backend']['sha256']
    assert runtime['actual_original_source_query_invocations'] == runtime['actual_direct_exact_contexts'] == 63
    assert runtime['original_query_branch_capture'] is runtime['original_query_full_fts_capture'] is False
    assert runtime['original_query_success_count'] is None
    assert runtime['original_queries_replayed'] == runtime['new_bounded_successor_Source_query_calls'] == 0
    assert runtime['documented_positive_native_compatibility_executions'] == 1
    assert remaining_controls['status'] == 'PASS' and remaining_controls['source_query_invocations'] == remaining_controls['positive_native_executions'] == 0
    assert all(control['status'] == 'PASS' for control in remaining_controls['controls'])
    assert documented['status'] == 'PASS' and len(documented['commands']) == 11
    assert documented['manual_and_config_equal_immutable_snapshots'] is True
    assert documented['documented_native_positive_compatibility_executions'] == 1
    for command in documented['commands']:
        assert command['returncode'] == 0 and command['raw_result_captured'] is True
        assert command['status'] == 'PASS_ACTUAL_OUTPUT_OFFLINE_VALIDATED'
        raw_stdout = gzip.decompress((ROOT / command['raw_compressed']['path']).read_bytes())
        assert sha256(raw_stdout).hexdigest() == command['stdout_sha256']
        assert len(raw_stdout) == command['stdout_bytes']
        actual_stdout = json.loads(raw_stdout)
        zero_auto(actual_stdout)
    for value in (blind, halo, trajectory_manifest, trajectory_supplement, trajectory):
        zero_auto(value)
    exceptions = read('campaign-code/theory363/conditioned-halo/historical-literal-exceptions-v1.json')
    exception_lines = {(e['path'], e['line']) for e in exceptions['exceptions']}
    check_tree_refs(exceptions)
    files = [p for p in (ROOT / 'campaign-code/theory363').rglob('*') if p.is_file()]
    assert all(p.stat().st_size < 100_000_000 for p in files)
    trailing = []
    for p in files:
        if '/frozen/' in str(p) or p.suffix not in ('.py', '.json', '.jsonl', '.md', '.lean'):
            continue
        for line_number, line in enumerate(p.read_bytes().splitlines(), 1):
            if line.rstrip(b' \t') != line:
                trailing.append((str(p.relative_to(ROOT)), line_number))
    assert set(trailing) <= exception_lines, ('unfrozen-authored-trailing-whitespace', set(trailing) - exception_lines)
    commands = []
    for command, scope in [('validate', SUCCESSOR), ('closure', 'campaign-code/theory363/execution-scope-v2.json')]:
        process = subprocess.run(['python3', 'apoly/research_commitments.py', command, '--scope', scope], cwd=ROOT, text=True, capture_output=True)
        assert process.returncode == 0, (command, process.stdout, process.stderr)
        result = json.loads(process.stdout)
        assert result['status'] == 'PASS'
        commands.append(dict(command=command, scope=scope, result=result))
    zero_auto(successor); zero_auto(later); zero_auto(receipt)
    return dict(successor_summary=new_summary, inherited_fields_preserved=fields,
                current_attempts_after_latest_change=63, latest_change_sequence=latest,
                opening_ledger_prefix_preserved=True, actual_current_queries=148,
                actual_observation_partition=dict(fresh_root_public_source_calls=83,
                    consumed_independent_observations=65, full_source_portfolios_captured=83,
                    checked_observation_subsets=65, original_question_direct_context_checks=63,
                    original_question_source_query_invocations=63,
                    original_question_return_vs_guard_branches='uncaptured',
                    original_question_source_success_count=None,
                    original_question_bounded_guard_count=None,
                    duplicate_queries_replayed_by_root=0),
                preserved_failed_initialization=True,
                historical_failure_alias_archives=failure_alias_archives,
                historical_blind_alias_archives=blind_alias_archives,
                actual_configuration=frozen['configuration'],
                actual_backend=configuration['backend'],
                recurring_lanes=dict(blind_four_client_sentinel=True,
                    conditioned_four_client_sentinel=True, corpus_source_readback=True,
                    trajectory_finite_evaluation=True, source_events=281,
                    finite_actions=40, training_effective_sample_size=0),
                actual_runtime_readback=dict(original_query_branches='unknown',
                    version_address_queries=7, documented_saved_full_outputs=11,
                    documented_positive_native_compatibility_executions=1,
                    bounded_controls_source_queries=0, no_replay=True),
                final_root_lane_adjudications=[pin(p) for p in (
                    'theory363-policy-lane.json', 'theory363-trajectory-adjudication-v1.json',
                    'theory363-halo-adjudication-v1.json', 'theory363-postchange-observation-boundary-v1.json',
                    'campaign-code/theory363/review/runtime/final-packet-v2.json')],
                artifact_scan=dict(campaign_files=len(files), files_below_100MB=True,
                    authored_trailing_whitespace=0, frozen_historical_exception_lines=trailing),
                automatic_promotions=0, newly_executable_recipes=0,
                full_parent_closures=0, record_consistency_commands=commands)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', action='store_true')
    args = parser.parse_args()
    base = base_checks()
    value = dict(schema='Theory363IndependentCompleteContinuityAudit-v1',
                 created_utc=datetime.now(timezone.utc).isoformat(),
                 authority='Independent records, pins, chronology and authority-boundary readback; root mathematics remains separate',
                 automatic_promotions=0, baseline=base[4],
                 source_and_mathematical_replays=0,
                 inputs=[pin(p) for p in (OPEN, BOOK, CONTEXT,
                         'campaign-code/theory363/review/continuity/audit_continuity.py',
                         'theory363-commitment-adjudication-v1.json',
                         'campaign-code/theory363/root/finish_frontier.py',
                         'campaign-code/theory363/discovery-prep/sealed-v3/execution-coverage-v1.json')])
    if args.prepare:
        raw = (ROOT / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
        output('opening-ledger-prefix-v1.json', dict(path='discovery-frontier/commitments-v1.jsonl',
               bytes=len(raw), sha256=sha256(raw).hexdigest(), event_count=len(raw.splitlines())))
        value.update(status='PREPARED', actual_successor_reviewed=False,
                     prospective_queries_verified=133, prepared_request_kinds=PROSPECTIVE_KINDS,
                     candidate_primary_memberships=62, candidate_guard_only_memberships=2)
        name = 'prepare-receipt-v1.json'
    else:
        value.update(status='PASS', actual_successor_reviewed=True, **final_checks(base))
        name = 'independent-receipt-v1.json'
    value['checked_unique_digest_references'] = len(checked_refs)
    value['historical_declared_reference_archives'] = list(historical_reference_archives.values())
    output(name, value)
    print(json.dumps({k: v for k, v in value.items() if k not in ('inputs', 'record_consistency_commands')}, sort_keys=True))


if __name__ == '__main__':
    main()
