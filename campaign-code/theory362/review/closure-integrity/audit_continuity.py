"""Independent readback of full Theory362 continuity; never mutates research data.

Prepare mode freezes an advisory baseline while root's actual watched queries run.
Final mode checks actual append-only events, successor records, every frozen query,
and authority boundaries. It invokes only the continuity checker, not mathematical
source checkers or backend constructors. All output stays in this review directory.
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
OPEN = 'campaign-code/theory362/execution-scope-v1.json'
SUCCESSOR = 'planning/after-theory362/scope-v1.json'
ROLLING = ('last_attempt_evidence', 'last_root_result',
           'current_source_context_manifest', 'final_root_adjudication',
           'historical_opening_scope')
UNIONS = ('retained_guards', 'source_ids', 'watch_inputs', 'watch_lines',
          'accepted_cross_facets', 'new_facets_from_theory362',
          'local_evidence', 'integrated_local_advances', 'current_facet_receiver_interpretations')
EXPECTED_KINDS = dict(parent=63, facet=33, candidate=6, **{'cp-test': 9,
    'prym-test': 9, 'cp-action': 5, 'new-facet': 8, 'operand-followup': 10,
    'external-source': 1})


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


checked_refs = set()


def check_ref(ref):
    key = (ref['path'], ref['sha256'], ref.get('commit'))
    if key in checked_refs:
        return
    if ref.get('commit'):
        raw = subprocess.check_output(['git', 'show', ref['commit'] + ':' + ref['path']], cwd=ROOT)
    else:
        raw = (ROOT / ref['path']).read_bytes()
    assert sha256(raw).hexdigest() == ref['sha256'], ('changed-reference', ref['path'])
    if 'bytes' in ref:
        assert len(raw) == ref['bytes'], ('wrong-reference-size', ref['path'])
    checked_refs.add(key)


def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def leaves(value):
    if isinstance(value, dict):
        for child in value.values():
            yield from leaves(child)
    elif isinstance(value, list):
        for child in value:
            yield from leaves(child)
    else:
        yield canonical(value)


def refs(value):
    return {canonical(v) for v in walk(value) if 'path' in v and 'sha256' in v}


def facet_summary(questions):
    variants = defaultdict(set)
    incidences = set()
    current = set()
    extensions = set()
    for q in questions:
        for v in walk(q):
            if 'facet_id' in v:
                variants[v['facet_id']].add(canonical(v))
                incidences.add((q['commitment_id'], v['facet_id']))
        current.update(v['facet_id'] for v in q.get('current_facet_receiver_interpretations', []))
        extensions.update(v['facet_id'] for v in q.get('pending_candidate_extensions', []))
    return dict(historical_facet_ids=len(variants), full_facet_object_variants=sum(map(len, variants.values())),
                parent_facet_incidences=len(incidences), current_facet_ids=len(current),
                pending_extension_ids=len(extensions)), variants, incidences


def zero_auto(value):
    for v in walk(value):
        if 'automatic_promotions' in v:
            assert type(v['automatic_promotions']) is int and v['automatic_promotions'] == 0


def pointer(value, path):
    for token in path.strip('/').split('/'):
        token = token.replace('~1', '/').replace('~0', '~')
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def output(name, value):
    (OWN / name).write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')


def base_checks():
    opening = read(OPEN)
    adjudication = read('theory362-commitment-adjudication-v1.json')
    candidates = read('theory362-discovery-candidates-v2.json')
    frozen = read('campaign-code/theory362/postchange/freeze.json')
    parents = {q['commitment_id']: q for q in opening['questions']}
    rows = {q['commitment_id']: q for q in adjudication['rows']}
    assert len(parents) == len(rows) == 63 and set(parents) == set(rows)
    assert set(parents) == set(opening['carried_commitment_ids']) == set(opening['must_attempt_commitment_ids'])
    assert len(candidates['facets']) == 8
    assert candidates['broader_parent_closures'] == 0 and candidates['new_current_atlas_indexing_claimed'] is False
    assert candidates['new_parent_incidences'] == sum(len(f['parents']) for f in candidates['facets']) == 45
    assert Counter(q['kind'] for q in frozen['requests']) == Counter(EXPECTED_KINDS)
    assert frozen['first_origin_claimed'] is False and frozen['native_checker_budget'] == 0
    activation = read('theory362-search-activation-v1.json')
    assert datetime.fromisoformat(frozen['created_utc']) > datetime.fromisoformat(activation['created_utc'])
    summary, variants, incidences = facet_summary(opening['questions'])
    assert summary == dict(historical_facet_ids=75, full_facet_object_variants=111,
                          parent_facet_incidences=463, current_facet_ids=33, pending_extension_ids=6)
    contexts = json.loads(gzip.decompress((ROOT / 'campaign-code/theory362/discovery-prep/complete-contexts-v1.json.gz').read_bytes()))
    assert contexts['full_original_parent_records'] == parents
    assert len(contexts['all_historical_and_current_facet_records']) == 75
    assert len(contexts['full_current_33_facet_records']) == 33
    assert len(contexts['full_six_candidate_extensions']) == 6
    projector = contexts['full_six_candidate_extensions']['t361-cm-rational-projector-successor']
    assert len(projector['next_actions']) == 5
    assert [x['id'].split('-', 1)[0] for x in projector['advisory_literal_tests']] == ['CP' + str(i) for i in range(1, 10)]
    for cid, old in parents.items():
        row = rows[cid]
        for key in ('question', 'completion_test', 'original_registered_next_action'):
            assert row[key] == old[key], ('changed-original-field', cid, key)
        assert row['status'] == 'partial' and row['full_parent_closed'] is False
        for key in UNIONS:
            xs = old.get(key, [])
            assert len(xs) == len({canonical(x) for x in xs}), ('inherited-union-duplicate', cid, key)
        for extension in old.get('pending_candidate_extensions', []):
            if 'literal_test_ids' in extension:
                assert extension['literal_test_ids'] == ['P' + str(i) for i in range(1, 10)]
    for q in frozen['requests']:
        context = q['full_context']
        if 'manifest' in context:
            check_ref(context['manifest'])
            full = pointer(contexts, context['json_pointer'])
            assert sha256(canonical(full)).hexdigest() == context['record_canonical_sha256']
        else:
            check_ref(context)
        if q['kind'] == 'parent':
            assert q['query'] == parents[q['id'][7:]]['question'] and q['exact_original_question'] is True
    for value in (opening, adjudication, candidates, frozen):
        zero_auto(value)
    source = (ROOT / 'campaign-code/theory362/finish_frontier.py').read_text()
    assert 'item=deepcopy(old)' in source and 's=deepcopy(opening)' in source
    assert "item['historical_theory361_rolling_metadata']=deepcopy" in source
    return opening, parents, adjudication, rows, candidates, frozen, summary, variants, incidences


def final_checks(base):
    opening, parents, adj, rows, book, frozen, summary, variants, incidences = base
    successor = read(SUCCESSOR)
    newer = {q['commitment_id']: q for q in successor['questions']}
    assert set(newer) == set(parents) and len(newer) == 63
    assert successor['opening_event_count'] == 489
    assert successor['new_discoveries_from_theory362']['facets'] == book['facets']
    remaining = successor['current_remaining_operands_from_theory362']
    assert set(remaining) == {f['facet_id'] for f in book['facets']}
    assert all(isinstance(xs, list) and xs for xs in remaining.values())
    tests = successor['local_tests_integrated_from_theory362']
    assert set(tests) == {'CP' + str(i) for i in range(1, 10)} | {'P' + str(i) for i in range(1, 10)}
    assert all('pending' in tests[k].casefold() for k in ('CP7', 'CP8', 'CP9', 'P6', 'P8'))
    for key in ('carried_commitment_ids', 'must_attempt_commitment_ids', 'execution_batches',
                'new_discoveries', 'source_obligations', 'required_lanes', 'coverage_rule',
                'inherited_complete_successor', 'clean_campaign_baseline'):
        assert successor[key] == opening[key], ('changed-inherited-scope-content', key)
    fields = 0
    for cid, old in parents.items():
        new = newer[cid]
        assert set(old) <= set(new), ('missing-keys', cid, set(old) - set(new))
        for key, value in old.items():
            if key in ROLLING:
                assert new['historical_theory361_rolling_metadata'][key] == value, (cid, key)
            elif key == 'next_action':
                assert new['historical_theory361_next_action'] == value
            elif key in UNIONS:
                assert new[key][:len(value)] == value, ('non-lossless-union', cid, key)
            else:
                assert new[key] == value, ('changed-inherited-field', cid, key)
            fields += 1
        assert refs(old) <= refs(new), ('lost-source-or-evidence-ref', cid)
        assert not (Counter(leaves(old)) - Counter(leaves(new))), ('lost-literal-token', cid)
        assert new['status'] == 'partial' and new['next_action'] == rows[cid]['next_action']
        attached = [f for f in book['facets'] if cid in f['parents']]
        assert new['current_local_inputs_from_theory362'] == attached
        assert new['new_facets_from_theory362'] == attached
        assert new['pending_candidate_extensions'] == old['pending_candidate_extensions'] if 'pending_candidate_extensions' in old else True
        for facet in attached:
            assert facet in new['accepted_cross_facets']
            interpretations = [f for f in new['current_facet_receiver_interpretations'] if f['facet_id'] == facet['facet_id']]
            assert len(interpretations) == 1
            interpretation = interpretations[0]
            assert interpretation['current_remaining_operand'] == remaining[facet['facet_id']]
            assert interpretation['current_interpretation_notes'] == facet['current_local_result']
            assert interpretation['full_raw_facet_preserved'] is True
            check_ref(interpretation['request_origin'])
            check_ref(interpretation['actual_current_receipt'])
    new_summary, new_variants, new_incidences = facet_summary(successor['questions'])
    assert incidences <= new_incidences
    assert all(objects <= new_variants[facet] for facet, objects in variants.items())
    assert new_summary['historical_facet_ids'] == 83
    assert new_summary['full_facet_object_variants'] == 127 and new_summary['parent_facet_incidences'] == 508
    assert new_summary['current_facet_ids'] == 41 and new_summary['pending_extension_ids'] == 6

    raw = (ROOT / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
    events = [json.loads(x) for x in raw.splitlines()]
    assert len(events) == 489 and events[425]['event'] == 'change'
    frozen_prefix = read('campaign-code/theory362/review/closure-integrity/opening-ledger-prefix426-v1.json')
    prefix = raw[:frozen_prefix['bytes']]
    assert sha256(prefix).hexdigest() == frozen_prefix['sha256']
    assert len(prefix.splitlines()) == 426 and prefix.endswith(b'\n')
    assert events[425] == frozen_prefix['last_change']
    assert sorted(events[425]['changes']['commitment_ids']) == sorted(parents)
    for ref in events[425]['evidence']:
        check_ref(ref)
    assert sha256(raw[:opening['opening_prefix']['bytes']]).hexdigest() == opening['opening_prefix']['sha256']
    later = events[426:]
    assert len(later) == 63 and {e['commitment_id'] for e in later} == set(parents)
    for e in later:
        old = parents[e['commitment_id']]
        assert e['event'] == 'attempt' and e['sequence'] > 426 and e['scope_id'] == opening['scope_id']
        assert e['question_addressed'] == old['question'] and e['completion_test_addressed'] == old['completion_test']
        assert e['outcome'] == 'partial' and e['adjudicated_by'] == 'root'
        assert e['changes'] == dict(lines=[], inputs=[], commitment_ids=[])
        assert e['atlas_disposition']['status'] == 'published'
        for ref in e['evidence']:
            check_ref(ref)
    check_ref(successor['opening_prefix'])

    receipt = read('campaign-code/theory362/postchange/receipt.json')
    assert receipt['status'] == 'PASS' and receipt['request_count'] == 144
    assert Counter(q['kind'] for q in receipt['requests']) == Counter(EXPECTED_KINDS)
    assert receipt['native_checker_calls'] == 0 and receipt['new_mathematical_discoveries_claimed'] is False
    assert receipt['actual_backend'] == 'theory362_live_search_current'
    check_ref(receipt['freeze'])
    for proposal, row in zip(frozen['requests'], receipt['requests'], strict=True):
        assert all(row[k] == v for k, v in proposal.items()), ('changed-frozen-proposal', proposal['id'])
        check_ref(row['raw'])
        saved = json.loads(gzip.decompress((ROOT / row['raw']['path']).read_bytes()))
        assert saved['request'] == proposal
        result = saved['result']
        zero_auto(result)
        assert result['question'] == proposal['query']
        assert result['current_root_adjudication'] == 'theory362-commitment-adjudication-v1.json'
        assert result['current_source_context_manifest'] == 'theory362-source-context-manifest-v1.json'
        assert result['literature_candidates']['native_checker_calls'] == 0
        assert result['global_coverage']['automatically_executable_records'] == 0
        boundary = result['continuation_authority_boundary']
        assert boundary['new_native_rules'] == 0 and boundary['written_recipes_are_native_ports'] is False
        if proposal['kind'] == 'parent':
            contexts = result['retained_question_context']['rows']
            assert len(contexts) == 1 and contexts[0]['commitment_id'] == proposal['id'][7:]
            original = parents[proposal['id'][7:]]
            for key in ('question', 'completion_test', 'original_registered_next_action'):
                assert contexts[0][key] == original[key]
            check_ref(contexts[0]['full_opening_record']['scope'])
        assert result['reviewed_external_source_candidates']['native_input_inferred'] is False
        if proposal['kind'] == 'external-source':
            assert len(result['reviewed_external_source_candidates']['portfolio']) == 4

    for ref in read('theory362-search-revision-dependencies.json')['pins']:
        check_ref(ref)
    cards = read('theory362-external-sourcecards-v1.json')
    assert len(cards['cards']) == 4 and cards['new_native_rules'] == 0
    assert cards['mirrored_corpus_counts_changed'] is False
    assert all(c['input_sort'] == 'SourceCard' and c['executable'] is False for c in cards['cards'])
    grammar = [json.loads(x)['payload'] for x in (ROOT / 'atlas-deltas/theory362/grammar.jsonl').read_text().splitlines()]
    assert len(grammar) == 11 and all(g['executor'] is None and g['semantic_executable'] is False for g in grammar)
    halo = read('halo-deltas/theory362/manifest.json')
    assert len(halo['clients']) == 4 and halo['hard_discharges'] == 0
    assert halo['standing_specifications_mutated'] is False and halo['native_inventory_and_callable_identities_unchanged'] is True
    for ref in halo['artifact_refs']:
        check_ref(ref)
    trajectory = read('campaign-code/theory362/trajectory/evaluation-v1.json')
    assert trajectory['automatic_atlas_mutation'] is False and trajectory['learned_policy'] is None
    assert trajectory['weights_written'] is False and trajectory['independent_training_effective_sample_size'] == 0
    assert trajectory['counts']['native_checker_calls'] == 0 and trajectory['counts']['native_rules_added'] == 0
    assert trajectory['counts']['all_canonical_records'] == 184 and trajectory['counts']['canonical_finite_action_steps'] == 32
    assert trajectory['hostile_abstention']['rejected_in_both_arms'] == 15
    trajectory_manifest = read('campaign-code/theory362/trajectory/manifest-v2.json')
    for ref in trajectory_manifest['artifacts']:
        check_ref(ref)
    zero_auto(successor)
    zero_auto(later)
    zero_auto(receipt)
    zero_auto(cards)
    zero_auto(grammar)
    zero_auto(halo)
    zero_auto(trajectory)
    commands = []
    for command, scope in [('validate', SUCCESSOR), ('closure', 'campaign-code/theory362/execution-scope-v2.json')]:
        process = subprocess.run(['python3', 'apoly/research_commitments.py', command, '--scope', scope], cwd=ROOT, text=True, capture_output=True)
        assert process.returncode == 0, (command, process.stdout, process.stderr)
        value = json.loads(process.stdout)
        assert value['status'] == 'PASS'
        commands.append(dict(command=command, scope=scope, result=value))
    return dict(successor_summary=new_summary, inherited_fields_preserved=fields,
                current_attempts_after_latest_change=63, latest_change_sequence=426,
                initial_426_event_prefix_preserved=True,
                request_kinds=EXPECTED_KINDS, actual_queries=144,
                automatic_promotions=0, newly_executable_recipes=0, commands=commands,
                checked_unique_digest_refs=len(checked_refs), full_parent_closures=0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', action='store_true')
    args = parser.parse_args()
    base = base_checks()
    name = 'prepare-receipt-v3.json' if args.prepare else 'independent-receipt-v1.json'
    value = dict(schema='Theory362IndependentCompleteContinuityAudit-v1',
                 created_utc=datetime.now(timezone.utc).isoformat(),
                 authority='Independent record, chronology and authority-boundary readback only; no mathematical promotion',
                 automatic_promotions=0, baseline=base[6],
                 inputs=[pin(p) for p in (OPEN, 'theory362-commitment-adjudication-v1.json',
                         'theory362-discovery-candidates-v2.json', 'campaign-code/theory362/finish_frontier.py',
                         'campaign-code/theory362/postchange/freeze.json')])
    if args.prepare:
        value.update(status='PREPARED', actual_successor_reviewed=False,
                     prepared_kind_counts=EXPECTED_KINDS, mathematical_source_replays=0,
                     historical_rolling_metadata_preserved_inline_by_root_script=True)
    else:
        value.update(status='PASS', actual_successor_reviewed=True, **final_checks(base))
    output(name, value)
    print(json.dumps({k:v for k,v in value.items() if k not in ('inputs', 'commands')}, sort_keys=True))


if __name__ == '__main__':
    main()
