"""Independent lossless Theory364 conservation and prospective readback.

No source backend, proof constructor, external mirror or ledger is mutated.
Author input is reconstructed from the actual frozen scope, not its counts.
"""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import gzip
import json

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
SCOPE = 'campaign-code/theory364/execution-scope-v1.json'
CONTEXT = 'campaign-code/theory364/discovery-prep/complete-contexts-v1.json.gz'
PORTFOLIO = 'campaign-code/theory364/discovery-prep/prospective-portfolio-v1.json'
RECEIPT = 'campaign-code/theory364/discovery-prep/runs/prospective-v1/receipt.json'
SEAL = 'campaign-code/theory364/discovery-prep/sealed-v1/execution-coverage-v1.json'
FEEDBACK = 'campaign-code/theory364/discovery-prep/sealed-v1/question-proposal-probe-feedback-v1.json.gz'


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()


def read(path):
    source = ROOT / path
    raw = source.read_bytes()
    return json.loads(gzip.decompress(raw) if source.suffix == '.gz' else raw)


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def check_ref(ref):
    raw = (ROOT / ref['path']).read_bytes()
    assert sha256(raw).hexdigest() == ref['sha256'], ('reference-changed', ref['path'])
    if 'bytes' in ref:
        assert len(raw) == ref['bytes'], ('reference-length', ref['path'])
    if 'uncompressed_sha256' in ref:
        plain = gzip.decompress(raw)
        assert sha256(plain).hexdigest() == ref['uncompressed_sha256']
        assert len(plain) == ref['uncompressed_bytes']


def walk(value):
    if type(value) is dict:
        yield value
        for child in value.values():
            yield from walk(child)
    elif type(value) is list:
        for child in value:
            yield from walk(child)


def zero(value):
    for row in walk(value):
        if 'automatic_promotions' in row:
            assert type(row['automatic_promotions']) is int and row['automatic_promotions'] == 0


def pointer(value, path):
    for part in path.strip('/').split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        value = value[int(part)] if type(value) is list else value[part]
    return value


def reconstruct(questions):
    variants, candidates = defaultdict(set), defaultdict(set)
    occurrences, current = set(), set()
    for parent in questions:
        cid = parent['commitment_id']
        for node in walk(parent):
            if 'facet_id' in node:
                variants[node['facet_id']].add(canonical(node))
                occurrences.add((cid, node['facet_id']))
        current.update((cid, row['facet_id']) for row in parent.get('current_facet_receiver_interpretations', []))
        for row in parent.get('pending_candidate_extensions', []):
            candidates[row['facet_id']].add((cid, canonical(row)))
    return variants, occurrences, current, candidates


