"""Assemble private lossless continuity drafts; root binds final ledger/configs.

This script verifies literal conservation and coverage. It does not prove source
applicability, run native constructors, promote claims, or close commitments.
Only files below this directory are written. Run from any working directory.
"""
from __future__ import annotations

import argparse
import copy
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
BASE = 'campaign-code/theory370/'
SCOPE_PATH = BASE + 'execution-scope-v1.json'
INVENTORY_PATH = BASE + 'root/operative-inventory-v1.json'
SELECTED_PATH = BASE + 'root/selected-records-input-v1.json'
CACHE: dict[str, object] = {}
PINS: dict[str, dict] = {}


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def pin(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    label = str(p.relative_to(ROOT))
    if label not in PINS:
        raw = p.read_bytes()
        PINS[label] = dict(path=label, bytes=len(raw),
                           sha256=hashlib.sha256(raw).hexdigest())
    return dict(PINS[label])


def load(path):
    path = str(Path(path).relative_to(ROOT)) if Path(path).is_absolute() else str(path)
    if path not in CACHE:
        raw = (ROOT / path).read_bytes()
        CACHE[path] = json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
    return CACHE[path]


def fullref(path, pointer, value):
    return dict(manifest=pin(path), json_pointer=pointer,
                canonical_sha256=digest(value), full_record_preserved=True)


def resolve(ref):
    p = ref.get('manifest', ref)
    assert pin(p['path']) == p, p['path']
    value = load(p['path'])
    address = ref.get('json_pointer', '')
    for key in address.strip('/').split('/') if address.strip('/') else []:
        key = key.replace('~1', '/').replace('~0', '~')
        value = value[int(key)] if isinstance(value, list) else value[key]
    if 'canonical_sha256' in ref:
        assert digest(value) == ref['canonical_sha256'], (p['path'], address)
    return value


def decoded(value):
    if isinstance(value, str):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            pass
    return value


def write(name, value):
    p = HERE / name
    raw = canonical(value) + b'\n'
    assert len(raw) < 100_000_000, (name, len(raw))
    # These are private working drafts. Root freezes the authoritative successor.
    p.write_bytes(raw)
    return pin(p)


def review_pins(lane):
    names = {
        'analytic': ['review/analytic/advisory-manifest-v1.json',
                     'review/analytic/independent-review-v1.md',
                     'root/normal-CP-foundation-review-v1.json'],
        'geometry': ['review/geometry/advisory-v1.json',
                     'review/geometry/frozen-manifest-v1.json',
                     'review/geometry/skeptical-review-v1.md',
                     'review/geometry/independent-exact-receipt-v1.json'],
        'integral-history': ['review/integral-ats/advisory-manifest-v1.json',
                             'review/integral-ats/advisory-review-v1.md',
                             'review/integral-ats/independent-checks-v1.json'],
    }[lane]
    common = ['root/mathematical-adjudication-v1.md',
              'root/original-clock-receiver-qualification-v1.json']
    return [pin(BASE + p) for p in names + common if (ROOT / (BASE + p)).exists()]


def final_qualification_refs(lane):
    path, fields = {
        'analytic': (BASE + 'review/analytic/advisory-manifest-v1.json', ['findings', 'claim_reviews']),
        'geometry': (BASE + 'review/geometry/advisory-v1.json',
                     ['recommendations', 'source_quality_qualification', 'new_pending_lead']),
        'integral-history': (BASE + 'review/integral-ats/advisory-manifest-v1.json',
                             ['qualifications', 'ATS', 'coverage_authority'])}[lane]
    if not (ROOT / path).exists():
        return []
    d = load(path)
    return [fullref(path, '/' + k, d[k]) for k in fields]


def assemble(require_selected):
    scope = load(SCOPE_PATH)
    inventory = load(INVENTORY_PATH)
    assert resolve(inventory['complete_parent_scope']) == scope
    parents = {q['commitment_id']: q for q in scope['questions']}
    assert len(parents) == len(scope['questions']) == 63
    expected = {(r['commitment_id'], r['facet_id']): (i, r)
                for i, r in enumerate(inventory['incidences'])}
    assert len(expected) == len(inventory['incidences']) == 1229
    assert len({f for _, f in expected}) == 290
    old_inventory = load(inventory['original_inventory']['path'])
    assert pin(inventory['original_inventory']['path']) == inventory['original_inventory']
    assert inventory['incidences'][:1035] == old_inventory['incidences']

    assignments = {}
    assignment_manifest = load(BASE + 'root/assignment-manifest-v1.json')
    for p in assignment_manifest['assignments']:
        assert pin(p['path']) == p
        a = load(p['path'])
        assert resolve(a['scope']) == scope
        assert resolve(a['inventory']) == inventory
        assignments[a['lane']] = a
        for q in a['parents']:
            assert q == parents[q['commitment_id']]
        assert set(a['parent_ids']) == {q['commitment_id'] for q in a['parents']}
        assert set(a['facets']) == {r['facet_id'] for r in a['incidences']}
        for r in a['incidences']:
            assert r == expected[r['commitment_id'], r['facet_id']][1]
    parent_counter = Counter(p for a in assignments.values() for p in a['parent_ids'])
    binding_counter = Counter((r['commitment_id'], r['facet_id'])
                              for a in assignments.values() for r in a['incidences'])
    assert set(parent_counter) == set(parents) and set(parent_counter.values()) == {1}
    assert set(binding_counter) == set(expected) and set(binding_counter.values()) == {1}

    manifests = {
        'analytic': BASE + 'analytic/advisory-v1.json',
        'geometry': BASE + 'geometry/advisory-manifest-v1.json',
        'integral-history': BASE + 'integral-history/final-advisory-manifest-v3.json'}
    for path in manifests.values():
        assert load(path)['automatic_promotions'] == 0
        pin(path)

    rows, facets, actions = [], [], []

    def add(lane, b, f, bp, fp, feedback, probe, missing, execution_class):
        pair = b['commitment_id'], b['facet_id']
        index, original = expected[pair]
        q = parents[pair[0]]
        assert feedback and probe and missing, pair
        rows.append(dict(expected_inventory_index=index, index=index,
            lane=lane, commitment_id=pair[0], facet_id=pair[1],
            exact_original_binding=fullref(INVENTORY_PATH, '/incidences/' + str(index), original),
            literal_guard_sha256=digest(original['guards']),
            literal_remaining_operand_sha256=digest(original['remaining_operand']),
            original_question=q['question'], original_completion_test=q['completion_test'],
            full_binding_feedback=bp, full_individual_facet_feedback=fp,
            frozen_advisory_packet=pin(manifests[lane]),
            receiver_local_result=dict(frozen_packet_feedback=feedback,
                frozen_packet_feedback_must_be_read_with_qualifications=True,
                final_review_qualification_refs=final_qualification_refs(lane)),
            next_probe=probe, missing_operand=missing,
            execution_class=execution_class,
            prospective_original_constructor_executed=False,
            original_question_or_target_completed=False, full_parent_closed=False,
            source_target_mathematical_relevance_certified_by_coverage=False,
            source_receiver_guard_rule='Read the full frozen binding and facet packet with final receiver qualifications. A shared component is a new scoped pass; count coverage does not certify source applicability or target realization.',
            receiver_qualifications=review_pins(lane), automatic_promotions=0))

    ap = BASE + 'analytic/individual129-feedback-v1.json.gz'
    abp = BASE + 'analytic/all434-parent-facet-feedback-v1.json.gz'
    afs = load(ap)['facets']
    am = {f['facet_id']: (i, f) for i, f in enumerate(afs)}
    assert len(am) == len(afs) == 129 and set(am) == set(assignments['analytic']['facets'])
    for i, b in enumerate(load(abp)['receiver_incidence_feedback']):
        original = expected[b['commitment_id'], b['facet_id']][1]
        assert b['full_original_incidence'] == original
        assert b['full_original_guards_retained'] is True
        assert b['actual_original_pair_completion'] is False
        q = parents[b['commitment_id']]
        assert b['literal_parent_question'] == q['question']
        assert b['literal_parent_completion_test'] == q['completion_test']
        j, f = am[b['facet_id']]
        assert f['index'] == b['individual_facet_pass_ref']['index']
        assert f['actual_new_pass_or_prospective_probe'] and f['registered_missing_producer']
        assert f['broad_parent_closed'] is False and f['native_ports'] == 0
        add('analytic', b, f, fullref(abp, '/receiver_incidence_feedback/' + str(i), b),
            fullref(ap, '/facets/' + str(j), f),
            dict(binding=b['parent_receiver_interpretation'], individual=b['individual_new_feedback']),
            dict(current_scoped_pass=b['new_actual_or_prospective_test'],
                 next_original_receiver_probe=b['remaining_facet_producer']['next_actual_test']),
            dict(facet_producer=b['remaining_facet_producer'], parent=b['remaining_parent_operand']),
            f['target_execution'])
    for j, f in enumerate(afs):
        facets.append(dict(lane='analytic', facet_id=f['facet_id'],
                           full_individual_feedback=fullref(ap, '/facets/' + str(j), f)))

    gp = BASE + 'geometry/individual-feedback-v1.json'
    gfs = load(gp)['facets']
    assert len(gfs) == len({f['facet_id'] for f in gfs}) == 101
    assert {f['facet_id'] for f in gfs} == set(assignments['geometry']['facets'])
    for j, f in enumerate(gfs):
        assert f['prospective_missing_operand_probe_executed'] is False
        assert f['original_facet_completed'] is False
        assert f['all_broader_parents_pending'] is True
        assert f['new_source_or_changed_input_investigation'] and f['evidence']
        for k, b in enumerate(f['bindings']):
            original = expected[b['commitment_id'], b['facet_id']][1]
            assert resolve(b['exact_binding']) == original
            assert b['full_guards'] == decoded(original['guards'])
            assert b['full_remaining_operand'] == original['remaining_operand']
            assert b['prior_receiver'] == original['prior_receiver']
            assert resolve(b['full_original_parent']) == parents[b['commitment_id']]
            assert b['original_question'] == parents[b['commitment_id']]['question']
            assert b['original_completion_test'] == parents[b['commitment_id']]['completion_test']
            assert b['broader_parent_closed'] is False
            add('geometry', b, f, fullref(gp, f'/facets/{j}/bindings/{k}', b),
                fullref(gp, '/facets/' + str(j), f), b['receiver_local_new_mathematics'],
                b['actual_prospective_receiver_test'], b['original_missing_native_operand'],
                f['probe_execution_class'])
        facets.append(dict(lane='geometry', facet_id=f['facet_id'],
                           full_individual_feedback=fullref(gp, '/facets/' + str(j), f)))

    ip = BASE + 'integral-history/individual-investigations-and-bindings-v1.json.gz'
    it = load(ip)
    ifs = it['individual_facet_investigations']
    assert len(ifs) == len({f['facet_id'] for f in ifs}) == 163
    assert {f['facet_id'] for f in ifs} == set(assignments['integral-history']['facets'])
    for i, b in enumerate(it['exact_binding_feedback']):
        original = b['literal_incidence']
        assert original == assignments['integral-history']['incidences'][i]
        assert original == expected[original['commitment_id'], original['facet_id']][1]
        assert b['literal_incidence_canonical_sha256'] == digest(original)
        assert b['literal_guards_after'] == original['guards']
        assert b['literal_remaining_operand_after'] == original['remaining_operand']
        assert b['prior_receiver_after'] == original['prior_receiver']
        assert b['broader_parent_closed'] is False
        j = b['facet_investigation_index']; f = ifs[j]
        assert f['facet_id'] == original['facet_id'] and f['broader_parent_closed'] is False
        assert f['all_native_targets_executed'] is False
        application = b['receiver_specific_application']
        assert application['exact_original_parent_question'] == parents[original['commitment_id']]['question']
        assert application['exact_original_completion_test'] == parents[original['commitment_id']]['completion_test']
        add('integral-history', original, f, fullref(ip, '/exact_binding_feedback/' + str(i), b),
            fullref(ip, '/individual_facet_investigations/' + str(j), f),
            application['scoped_result'], application['new_attempt'],
            application['additional_remaining_operand'],
            f['disposition'] + '; unsupplied original/native targets remain prospective')
    for j, f in enumerate(ifs):
        facets.append(dict(lane='integral-history', facet_id=f['facet_id'],
                           full_individual_feedback=fullref(ip, '/individual_facet_investigations/' + str(j), f)))

    action_specs = [
        ('analytic', BASE + 'analytic/all12-source-action-feedback-v1.json',
         'source_action_feedback', 'full_original_action'),
        ('geometry', BASE + 'geometry/source-action-feedback-v1.json', 'actions', 'full_original_action'),
        ('integral-history', BASE + 'integral-history/source-action-test-feedback-v2.json',
         'actions', 'full_literal_source_action')]
    for lane, path, key, literalkey in action_specs:
        feedback = load(path)[key]
        original_actions = assignments[lane]['source_actions']
        assert len(feedback) == len(original_actions)
        for i, (f, a) in enumerate(zip(feedback, original_actions)):
            assert f[literalkey] == (a['literal_action'] if lane == 'geometry' else a)
            assert a['literal_action'] in parents[a['parent']]['accepted_pending_source_actions_from_theory368']
            if lane == 'analytic':
                result, probe, missing = f['new_receiver_feedback'], f['new_source_and_construction_pass'], f['remaining_actual_producer']
                assert f['full_original_target_completed'] is False
            elif lane == 'geometry':
                result, probe = f['new_source_or_changed_input_mathematical_pass'], f['prospective_original_receiver_probe']
                missing = dict(original_receiver_probe=f['prospective_original_receiver_probe'],
                    exact_registered_missing_operand=parents[a['parent']]['exact_missing_operand'],
                    full_current_parent_remaining_operand=parents[a['parent']]['current_parent_remaining_operand'],
                    literal_source_action_guard_and_falsifier=fullref(path, '/' + key + '/' + str(i) + '/' + literalkey, f[literalkey]))
                assert f['actual_original_receiver_execution'] is False
            else:
                result, probe, missing = f['result'], f['new_operand'], f['remaining_operand']
                assert f['broader_parent_closed'] is False
            assert result and probe and missing
            actions.append(dict(lane=lane, parent=a['parent'], lane_source_action_index=i,
                literal_original_action=fullref(BASE + f'root/assignment-{lane}-v1.json', '/source_actions/' + str(i), a),
                full_individual_feedback=fullref(path, '/' + key + '/' + str(i), f),
                receiver_local_result=result, new_pass_or_prospective_probe=probe,
                missing_operand=missing, original_source_action_pending=True,
                original_source_action_executed_by_assembly=False,
                source_target_mathematical_relevance_certified_by_coverage=False,
                automatic_promotions=0))
    assert len(actions) == 46
    actionkeys = [(a['parent'], digest(a['literal_action'])) for x in assignments.values() for a in x['source_actions']]
    assert len(set(actionkeys)) == len(actionkeys) == 46
    assert sum(len(q['accepted_pending_source_actions_from_theory368']) for q in scope['questions']) == 46

    rows.sort(key=lambda r: r['expected_inventory_index'])
    assert [r['expected_inventory_index'] for r in rows] == list(range(1229))
    actual = Counter((r['commitment_id'], r['facet_id']) for r in rows)
    assert actual == binding_counter
    assert len({r['facet_id'] for r in rows}) == 290
    assert len(facets) == 393 and len({r['facet_id'] for r in facets}) == 290
    assert Counter(r['lane'] for r in rows) == Counter({'analytic': 434, 'geometry': 323, 'integral-history': 472})

    parent_rows = []
    for i, q in enumerate(scope['questions']):
        cid = q['commitment_id']; passes = [r for r in rows if r['commitment_id'] == cid]
        assert passes
        parent_rows.append(dict(commitment_id=cid,
            full_original_parent=fullref(SCOPE_PATH, '/questions/' + str(i), q),
            original_question=q['question'], original_completion_test=q['completion_test'],
            current_pending_original_operand=q['current_parent_remaining_operand'],
            original_next_action=q['next_action'],
            current_pass_inventory_indices=[r['expected_inventory_index'] for r in passes],
            actual_new_advisory_pass_count=len(passes),
            broader_parent_pending=True, full_parent_closed=False, automatic_promotions=0))
    coverage = dict(schema='Theory370CompleteReceiverCoverageDraft-v1', status='PRIVATE-DRAFT-ROOT-ADJUDICATION-REQUIRED',
        scope=pin(SCOPE_PATH), operative_inventory=pin(INVENTORY_PATH),
        assignment_manifest=pin(BASE + 'root/assignment-manifest-v1.json'),
        rows=rows, parent_rows=parent_rows, distinct_facet_passes=facets, source_action_rows=actions,
        counts=dict(parents=63, distinct_facets=290, lane_individual_facet_passes=393,
                    exact_bindings=1229, source_actions=46),
        literal_conservation_verified=True, mathematical_relevance_certified_by_counts=False,
        native_constructors_executed_by_assembly=False, broad_parent_closures=0, automatic_promotions=0)
    coverage_pin = write('complete-receiver-coverage-draft-v1.json', coverage)
    conservation = dict(schema='Theory370IndependentLiteralCoverageConservation-v1', status='PASS',
        scope=pin(SCOPE_PATH), inventory=pin(INVENTORY_PATH), coverage_draft=coverage_pin,
        complete_documents_read_and_compared=[pin(p) for p in [SCOPE_PATH, INVENTORY_PATH,
            *[BASE + f'root/assignment-{l}-v1.json' for l in assignments], *manifests.values(), ap, abp, gp, ip,
            *[s[1] for s in action_specs]]],
        disjoint_complete_parent_sets={l: a['parent_ids'] for l, a in assignments.items()},
        exact_binding_counts_by_lane=dict(Counter(r['lane'] for r in rows)),
        distinct_facet_counts_by_lane={l: len(a['facets']) for l, a in assignments.items()},
        complete_scope_interpretation_occurrences=sum(len(q['current_facet_receiver_interpretations']) for q in scope['questions']),
        inherited_historical_1508_variant_floor_preserved_by_entire_scope=True,
        all_current_literal_guard_remaining_and_prior_receiver_fields_preserved=True,
        all_original_questions_completion_tests_and_source_actions_preserved=True,
        original1035_incidence_prefix_preserved=True, missing_bindings=[], extra_bindings=[], duplicate_bindings=[],
        substantive_feedback_present_for_each_binding=True, source_action_count=46,
        mathematical_soundness_decided_by_this_checker=False, original_target_execution_claimed=False,
        broader_parent_closures=0, automatic_promotions=0)
    write('coverage-conservation-receipt-v1.json', conservation)

    selected_file = ROOT / SELECTED_PATH
    if not selected_file.exists():
        if require_selected:
            raise RuntimeError('Root selected-records-input-v1.json is required before successor drafting.')
        write('advisory-v1.json', dict(schema='Theory370ContinuityAssemblyAdvisory-v1',
            status='COVERAGE-PASS-SUCCESSOR-AWAITS-ROOT-SELECTED-RECORDS',
            coverage_draft=coverage_pin, root_selected_input_required=SELECTED_PATH,
            automatic_promotions=0))
        print(json.dumps(dict(status='COVERAGE-PASS-SUCCESSOR-NOT-FROZEN', parents=63, facets=290, bindings=1229, source_actions=46)))
        return

    selected = load(SELECTED_PATH)
    assert all(final_qualification_refs(lane) for lane in assignments), 'All final skeptical reviews must exist.'
    records = selected['records']
    assert selected['automatic_promotions'] == 0
    assert len({r['id'] for r in records}) == len(records)
    assert all(set(r['parents']) <= set(parents) for r in records)
    assert all(r['parents'] for r in records)
    assert all(r['automatic_promotions'] == 0 and r['full_parent_closed'] is False for r in records)
    assert all(r['original_completion_tests_pending'] is True for r in records)
    assert not {r['id'] for r in records} & {f for _, f in expected}
    original_pairs = set(expected)
    new_pairs = {(p, r['id']) for r in records for p in r['parents']}
    assert not new_pairs & original_pairs
    assert len(new_pairs) == sum(len(set(r['parents'])) for r in records)
    draft = copy.deepcopy(scope)
    dparents = {q['commitment_id']: q for q in draft['questions']}
    for i, q in enumerate(draft['questions']):
        for field in ['whole_original_parent_record_from_theory370_opening',
                      'complete_theory370_new_discovery_questions',
                      'accepted_actual_math_facets_from_theory370',
                      'actual_theory370_advisory_receiver_pass_refs',
                      'prospective_theory370_next_probe_handoff']:
            assert field not in q
        q['whole_original_parent_record_from_theory370_opening'] = fullref(SCOPE_PATH, '/questions/' + str(i), parents[q['commitment_id']])
        q['complete_theory370_new_discovery_questions'] = []
        q['accepted_actual_math_facets_from_theory370'] = []
        q['actual_theory370_advisory_receiver_pass_refs'] = [
            fullref(coverage_pin['path'], '/rows/' + str(r['index']), r)
            for r in rows if r['commitment_id'] == q['commitment_id']]
        q['prospective_theory370_next_probe_handoff'] = [
            dict(facet_id=r['facet_id'], next_probe=copy.deepcopy(r['next_probe']),
                 exact_missing_operand=copy.deepcopy(r['missing_operand']),
                 original_target_executed=False, full_binding_feedback=r['full_binding_feedback'])
            for r in rows if r['commitment_id'] == q['commitment_id']]

    new_expected = []
    pending_ids = []
    for i, r in enumerate(records):
        ref = fullref(SELECTED_PATH, '/records/' + str(i), r)
        if r['record_kind'] == 'pending-question':
            pending_ids.append(r['id'])
        for cid in sorted(set(r['parents'])):
            q = dparents[cid]
            context = dict(facet_id=r['id'], explicit_prospective_request=r['remaining_operand'],
                current_remaining_operand=copy.deepcopy(r['remaining_operand']),
                literal_registered_guards=copy.deepcopy(r['guards']),
                literal_registered_completion_test=r['remaining_operand'],
                scope_of_completed_local_result=r['statement'] if r['record_kind'] == 'scoped-result' else None,
                pending_question_statement=r['statement'] if r['record_kind'] == 'pending-question' else None,
                full_raw_facet_preserved=True, full_literal_root_selected_record=copy.deepcopy(r),
                full_root_selected_record_ref=ref,
                original_parent_question=q['question'], original_parent_completion_test=q['completion_test'],
                authority_class=r['authority_class'], record_kind=r['record_kind'],
                source_or_written_authority_is_not_native_execution=True,
                original_facet_or_broader_parent_closed=False, prospective_original_constructor_executed=False,
                semantic_executable=False, native_receiver_inferred=False,
                root_finalization_pending=True, automatic_promotions=0)
            j = len(q['current_facet_receiver_interpretations'])
            q['current_facet_receiver_interpretations'].append(context)
            q['complete_theory370_new_discovery_questions'].append(dict(
                facet_id=r['id'], question=r['remaining_operand'], completion_test=r['remaining_operand'],
                guards=copy.deepcopy(r['guards']), full_literal_root_selected_record=copy.deepcopy(r),
                full_root_selected_record_ref=ref, status='pending', broader_parent_status='pending',
                original_parent_question=q['question'], original_parent_completion_test=q['completion_test'],
                local_example_closes_broader_parent=False, automatic_promotions=0))
            q['accepted_actual_math_facets_from_theory370'].append(dict(
                facet_id=r['id'], authority_class=r['authority_class'], record_kind=r['record_kind'],
                local_result_claimed=r['record_kind'] == 'scoped-result',
                full_literal_root_selected_record=copy.deepcopy(r), full_root_selected_record_ref=ref,
                full_parent_closed=False, root_finalization_pending=True,
                status='root-selected-awaiting-final-publication-and-handoff', automatic_promotions=0))
            new_expected.append(dict(expected_inventory_index=1229 + len(new_expected),
                commitment_id=cid, facet_id=r['id'], guards=copy.deepcopy(r['guards']),
                remaining_operand=copy.deepcopy(r['remaining_operand']),
                draft_receiver_json_pointer=f"/questions/{list(dparents).index(cid)}/current_facet_receiver_interpretations/{j}",
                full_root_selected_record_ref=ref, original_target_execution_claimed=False))

    new_top = dict(
        complete_theory370_new_discovery_catalog=dict(root_selected_input=pin(SELECTED_PATH),
            all_full_root_selected_records=copy.deepcopy(records), total_records=len(records),
            scoped_result_records=sum(r['record_kind'] == 'scoped-result' for r in records),
            pending_question_records=len(pending_ids), pending_question_ids=pending_ids,
            new_distinct_facets=len(records), new_parent_facet_bindings=len(new_pairs),
            literal_parent_arrays_preserved=True, operative_binding_rule='One binding per distinct (record id,parent id); sorted set for execution index only.',
            all_original_parent_tests_pending=True, automatic_promotions=0),
        actual_theory370_complete_advisory_coverage_draft=coverage_pin,
        theory370_lossless_successor_draft_recipe=dict(original_execution_scope=pin(SCOPE_PATH),
            inherited_all_fields_equal_or_interpretation_array_prefix_equal=True,
            all4141_inherited_interpretation_occurrences_preserved=True,
            historical1508_variant_floor_preserved=True, original46_source_action_arrays_unchanged=True,
            one_complete_context_per_root_selected_record_parent_binding=True,
            root_finalization_pending=True, actual_new_ledger_count=None, actual_new_ledger_prefix=None,
            actual_final_search_configuration=None, actual_final_manual=None,
            actual_clean_closure_or_successor_execution_claimed=False, automatic_promotions=0),
        draft_successor_metadata_from_theory370=dict(status='PRIVATE-DRAFT-ROOT-FINALIZATION-PENDING',
            intended_successor_campaign='Theory371', intended_public_successor_path='planning/after-theory370/scope-v1.json',
            inherited_top_level_scope_metadata_is_historical=True,
            root_must_bind_actual_final_ledger_configuration_and_manual=True,
            original_parents=63, inherited_distinct_facets=290, inherited_exact_bindings=1229,
            expected_distinct_facets=290 + len(records), expected_exact_bindings=1229 + len(new_pairs),
            root_selected_record_count=len(records), actual_pending_question_count=len(pending_ids),
            actual_pending_question_ids=pending_ids, automatic_promotions=0))
    assert not set(new_top) & set(draft)
    draft.update(new_top)
    # Independently reconstruct each inherited parent and the top-level field view.
    for i, before in enumerate(scope['questions']):
        after = draft['questions'][i]
        assert before['commitment_id'] == after['commitment_id']
        for k, v in before.items():
            assert (after[k][:len(v)] == v) if k == 'current_facet_receiver_interpretations' else (after[k] == v), (before['commitment_id'], k)
    for k, v in scope.items():
        if k != 'questions':
            assert draft[k] == v, k
    context_pairs = [(q['commitment_id'], f['facet_id']) for q, before in zip(draft['questions'], scope['questions'])
                     for f in q['current_facet_receiver_interpretations'][len(before['current_facet_receiver_interpretations']):]]
    assert len(context_pairs) == len(set(context_pairs)) == len(new_pairs)
    assert set(context_pairs) == new_pairs
    successor_pin = write('successor-draft-v1.json', draft)
    write('expected-inventory-index-v1.json', dict(schema='Theory370SuccessorExpectedInventoryIndex-v1',
        status='PRIVATE-DRAFT-ROOT-FINALIZATION-PENDING', original_inventory=pin(INVENTORY_PATH),
        successor_draft=successor_pin, exact_original_incidence_prefix=copy.deepcopy(inventory['incidences']),
        appended_expected_incidences=new_expected, expected_parent_count=63,
        expected_distinct_facets=290 + len(records), expected_exact_bindings=1229 + len(new_pairs),
        original_prefix_preserved=True, automatic_promotions=0))
    successor_receipt = dict(schema='Theory370LosslessSuccessorDraftConservation-v1', status='PASS',
        original_scope=pin(SCOPE_PATH), successor_draft=successor_pin,
        root_selected_input=pin(SELECTED_PATH), parents=63,
        inherited_interpretation_occurrences=4141, inherited_all_fields_and_array_prefixes_preserved=True,
        all_original_completion_tests_questions_remaining_operands_guards_and_source_actions_preserved=True,
        selected_full_record_context_count=len(new_pairs), selected_record_count=len(records),
        actual_pending_question_count=len(pending_ids), actual_pending_question_ids=pending_ids,
        expected_distinct_facets=290 + len(records), expected_exact_bindings=1229 + len(new_pairs),
        missing_or_duplicate_new_contexts=[], root_finalization_pending=True,
        mathematical_soundness_decided_by_this_checker=False, native_target_execution_claimed=False,
        broader_parent_closures=0, automatic_promotions=0)
    write('successor-conservation-receipt-v1.json', successor_receipt)
    write('advisory-v1.json', dict(schema='Theory370ContinuityAssemblyAdvisory-v1',
        status='COMPLETE-PRIVATE-DRAFT-ROOT-FINALIZATION-PENDING', coverage_draft=coverage_pin,
        successor_draft=successor_pin, selected_record_count=len(records),
        actual_pending_question_count=len(pending_ids), actual_pending_question_ids=pending_ids,
        recurrent_lane_evidence_is_advisory=True, source_target_relevance_not_certified_by_counts=True,
        actual_ledger_configuration_manual_binding_pending=True, native_target_execution_claimed=False,
        automatic_promotions=0))
    print(json.dumps(dict(status='PRIVATE-DRAFT-COMPLETE', parents=63, inherited_facets=290,
        inherited_bindings=1229, source_actions=46, selected_records=len(records),
        pending_questions=len(pending_ids), expected_facets=290 + len(records),
        expected_bindings=1229 + len(new_pairs), draft_bytes=successor_pin['bytes'])))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--require-selected', action='store_true')
    assemble(parser.parse_args().require_selected)
