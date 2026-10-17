#!/usr/bin/env python3
"""Independent exact-reference reconstruction; outputs only this review directory."""
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import gzip
import json

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
ENGINEERING = OWN.parent / 'opening-engineering'
CACHE, PINS = {}, {}

def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=path.relative_to(ROOT).as_posix(), bytes=len(raw), sha256=sha256(raw).hexdigest())

def checked(p):
    path = p['path']
    if path not in CACHE:
        assert pin(ROOT / path) == p, 'Changed exact input: ' + path
        raw = (ROOT / path).read_bytes()
        CACHE[path] = json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
        PINS[path] = p
    assert PINS[path] == p
    return CACHE[path]

def read(path):
    return checked(pin(path))

def resolve(r):
    result = checked(r['manifest'])
    for token in r['json_pointer'].split('/')[1:]:
        key = token.replace('~1', '/').replace('~0', '~')
        result = result[int(key)] if isinstance(result, list) else result[key]
    return result

def inherited(r, depth=0):
    assert depth < 64
    d = resolve(r)
    if 'exact_inherited_test' in d and 'overrides' in d:
        return dict(inherited(d['exact_inherited_test'], depth + 1), **d['overrides'])
    return dict(d)

def identity(r):
    return tuple(r[k] for k in ['commitment_id', 'facet_id', 'current_array_index'])