def main():
    opening, contexts = read(SCOPE), read(CONTEXT)
    predecessor = read('planning/after-theory363/scope-v1.json')
    for key, value in predecessor.items():
        if key not in ('scope_id', 'execution_status'):
            assert opening[key] == value, ('predecessor-field-lost', key)
    parents = {q['commitment_id']: q for q in opening['questions']}
    assert len(parents) == len(opening['questions']) == 63
    assert set(parents) == set(opening['carried_commitment_ids']) == set(opening['must_attempt_commitment_ids'])
    ledger = (ROOT / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
    prefix = b''.join(ledger.splitlines(keepends=True)[:opening['opening_event_count']])
    assert len(prefix) == opening['opening_prefix']['bytes']
    assert sha256(prefix).hexdigest() == opening['opening_prefix']['sha256']
    assert opening['opening_event_count'] == 561
    variants, occurrences, current, candidates = reconstruct(opening['questions'])
    summary = dict(original_questions=len(parents), historical_facet_ids=len(variants),
                   full_facet_object_variants=sum(map(len, variants.values())),
                   parent_facet_incidences=len(occurrences),
                   current_facet_ids=len({fid for _, fid in current}),
                   current_parent_facet_incidences=len(current),
                   pending_candidate_ids=len(candidates))
    assert summary == dict(original_questions=63, historical_facet_ids=96,
                           full_facet_object_variants=166, parent_facet_incidences=594,
                           current_facet_ids=54, current_parent_facet_incidences=277,
                           pending_candidate_ids=6), summary
    assert contexts['full_authoritative_scope'] == opening
    assert contexts['full_original_parent_records'] == parents
    assert set(contexts['all_historical_and_current_facet_records']) == set(variants)
    for fid, record in contexts['all_historical_and_current_facet_records'].items():
        assert {canonical(v['full_record']) for v in record['record_variants']} == variants[fid]
        assert {(v['commitment_id'], fid) for v in record['parent_occurrences']} == {(cid, f) for cid, f in occurrences if f == fid}
        for variant in record['record_variants']:
            assert sha256(canonical(variant['full_record'])).hexdigest() == variant['canonical_sha256']
    assert set(contexts['full_current_facet_records']) == {fid for _, fid in current}
    for fid, record in contexts['full_current_facet_records'].items():
        assert {(cid, fid) for cid in record['parents']} == {(cid, f) for cid, f in current if f == fid}
        for row in record['full_receiver_interpretations']:
            latest = {v['facet_id']: v for v in parents[row['commitment_id']]['current_facet_receiver_interpretations']}
            assert row['full_interpretation'] == latest[fid]
    assert set(contexts['full_pending_candidate_extensions']) == set(candidates)
    primary, guard_only = set(), set()
    for fid, record in contexts['full_pending_candidate_extensions'].items():
        assert {canonical(v['full_record']) for v in record['full_packet_variants']} == {raw for _, raw in candidates[fid]}
        assert set(record['receiver_parent_occurrences']) == {cid for cid, _ in candidates[fid]}
        declared = set(record['full_packet_variants'][0]['full_record']['parents'])
        retained = set(record['receiver_parent_occurrences'])
        assert declared <= retained
        primary.update((cid, fid) for cid in declared)
        guard_only.update((cid, fid) for cid in retained - declared)
    assert len(primary) == 62 and len(guard_only) == 2
    assert guard_only == {('hodge-cubic329-target-membership', 't361-cm-rational-projector-successor'),
                          ('compiler-global-retained-choice', 't361-cm-rational-projector-successor')}
    assert set(contexts['full_literal_cp_tests_by_id']) == {'CP' + str(i) for i in range(1, 10)}
    assert set(contexts['full_literal_prym_tests_by_id']) == {'P' + str(i) for i in range(1, 10)}
    assert len(contexts['full_literal_projector_actions']) == 5
    for record in contexts['full_pending_candidate_extensions']['t361-cm-rational-projector-successor']['full_packet_variants']:
        assert record['full_record']['next_actions'] == contexts['full_literal_projector_actions']
        assert {r['id'].split('-', 1)[0]: r for r in record['full_record']['advisory_literal_tests']} == contexts['full_literal_cp_tests_by_id']
    for record in contexts['full_pending_candidate_extensions']['t361-actual-nodal-conic-cover']['full_packet_variants']:
        assert set(record['full_record']['literal_test_ids']) == set(contexts['full_literal_prym_tests_by_id'])
        assert all(text in record['full_record']['all_literal_tests_full_text'] for text in contexts['full_literal_prym_tests_by_id'].values())

    portfolio, receipt, seal, feedback = map(read, (PORTFOLIO, RECEIPT, SEAL, FEEDBACK))
    for key in ('authoritative_scope', 'complete_retained_contexts', 'baseline_configuration', 'baseline_manual'):
        check_ref(portfolio[key])
    assert portfolio['baseline_backend'] == 'theory363_live_search_current_v2'
    assert seal['checks']['current_postpublication_pass_claimed'] is False
    assert receipt['status'] == seal['status'] == 'PASS'
    assert receipt['request_count'] == len(receipt['requests']) == len(portfolio['requests']) == 146
    kinds = Counter(row['kind'] for row in portfolio['requests'])
    assert kinds == Counter(parent=63, facet=54, candidate=6, **{'cp-test': 9, 'prym-test': 9, 'cp-action': 5})
    assert receipt['pending_request_ids'] == [] and receipt['query_failures'] == []
    assert receipt['native_checker_calls'] == seal['native_checker_calls'] == 0
    assert receipt['full_parent_closures'] == seal['full_parent_closures'] == 0
    by = {row['request_id']: row for row in portfolio['requests']}
    fby = {row['request_id']: row for row in feedback['rows']}
    assert len(by) == len({row['query'] for row in portfolio['requests']}) == len(fby) == 146
    checked_raw = []
    for observed in receipt['requests']:
        proposal = by[observed['request_id']]
        assert observed['frozen_proposal_sha256'] == sha256(canonical(proposal)).hexdigest()
        assert observed['query'] == proposal['query'] and observed['parents'] == proposal['target_parent_ids']
        assert sha256(canonical(pointer(contexts, proposal['full_context']['json_pointer']))).hexdigest() == proposal['full_context']['record_canonical_sha256']
        assert sha256(canonical(proposal['current_remaining_operand'])).hexdigest() == proposal['current_operand_canonical_sha256']
        check_ref(observed['raw']); check_ref(observed['query_receipt'])
        raw = read(observed['raw']['path'])
        assert raw['frozen_proposal'] == proposal and raw['full_context'] == proposal['full_context']
        assert raw['actual_query']['question'] == proposal['query']
        assert raw['actual_query']['current_root_adjudication'] == 'theory363-commitment-adjudication-v1.json'
        assert raw['actual_query']['literature_candidates']['native_checker_calls'] == 0
        local = read(observed['query_receipt']['path'])
        assert local['status'] == 'PASS' and local['actual_public_source_call'] is True
        assert local['retrieval_pass_is_mathematical_success'] is False
        linked = fby[observed['request_id']]
        assert linked['raw'] == observed['raw'] and linked['complete_context'] == proposal['full_context']
        assert linked['current_remaining_operand'] == proposal['current_remaining_operand']
        zero(raw)
        checked_raw.append(observed['raw'])
    old_boundary = read('theory363-postchange-observation-boundary-v1.json')
    assert old_boundary['original63_branch_outcomes'] is None
    for record in (opening, contexts, portfolio, receipt, seal, feedback):
        zero(record)
    output = dict(schema='Theory364IndependentPreparedConservationAudit-v2',
                  status='PASS_PREPARED', created_utc=datetime.now(timezone.utc).isoformat(),
                  authority='Independent lossless scope and actual prospective-result readback; no mathematical admission',
                  automatic_promotions=0, summary=summary, prepared_request_kinds=dict(kinds),
                  checked_actual_prospective_branches=146,
                  source_queries_run_by_this_audit=0, mathematical_constructors_run=0,
                  candidate_primary_incidences=len(primary), candidate_guard_only_incidences=len(guard_only),
                  cp_tests=9, prym_tests=9, projector_actions=5,
                  original_Theory363_63_Source_branches='UNKNOWN; no retrospective outcome reconstructed',
                  opening_ledger_prefix_preserved=True, opening_event_count=561,
                  actual_current4_successor_reviewed=False,
                  pending_final_checks=['Actual current4 activation and changed CLI recipes',
                                        'All captured current4 watched branches and exact63 contexts',
                                        'Every original and newly opened question attempted after watched changes',
                                        'Complete successor with all old and new facets/candidate/CP/P/action questions',
                                        'Record-consistency validate and closure after final root scope exists'],
                  input_pins=[pin(path) for path in (SCOPE, CONTEXT, PORTFOLIO, RECEIPT, SEAL, FEEDBACK,
                                                      'campaign-code/theory364/review/continuity/audit_conservation_v2.py')],
                  actual_prospective_raw_pins=checked_raw)
    with (OWN / 'prepared-conservation-receipt-v2.json').open('x') as stream:
        stream.write(json.dumps(output, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status=output['status'], summary=summary, branches=146, queries_run=0)))


if __name__ == '__main__':
    main()