def run():
    prep = read(OWN / 'preparation-review-v2.json')
    for p in [prep['implementation'], prep['configuration']]:
        assert pin(ROOT / p['path']) == p
    cfg = checked(prep['configuration'])
    coverage_pin = pin(ENGINEERING / 'projection-v1/coverage-v1.json')
    coverage = checked(coverage_pin)
    assert coverage['status'] == 'PASS-PREPARATION-ONLY'
    assert all(coverage[k] == prep[k] for k in ['implementation', 'configuration'])
    scope_pin = coverage['scope']
    assert scope_pin == dict(path='planning/after-theory431/scope-v1.json', bytes=519792,
                            sha256='9fdd16daa0aed9643fe3daf75251013d7d7bc5c53e168e9490c6a4f0d5128b1e')
    scope = checked(scope_pin)
    assert scope['campaign'] == 'Theory432' and scope['campaign_opened'] is False and scope['successor_opened'] is False
    assert scope['root_finalization_pending'] is False and scope['complete_successor_freeze_pending'] is False
    assert scope['completed_campaigns'] == [428, 429, 430, 431] and scope['authorized_campaigns'] == list(range(428, 434))
    assert scope['campaign_index'] == 5 and scope['goal_complete'] is False
    assert coverage['counts'] == scope['counts'] == scope['actual_final_successor_counts']
    ins = scope['complete_current_inputs']
    for value in ins.values():
        for p in value if isinstance(value, list) else [value]:
            checked(p)
    for p in scope['mandatory_successor_addenda']:
        checked(p)
    assert scope['current_search_configuration'] == pin(ROOT / 'theory431-search-current-v1.json')
    assert scope['current_manual'] == pin(ROOT / 'theory431-search-manual-v1.md')
    assert ins['portfolio']['path'].startswith('campaign-code/theory431/publication-engineering/assembled-v3/')
    assert ins['root_publication_admission'] == pin(ROOT / 'campaign-code/theory431/root/publication-admission-v2.json')
    publication = checked(ins['root_publication_admission'])
    assert publication['root_adjudicated'] is True and publication['automatic_promotions'] == 0
    for p in [scope['current_search_configuration'], scope['current_manual'], scope['current_execution_test_materializer']]:
        assert pin(ROOT / p['path']) == p
        PINS[p['path']] = p
    manifest = checked(scope['opening_prefix']['manifest'])
    assert scope['opening_prefix']['events'] == scope['opening_event_count'] == manifest['logical']['events'] == 5030
    completed = checked(ins['current_completed_scoped_operands'])
    assert len(completed['rows']) == coverage['current_completed_scoped_operands'] == cfg['completed_scoped_operands'] == 223
    assert completed['root_adjudicated'] is True and completed['new_rows_are_proposed_until_root_admission'] is False
    assert ins['current_completed_scoped_operands'] == scope['completed_scoped_operand_metadata']
    quals = checked(ins['current_qualifications'])
    assert quals['current_completed_scoped_operands'] == ins['current_completed_scoped_operands']
    assert len(quals['qualifications']) == scope['counts']['qualifications'] == 1027
    records = checked(quals['current_selection'])['records']
    assert len(records) == len({r['id'] for r in records}) == scope['counts']['current_records'] == 39
    assert all(q.get('current_completion_precedence', ins['current_completed_scoped_operands']) ==
               ins['current_completed_scoped_operands'] for q in quals['qualifications'])
    portfolio = checked(ins['portfolio'])
    questions = checked(ins['new_discovery_handoff'])['questions']
    by_question = {q['id']: q for q in questions}
    assert len(by_question) == len(questions) == 1532
    assert set(prep['new431_question_ids']) <= set(by_question) and len(prep['new431_question_ids']) == 48
    assert all(by_question[qid]['question_closed'] is False for qid in prep['new431_question_ids'])
    bindings = checked(ins['complete_binding_handoff'])['rows']
    sources = checked(ins['source_consumer_probes'])['rows']
    discussions = checked(ins['mandatory_discussion_consumer_results'])['rows']
    assert len(bindings) == 2272 and len({r['facet_id'] for r in bindings}) == 557
    assert len(checked(ins['complete_literal_variants'])['rows']) == 601
    contexts = checked(scope['current_context_projection']['original_complete_context_inventory'])['contexts']
    assert len(contexts) == 5353 and len({n for r in bindings for n in r['all_context_indices']}) == 5067
    seen = {k: [] for k in ['tests', 'bindings', 'sources', 'discoveries', 'discussion']}
    role_counts, all_tests, cm_roles, completed_consumers = {}, {}, {}, []
    fields = ['question_closed', 'successor_research_mode', 'scoped_completion', 'reopening_conditions', 'latest_reopening']
    assert set(coverage['outputs']) == set(cfg['role_schedules'])
    for role, view_pin in coverage['outputs'].items():
        view = checked(view_pin)
        ordinals = checked(cfg['role_schedules'][role])['ordinals']
        assert view['role'] == role and view['campaign'] == 432 and view['scope'] == scope_pin
        assert view['configuration'] == prep['configuration'] and view['campaign_opened'] is False and view['automatic_promotions'] == 0
        assert view['ordinals'] == ordinals == [t['ordinal'] for t in view['tests']]
        assert view['current_complete_inputs'] == ins and view['completed_scoped_operands'] == ins['current_completed_scoped_operands']
        assert view['mandatory_addenda'] == scope['mandatory_successor_addenda']
        for t in view['tests']:
            n = t['ordinal']; occurrence = portfolio['test_occurrences'][n-1]
            assert resolve(t['exact_current_occurrence']) == occurrence and t['exact_historical_test'] == occurrence['exact_inherited_test']
            full = dict(inherited(occurrence['exact_inherited_test']), **occurrence['overrides'])
            assert all(t[k] == full[k] for k in t if k not in ['exact_current_occurrence', 'exact_historical_test'])
            assert full['completed_scoped_operands'] == ins['current_completed_scoped_operands']
            assert full['current_guards'] == full['guards'] == full['inherited_guards']
            seen['tests'].append(n); all_tests[n] = t
        for r in view['literal_obligations']:
            binding, route = resolve(r['current_binding']), resolve(r['current_routing'])
            assert identity(r) == identity(binding) == identity(route)
            assert all(r[k] == binding[k] and r[k] is not None for k in ['exact_original_question', 'exact_original_completion'])
            seen['bindings'].append(identity(r))
        for r in view['current_source_consumers']:
            current, source = resolve(r['current']), resolve(r['exact_source'])
            keys = ['source_kind', 'source_id', 'consumer_test_ordinal']
            assert r['consumer_test_ordinal'] in ordinals and all(r[k] == current[k] for k in keys)
            assert source['source_action_ordinal' if r['source_kind'] == 'literal' else 'id'] == r['source_id']
            seen['sources'].append(tuple(r[k] for k in keys))
        closed_ids, open_ids, closed_rows = set(), set(), 0
        for r in view['current_discovery_consumers']:
            q = resolve(r['exact_question']); n = r['consumer_test_ordinal']
            assert q == by_question[r['discovery_id']] and n in ordinals and n in q['tests']
            assert resolve(r['current']) == q['declared_primary_next_questions_by_consumer'][str(n)]
            for field in fields:
                expected = q.get(field)
                if field == 'successor_research_mode' and field not in q:
                    assert q['question_closed'] is False
                    expected = 'pending-substantive-pass'
                assert field in r and r[field] == expected
            assert r['pending_substantive_pass_required'] is (not q['question_closed']) and r['completed_history_replay_required'] is False
            if q['question_closed']:
                closed_ids.add(q['id']); closed_rows += 1; completed_consumers.append((q['id'], n))
                assert resolve(q['scoped_completion'])['id'] == q['id']
                assert q['automatic_reopening'] is False and bool(q['reopening_conditions'])
                assert q.get('full_parent_closed', False) is False and q.get('broader_parent_closed', False) is False
            else:
                open_ids.add(q['id'])
            if q['id'] == 't430-original-doubled-carrier-CM15-direction':
                assert q['question_closed'] is False
                cm_roles.setdefault(role, []).append(n)
            seen['discoveries'].append((q['id'], n))
        assert view['discovery_lifecycle_counts'] == dict(historical_question_total=len(closed_ids|open_ids),
            active_pending_questions=len(open_ids), completed_scoped_questions=len(closed_ids),
            completed_question_consumers=closed_rows, active_pending_question_consumers=len(view['current_discovery_consumers'])-closed_rows)
        for r in view['current_discussion_consumers']:
            current = resolve(r['current']); keys = ['persistent_question_id', 'consumer_test_ordinal']
            assert r['consumer_test_ordinal'] in ordinals and all(r[k] == current[k] for k in keys)
            seen['discussion'].append(tuple(r[k] for k in keys))
        role_counts[role] = {k: len(view[k]) for k in coverage['role_counts'][role]}
        assert role_counts[role] == coverage['role_counts'][role]
    assert sorted(seen['tests']) == list(range(1, 90))
    assert set(seen['bindings']) == {identity(r) for r in bindings}
    expected_sources = {(r['source_kind'], r['source_id'], r['consumer_test_ordinal']) for r in sources}
    expected_discoveries = {(q['id'], n) for q in questions for n in q['tests']}
    expected_discussions = {(r['persistent_question_id'], r['consumer_test_ordinal']) for r in discussions}
    for k, expected in [('sources', expected_sources), ('discoveries', expected_discoveries), ('discussion', expected_discussions)]:
        assert len(seen[k]) == len(set(seen[k])) == len(expected) and set(seen[k]) == expected
    assert len(expected_sources) == 2142 and len({r[:2] for r in expected_sources}) == 259
    assert {k: sorted(v) for k,v in cm_roles.items()} == {'root':[83,88,89], 'geometry':[17,68], 'integral-history':[38,60]}
    expected_completed = {(qid, n) for qid, ns in prep['completed_local_questions'].items() for n in ns}
    assert set(completed_consumers) == expected_completed and len(completed_consumers) == 8
    assert coverage['discovery_lifecycle_counts'] == dict(historical_question_total=1532, active_pending_questions=1529,
        completed_scoped_questions=3, active_pending_question_consumers=9328, completed_question_consumers=8)
    assert coverage['union_counts'] == dict(binding=2272, source=2142, discovery=9336, discussion=54)
    # New completed local operands govern only exact superseded clauses; old
    # compound text is retained verbatim, not rewritten to appear retrospective.
    cmid='t431-root-DGR-explicit-flex-elliptic-maps'
    dgr=next(r for r in completed['rows'] if r['operand']==cmid)
    assert dgr['consumer_test_ordinals']==[83,88,89] and dgr['full_parent_closed'] is False
    assert 'supplied' in dgr['current_remaining_obligation'] and 'old Jac(C)' in dgr['current_remaining_obligation']
    completed_ids={r['operand'] for r in completed['rows']}
    assert len(completed_ids)==223 and {r['id']for r in records}<=completed_ids
    publicpin=scope['current_public_execution_completion']['final_public_validation'];assert publicpin==scope['current_public_execution_input_qualification'];public=checked(publicpin)
    assert public['status']in ['PASS','PASS-WITH-EXPLICIT-GUARDS'] and public['automatic_promotions']==0
    for n in [83,88,89]:
        t=all_tests[n]
        assert resolve(t['exact_current_occurrence'])['overrides']['completed_scoped_operands']==ins['current_completed_scoped_operands']
        assert any('completed-scoped operand metadata supersedes' in g for g in t['current_guards'])
        assert any(resolve(r)['id']==cmid for r in t['current_qualified_producers'])
    assert resolve(all_tests[87]['exact_current_occurrence'])['overrides']['completed_scoped_operands']==ins['current_completed_scoped_operands']
    for name, p in PINS.items():
        assert pin(ROOT/name) == p, 'Input changed during review: ' + name
    return dict(schema='Theory432IndependentActualOpeningProjectionReview-v1', status='PASS-WITH-EXPLICIT-GUARDS',
        independent_of_implementation_author=True, implementation=prep['implementation'], configuration=prep['configuration'],
        prior_preparation_review=pin(OWN/'preparation-review-v2.json'), reviewer_program=pin(Path(__file__)),
        scope=scope_pin, coverage=coverage_pin, role_counts=role_counts,
        unique_counts={k:len(set(v)) for k,v in seen.items()}, lifecycle=coverage['discovery_lifecycle_counts'],
        required_direct_fields=fields, current_search_configuration=scope['current_search_configuration'],
        current_manual=scope['current_manual'], current_completed_scoped_operands=ins['current_completed_scoped_operands'],
        completed_operand_count=223, current_record_count=39, qualification_count=1027,
        new431_question_count=48, CM15_consumer_roles=cm_roles, completed_consumers=sorted(completed_consumers),
        DGR_precedence_review=dict(completed_operand=dgr['operand'], consumers=[83,88,89],
            stale_compound_prose_retained=True, exact_metadata_supersession_verified=True,
            completed_metadata_pin=ins['current_completed_scoped_operands'], current_public_execution_completion=publicpin, public_completion_carried_in_every_role_via_exact_scope_reference=True, public_completion_flattened_as_direct_role_field=False),
        inputs=sorted(PINS.values(),key=lambda p:p['path']), automatic_promotions=0, root_adjudicated=False,
        actual_opening_or_installation_performed=False, mathematical_replay_performed=False,
        mathematical_execution_credit=0, paper_to_execution_credit=0,
        effort=dict(campaign=432, measurement='Retrospective bounded active-review estimate; no CPU/waiting credit',
            substantive_review_units=7, protected_paper_to_execution_units=0, charged_to_Theory431=False),
        explicit_guards=[
            'Actual frozen432projection independently reconstructed from the closed431scope; no canonical opening or installation is performed by this review.',
            'Root must separately admit clean baseline, same active enclosing goal, fresh blind evidence, prospective contract and exact staged installation.',
            'Historical next-test prose remains verbatim. Direct223completed operand metadata, current root receiver qualifications and current public-execution completion supersede only the exact completed chosen CM3-to-Prym and431runtime missing clauses. Old full-Jacobian basis, surface coordinates, O(D) and broader original interfaces remain pending.',
            'Three scoped completed questions/eightconsumers stay closed with watched reopening. All seven CM15 consumers occur exactly once; no broader parent closes.',
            'The targeted-control historical4966prefix is an intentional hostile fixture. Actual432projection and closed431scope bind5030events.',
            "Public-execution completion remains reachable through every role's exact full scope pin; it is not a flattened role-view field. Root should explicitly pass the scope's current_public_execution_input_qualification in research assignments, especially87. This is a bounded exact-reference/configuration review, with no unrelated replay, new source reading or mathematical promotion." ])

if __name__ == '__main__':
    result = run()
    output = OWN/'actual-projection-review-v4.json'
    raw = (json.dumps(result,indent=2,sort_keys=True)+'\n').encode()
    assert not output.exists() or output.read_bytes() == raw
    if not output.exists(): output.write_bytes(raw)
    print(json.dumps(pin(output)))
