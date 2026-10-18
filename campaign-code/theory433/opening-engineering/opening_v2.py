#!/usr/bin/env python3
"""Configured, exact-reference opening over reviewed materializer/ledger APIs.

Projection is read-only research preparation. Prepare writes an immutable preview;
install additionally requires root's admission of that exact preview. Neither
operation updates the frontier, atlas, grammar, search aliases, or mathematics.
"""
import argparse
import copy
from hashlib import sha256
import importlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent.relative_to(ROOT).as_posix() + '/'
SELF = OWN + 'opening_v2.py'
CONFIG = OWN + 'configuration-v1.json'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def bootstrap():
    cfg = json.loads((ROOT / CONFIG).read_text())
    require(cfg['schema'] == 'CampaignOpeningConfiguration-v1' and
            cfg['automatic_promotions'] == 0, 'Configuration authority/schema')
    for p in cfg['dependencies']:
        raw = (ROOT / p['path']).read_bytes()
        require(len(raw) == p['bytes'] and sha256(raw).hexdigest() == p['sha256'],
                'Changed reviewed dependency: ' + p['path'])
    sys.path.insert(0, str(ROOT / cfg['module_directory']))
    common = importlib.import_module('common_v1')
    require(common.ROOT == ROOT, 'Materializer repository root differs')
    global Store, pin, ref, canonical, location, materialize_tests, L, C
    Store, pin, ref = common.Store, common.pin, common.ref
    canonical, location = common.canonical, common.location
    materialize_tests = importlib.import_module('materialize_successor_v1').materialize_tests
    sys.path.insert(0, str(ROOT / cfg['ledger_directory']))
    L = importlib.import_module('segmented_ledger_v1')
    C = importlib.import_module('research_commitments_segmented_v1')
    return cfg


CFG = bootstrap()


def write(path, value, raw=False):
    require(path.startswith(OWN), 'Preparation write outside owned directory')
    data = value if raw else canonical(value)
    require(type(data) is bytes and len(data) < 100_000_000, 'Physical file cap')
    target, _ = location(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    require(not target.exists() or target.read_bytes() == data,
            'Immutable output conflict: ' + path)
    if not target.exists():
        target.write_bytes(data)
    return pin(path)


def ident(row):
    return row['commitment_id'], row['facet_id'], row['current_array_index']


def full_route(row, store, depth=0):
    require(depth < 64, 'Routing reference depth/cycle')
    old = row.get('inherited_full_routing')
    out = full_route(store.resolve(old), store, depth + 1) if old else {}
    out.update(copy.deepcopy(row))
    return out


def scope_counts(scope):
    """Final scope owns growth counts; configured invariants remain hard gates."""
    counts = scope['counts']
    require(all(type(counts.get(k)) is int and counts[k] >= 0
                for k in CFG['required_count_keys']), 'Missing/nonintegral scope count')
    for key, value in CFG['invariant_counts'].items():
        require(counts[key] == value, 'Changed inherited invariant: ' + key)
    require(scope.get('actual_final_successor_counts') == counts, 'Final successor count snapshot differs')
    require(counts['historical_contexts'] == counts['active_contexts'] + counts['completed_contexts'] and
            counts['historical_question_total'] == counts['current_discoveries'] ==
            counts['active_pending_questions'] + counts['completed_scoped_questions'] and
            counts['current_discovery_consumer_pairs'] ==
            counts['active_pending_question_consumers'] + counts['completed_question_consumers'],
            'Historical/active/completed count partition differs')
    require(counts['discovery_groups'] == counts['current_discoveries'] and
            counts['discovery_consumer_pairs'] == counts['current_discovery_consumer_pairs'] and
            counts['source_identities'] == counts['current_source_identities'] ==
            counts['literal_sources'] + counts['supplemental_sources'] and
            counts['source_consumer_pairs'] == counts['current_source_consumer_pairs'],
            'Count alias/source identity partition differs')
    return counts


def discovery_state(question):
    """Make lifecycle state explicit without reopening or erasing history."""
    closed = question.get('question_closed')
    require(type(closed) is bool and question.get('automatic_promotions') == 0,
            'Explicit discovery completion/authority required')
    default = CFG['lifecycle_defaults']
    mode = question.get('successor_research_mode', default['pending_mode'] if not closed else None)
    require(mode == default['completed_mode' if closed else 'pending_mode'],
            'Discovery completion/research mode mismatch')
    state = {k: copy.deepcopy(question.get(k)) for k in CFG['required_discovery_fields']}
    state['successor_research_mode'] = mode
    if closed:
        require(type(state['scoped_completion']) is dict and bool(state['reopening_conditions']) and
                question.get('automatic_reopening') is False and
                question.get('broader_parent_closed', False) is False and
                question.get('full_parent_closed', False) is False,
                'Completed discovery lacks scoped evidence/watched reopening boundary')
    return state


def discovery_counts(questions):
    states = [(q, discovery_state(q)) for q in questions]
    return dict(historical_question_total=len(states),
        active_pending_questions=sum(not state['question_closed'] for _, state in states),
        completed_scoped_questions=sum(state['question_closed'] for _, state in states),
        active_pending_question_consumers=sum(len(q['tests']) for q, state in states if not state['question_closed']),
        completed_question_consumers=sum(len(q['tests']) for q, state in states if state['question_closed']))


def scope_inputs(store, scope_pin):
    require(scope_pin['path'] == CFG['source_scope'], 'Only the actual closed predecessor successor scope is accepted')
    scope = store.checked(scope_pin)
    require(scope['campaign'] == 'Theory' + str(CFG['campaign']) and
            scope['campaign_opened'] is False and scope['successor_opened'] is False and
            scope['automatic_promotions'] == 0, 'Expected unopened configured successor')
    require(scope['authorized_campaigns'] == CFG['authorized_campaigns'] and
            scope['completed_campaigns'] == CFG['completed_campaigns'] and
            scope['campaign_index'] == CFG['campaign_index'] and
            scope['goal_complete'] is False, 'Wrong batch continuation')
    require(scope.get('root_finalization_pending') is False and
            scope.get('complete_successor_freeze_pending') is False and
            scope['scope_id'] == 'after-theory' + str(CFG['predecessor']) + '-complete-scope-v1',
            'Predecessor successor freeze is incomplete')
    counts = scope_counts(scope)
    snapshot = L.LedgerSnapshot(ROOT)
    snapshot.verify_prefix(scope['opening_prefix'], scope['opening_event_count'])
    snapshot.finish()
    inputs = scope['complete_current_inputs']
    for value in inputs.values():
        for p in value if isinstance(value, list) else [value]:
            store.observe(p)
    for key in ['current_search_configuration', 'current_manual',
                'current_execution_test_materializer', 'completed_scoped_operand_metadata']:
        store.observe(scope[key])
    require(scope['current_execution_test_materializer'] == pin(
            CFG['module_directory'] + '/materialize_successor_v1.py'), 'Wrong materializer')
    require(inputs['portfolio'] == scope['current_execution_test_portfolio'], 'Portfolio alias mismatch')
    portfolio = store.checked(inputs['portfolio'])
    tests = materialize_tests(portfolio, store)
    require(len(tests) == counts['tests'] and
            portfolio['distinct_mathematical_record_count'] == counts['current_records'],
            'Test/record cardinalities differ')
    loaded = {k: store.checked(inputs[k]) for k in [
        'complete_binding_handoff', 'complete_receiver_routing', 'current_coverage',
        'source_followups', 'source_consumer_probes', 'new_discovery_handoff',
        'mandatory_discussion_consumer_results', 'current_qualifications',
        'current_completed_scoped_operands', 'complete_literal_variants']}
    completed = inputs['current_completed_scoped_operands']
    quals = loaded['current_qualifications']
    require(completed == scope['completed_scoped_operand_metadata'] ==
            quals['current_completed_scoped_operands'], 'Completed input precedence differs')
    require(len(loaded['current_completed_scoped_operands']['rows']) == CFG['completed_scoped_operands'] and
            len(quals['qualifications']) == counts['qualifications'],
            'Completed inputs/qualifications lost')
    require(all(q.get('current_completion_precedence', completed) == completed
                for q in quals['qualifications']), 'Stale completed operand qualification')
    store.observe(quals['root_qualification'])
    records = store.checked(quals['current_selection'])['records']
    record_ids = {r['id'] for r in records}
    require(len(records) == len(record_ids) == counts['current_records'], 'Current record identity')
    require({q['record_id'] for q in quals['qualifications'] if 'current_completion_precedence' not in q}
            == record_ids, 'Only current records may inherit top-level completion precedence')
    seen = set()
    for t, occurrence in zip(tests, portfolio['test_occurrences']):
        require(t['source'] == occurrence['exact_inherited_test'], 'Exact original source reference lost')
        # Reconstruct the full original dictionary, not a shortened role view.
        original = importlib.import_module('materialize_successor_v1').inherited_test(
            occurrence['exact_inherited_test'], store)
        require(all(k in t and t[k] == v for k, v in original.items()
                    if k not in occurrence['overrides'] and k != 'source'),
                'Unmodified original test field lost')
        require(t['completed_scoped_operands'] == completed, 'Test completed inputs stale')
        handoff = store.resolve(t['current_root_test_handoff'])
        for key in ['ordinal', 'current_statement', 'current_guards', 'current_qualified_producers',
                    'actual_receiver', 'remaining_operand', 'next_exact_test']:
            require(t[key] == handoff[key], 'Current handoff differs: ' + key)
        require(t['current_guards'] == t['guards'] == t['inherited_guards'], 'Operative guards diverge')
        for producer in t['current_qualified_producers']:
            require(producer['manifest'] == quals['current_selection'], 'Noncurrent producer')
            seen.add(store.resolve(producer)['id'])
    require(seen == record_ids, 'Producer coverage lost')
    for p in scope.get('mandatory_successor_addenda', []):
        store.observe(p)
    require(CFG['lifecycle_addendum'] in scope.get('mandatory_successor_addenda', []),
            'Required discovery lifecycle addendum absent')
    lifecycle = store.checked(CFG['lifecycle_addendum'])
    require(lifecycle['root_adjudicated'] is True and lifecycle['adjudicated_by'] == 'root' and
            lifecycle['automatic_promotions'] == 0 and
            lifecycle['required_projection_fields'] == CFG['required_discovery_fields'],
            'Discovery lifecycle requirement differs')
    questions = loaded['new_discovery_handoff']['questions']
    require(all(counts[k] == n for k, n in discovery_counts(questions).items()),
            'Discovery lifecycle count differs from final scope')
    for question in questions:
        state = discovery_state(question)
        if state['scoped_completion'] is not None:
            store.resolve(state['scoped_completion'])
        if state['latest_reopening'] is not None:
            store.resolve(state['latest_reopening'])
    return scope, loaded, tests


def project(scope_path, version):
    s = Store()
    scope_pin = pin(scope_path)
    scope, data, tests = scope_inputs(s, scope_pin)
    counts = scope['counts']
    inputs = scope['complete_current_inputs']
    bindings = data['complete_binding_handoff']['rows']
    routes = data['complete_receiver_routing']['rows']
    bi, ri = {ident(r): i for i, r in enumerate(bindings)}, {ident(r): i for i, r in enumerate(routes)}
    require(len(bi) == len(ri) == len(bindings) == len(routes) == counts['pending_bindings'] and bi.keys() == ri.keys(),
            'Binding/routing conservation')
    require(data['current_coverage']['rows'] == bindings, 'Coverage/binding mismatch')
    require(len({r['facet_id'] for r in bindings}) == counts['pending_facets'] and
            len(data['complete_literal_variants']['rows']) == counts['literal_variants'], 'Facet/variant loss')
    contexts_pin = scope['current_context_projection']['original_complete_context_inventory']
    contexts = s.checked(contexts_pin)['contexts']
    active = {i for row in bindings for i in row['all_context_indices']}
    require(len(contexts) == counts['historical_contexts'] and len(active) == counts['active_contexts'] and
            active <= set(range(counts['historical_contexts'])), 'Context conservation')
    source_refs = {}
    for key, kind, field in [('source_actions', 'literal', 'source_action_ordinal'),
                             ('additional_source_followups', 'supplemental', 'id')]:
        for i, row in enumerate(data['source_followups'][key]):
            require((kind, row[field]) not in source_refs, 'Duplicate source identity')
            source_refs[kind, row[field]] = ref(inputs['source_followups'], '/' + key + '/' + str(i))
    source_rows = data['source_consumer_probes']['rows']
    source_keys = {(r['source_kind'], r['source_id'], r['consumer_test_ordinal']) for r in source_rows}
    require(len(source_refs) == counts['current_source_identities'] and
            len(source_rows) == len(source_keys) == counts['current_source_consumer_pairs'] and
            {(r['source_kind'], r['source_id']) for r in source_rows} == source_refs.keys(), 'Source conservation')
    questions = data['new_discovery_handoff']['questions']
    discovery_keys = {(q['id'], n) for q in questions for n in q['tests']}
    require(len(questions) == len({q['id'] for q in questions}) == counts['current_discoveries'] and
            len(discovery_keys) == sum(len(q['tests']) for q in questions) == counts['current_discovery_consumer_pairs'],
            'Discovery conservation')
    require(all(set(q['declared_primary_next_questions_by_consumer']) == {str(n) for n in q['tests']}
                for q in questions), 'Discovery consumer mapping differs')
    discussion = data['mandatory_discussion_consumer_results']['rows']
    discussion_keys = {(r['persistent_question_id'], r['consumer_test_ordinal']) for r in discussion}
    require(len(discussion) == len(discussion_keys) == counts['discussion_consumers'], 'Discussion conservation')
    schedules = {role: s.checked(p)['ordinals'] for role, p in CFG['role_schedules'].items()}
    require(sorted(n for ns in schedules.values() for n in ns) == list(range(1, counts['tests'] + 1)), 'Tests must partition')
    current_routes = [full_route(row, s) for row in routes]
    union = {k: set() for k in ['binding', 'source', 'discovery', 'discussion']}
    outputs, role_counts = {}, {}
    for role, ordinals in schedules.items():
        wanted = set(ordinals)
        literal, source, discovery, discuss = [], [], [], []
        for key, i in bi.items():
            row, j = bindings[i], ri[key]
            require(row['current_changed_producer_test_ordinals'] == routes[j]['current_changed_producer_test_ordinals'],
                    'Routing current producer mismatch')
            selected = sorted(wanted.intersection(row['current_changed_producer_test_ordinals']))
            owner = current_routes[j].get('execution_owner')
            if not selected and owner != role and not (role == 'root' and owner == 'root-runtime'):
                continue
            union['binding'].add(key)
            literal.append(dict(commitment_id=key[0], facet_id=key[1], current_array_index=key[2],
                selected_producer_ordinals=selected, execution_owner=owner,
                current_binding=ref(inputs['complete_binding_handoff'], '/rows/' + str(i)),
                current_routing=ref(inputs['complete_receiver_routing'], '/rows/' + str(j)),
                exact_original_question=row['exact_original_question'],
                exact_original_completion=row['exact_original_completion']))
        for i, row in enumerate(source_rows):
            if row['consumer_test_ordinal'] in wanted:
                union['source'].add((row['source_kind'], row['source_id'], row['consumer_test_ordinal']))
                source.append(dict(source_kind=row['source_kind'], source_id=row['source_id'],
                    consumer_test_ordinal=row['consumer_test_ordinal'],
                    exact_source=source_refs[row['source_kind'], row['source_id']],
                    current=ref(inputs['source_consumer_probes'], '/rows/' + str(i))))
        for i, q in enumerate(questions):
            state = discovery_state(q)
            for n in q['tests']:
                if n in wanted:
                    union['discovery'].add((q['id'], n))
                    base = '/questions/' + str(i)
                    discovery.append(dict(discovery_id=q['id'], consumer_test_ordinal=n,
                        exact_question=ref(inputs['new_discovery_handoff'], base),
                        current=ref(inputs['new_discovery_handoff'],
                                    base + '/declared_primary_next_questions_by_consumer/' + str(n)),
                        **state, pending_substantive_pass_required=not state['question_closed'],
                        completed_history_replay_required=False))
        for i, row in enumerate(discussion):
            if row['consumer_test_ordinal'] in wanted:
                union['discussion'].add((row['persistent_question_id'], row['consumer_test_ordinal']))
                discuss.append(dict(persistent_question_id=row['persistent_question_id'],
                    consumer_test_ordinal=row['consumer_test_ordinal'],
                    current=ref(inputs['mandatory_discussion_consumer_results'], '/rows/' + str(i))))
        view = dict(schema='CampaignExactReferenceRolePreparation-v1', campaign=CFG['campaign'],
            role=role, ordinals=ordinals, scope=scope_pin, campaign_opened=False,
            status='PREPARATION-ONLY-NOT-ADMITTED', configuration=pin(CONFIG),
            tests=[dict({k: copy.deepcopy(t[k]) for k in ['ordinal', 'id', 'actual_receiver',
                'remaining_operand', 'next_exact_test', 'current_statement', 'current_guards',
                'current_qualified_producers', 'current_root_test_handoff', 'current_operative_qualification']},
                exact_current_occurrence=ref(inputs['portfolio'], '/test_occurrences/' + str(t['ordinal'] - 1)),
                exact_historical_test=t['source']) for t in tests if t['ordinal'] in wanted],
            literal_obligations=literal, current_source_consumers=source,
            current_discovery_consumers=discovery, current_discussion_consumers=discuss,
            discovery_lifecycle_counts=discovery_counts([dict(q, tests=[n for n in q['tests'] if n in wanted])
                                                       for q in questions if wanted.intersection(q['tests'])]),
            discovery_optional_field_absence_means='No value in the exact source; no inferred event.',
            current_complete_inputs=inputs, complete_context_inventory=contexts_pin,
            mandatory_addenda=scope.get('mandatory_successor_addenda', []),
            mandatory_addenda_remain_pending=True, current_guard_precedence=data['current_qualifications']['root_qualification'],
            completed_scoped_operands=inputs['current_completed_scoped_operands'],
            all_other_scope_obligations_remain_mandatory=True, automatic_promotions=0,
            mathematical_execution_credit=0, paper_to_execution_credit=0)
        role_counts[role] = {k: len(view[k]) for k in ['tests', 'literal_obligations', 'current_source_consumers',
                                                     'current_discovery_consumers', 'current_discussion_consumers']}
        outputs[role] = write(OWN + f'projection-v{version}/' + role + '-view-v1.json', view)
    require(union == dict(binding=set(bi), source=source_keys, discovery=discovery_keys, discussion=discussion_keys),
            'Complete role union differs')
    s.finish()
    return write(OWN + f'projection-v{version}/coverage-v1.json', dict(
        schema='CampaignOpeningProjectionCoverage-v1', status='PASS-PREPARATION-ONLY',
        scope=scope_pin, configuration=pin(CONFIG), implementation=pin(SELF), outputs=outputs,
        counts=scope['counts'], role_counts=role_counts, union_counts={k: len(v) for k, v in union.items()},
        current_completed_scoped_operands=len(data['current_completed_scoped_operands']['rows']),
        discovery_lifecycle_counts=discovery_counts(questions),
        exact_original_fields_preserved=True, mandatory_addenda=scope.get('mandatory_successor_addenda', []),
        inputs=list(s.pins.values()), root_opening_still_required=True, automatic_promotions=0,
        mathematical_execution_credit=0, paper_to_execution_credit=0))


CONTRACT_FIELDS = ['paper_to_execution_allocation', 'campaign_success_criteria', 'campaign_hostile_controls',
    'campaign_nonclaims', 'campaign_goal', 'campaign_goal_status', 'goal_continuation', 'mathematical_scope',
    'primary_frontier', 'successor_campaign', 'successor_opened', 'complete_successor_freeze_pending',
    'successor_authorized_in_current_batch', 'successor_requires_new_authorization']


def headers(scope, old, contract, contract_pin):
    require(contract.get('schema') == 'CampaignRootProspectiveContract-v1' and
            contract.get('root_adjudicated') is True and contract.get('adjudicated_by') == 'root' and
            contract.get('automatic_promotions') == 0 and contract['campaign'] == CFG['campaign'], 'Root prospective contract')
    require(contract['authorized_campaigns'] == CFG['authorized_campaigns'] and
            contract['completed_campaigns'] == CFG['completed_campaigns'] and
            contract['campaign_index'] == CFG['campaign_index'] and
            contract['successor_after_batch'] == CFG['successor_after_batch'] and
            contract['successor_after_batch_opened'] is False, 'Contract batch bounds')
    require(contract['successor_campaign'] == CFG['successor'] and contract['successor_opened'] is False and
            contract['complete_successor_freeze_pending'] is True and
            contract['successor_authorized_in_current_batch'] is (CFG['successor'] in CFG['authorized_campaigns']) and
            contract['successor_requires_new_authorization'] is (CFG['successor'] not in CFG['authorized_campaigns']) and
            contract['campaign_goal_status'] == 'active', 'Contract successor/goal bounds')
    allocation = contract['paper_to_execution_allocation']
    require(allocation['minimum_fraction'] >= .25 and allocation['minimum_fraction'] <= 1,
            'Protected implementation allocation missing')
    scope['historical_preopening_campaign_headers'] = {k: copy.deepcopy(old.get(k)) for k in CONTRACT_FIELDS}
    for k in CONTRACT_FIELDS:
        require(k in contract, 'Missing prospective field: ' + k)
        scope[k] = copy.deepcopy(contract[k])
    scope.update(prospective_research_contract=contract_pin, prospective_campaign_contract=contract_pin,
        campaign_opened=True, active_goal=copy.deepcopy(contract['active_goal']),
        authorized_campaigns=CFG['authorized_campaigns'], completed_campaigns=CFG['completed_campaigns'],
        completed_campaigns_in_batch=CFG['completed_campaigns'], requested_campaign_count=len(CFG['authorized_campaigns']),
        current_goal_authorization=dict(active_goal=contract['active_goal'], authorized_campaigns=CFG['authorized_campaigns'],
            campaign_index=CFG['campaign_index'], completed_campaigns=CFG['completed_campaigns'],
            same_active_enclosing_goal_required=True, new_active_goal_required=False,
            eligible_for_tool_goal_completion=False, successor_after_batch=CFG['successor_after_batch'],
            successor_after_batch_opened=False, automatic_promotions=0))


def validate_frozen_pointer(a):
    target, normalized = location(a['predecessor_pointer']['path'])
    expected = 'campaign-code/theory' + str(CFG['campaign']) + '/root/preopening-frontier-pointer-v1.json'
    require(normalized == expected and a['predecessor_pointer']['path'] == normalized and target.is_file() and
            a['dependency_epoch'] == 'frozen-preopening-predecessor-pointer',
            'Canonical regular root preopening snapshot required; the live frontier alias is not a frozen dependency')


def admission(store, path):
    a = store.read(path)
    require(a.get('schema') == 'CampaignOpeningAdmission-v1' and a.get('root_adjudicated') is True and
            a.get('adjudicated_by') == 'root' and a.get('automatic_promotions') == 0, 'Root opening admission required')
    require(a['implementation'] == pin(SELF) and a['configuration'] == pin(CONFIG), 'Opening helper/config changed')
    require(a['successor']['path'] == CFG['source_scope'] and
            a['all_complete_successor_obligations_admitted'] is True and a['mandatory_addenda_complete'] is True and
            a['predecessor_clean_push_verified'] is True, 'Full clean successor admission required')
    require(a['goal_complete'] is False and a['authorized_campaigns'] == CFG['authorized_campaigns'] and
            a['completed_campaigns'] == CFG['completed_campaigns'], 'Opening batch state')
    validate_frozen_pointer(a)
    old, data, _ = scope_inputs(store, a['successor'])
    require(a['complete_counts'] == old['counts'] and
            a['completed_scoped_operands'] == len(data['current_completed_scoped_operands']['rows']), 'Admitted counts differ')
    for k in ['clean_closure', 'baseline_observation', 'blind_admission', 'prospective_contract',
              'helper_review', 'active_goal', 'predecessor_pointer', 'projection_coverage']:
        store.observe(a[k])
    baseline = store.checked(a['baseline_observation'])
    require(baseline['baseline_commit'] == a['baseline_commit'] and baseline['complete_scope'] == a['successor'] and
            baseline['clean_before_campaign_opening'] is True and baseline['HEAD_upstream_live_remote_equal'] is True,
            'Clean baseline receipt differs')
    goal = store.checked(a['active_goal'])
    require(goal.get('root_adjudicated') is True and goal.get('adjudicated_by') == 'root' and
            goal.get('automatic_promotions') == 0 and goal['authorized_campaigns'] == CFG['authorized_campaigns'] and
            goal['tool_goal']['status'] == 'active' and goal['completed_campaigns'] == CFG['completed_campaigns'],
            'Active enclosing goal continuation required')
    blind = store.checked(a['blind_admission'])
    require(blind.get('root_adjudicated') is True and blind.get('adjudicated_by') == 'root' and
            blind.get('automatic_promotions') == 0 and blind['campaign'] == CFG['campaign'] and
            blind['four_clients'] is True and blind['corpus_may_now_be_read'] is True, 'Fresh blind root admission')
    freeze = store.checked(blind['manifest'])
    store.observe(blind['advisory'])
    if freeze.get('freeze_kind') == 'conditioned-dependency-rebase':
        require(freeze.get('root_adjudicated') is True and freeze.get('adjudicated_by') == 'root' and
                freeze.get('this_is_not_a_new_blind_pass') is True and
                freeze.get('original_blind_history_preserved') is True and
                freeze.get('corpus_read_before_rebase') is False and
                freeze['repository_commit'] == a['baseline_commit'] and
                freeze['client_count'] == 4 and freeze['automatic_promotions'] == 0,
                'Conditioned dependency rebase must preserve original blind history')
        require(type(freeze.get('artifacts')) is list and bool(freeze['artifacts']) and
                type(freeze.get('dependency_comparison')) is dict and
                freeze['dependency_comparison'] in freeze['artifacts'],
                'Conditioned rebase requires a pinned dependency comparison among nonempty artifacts')
        store.observe(freeze['dependency_comparison'])
        original = store.checked(freeze['original_blind_manifest'])
        require(freeze['original_blind_advisory'] == blind['advisory'] and
                original['repository_commit'] == freeze['original_exposure_commit'] and
                original['client_count'] == 4 and original['corpus_read_before_freeze'] is False and
                original['automatic_promotions'] == 0, 'Original blind packet/chronology differs')
        for p in freeze['artifacts']:
            store.observe(p)
        blind_evidence = original
    else:
        require(freeze['client_count'] == 4 and freeze['corpus_read_before_freeze'] is False and
                freeze['repository_commit'] == a['baseline_commit'] and freeze['automatic_promotions'] == 0,
                'Blind chronology/baseline')
        blind_evidence = freeze
    for p in blind_evidence['artifacts']:
        store.observe(p)
    if 'script' in blind_evidence:
        p = pin(blind_evidence['script']['path'])
        require(p['sha256'] == blind_evidence['script']['sha256'], 'Blind script changed')
        store.observe(p)
    review = store.checked(a['helper_review'])
    require(review['status'] in ['PASS', 'PASS-WITH-EXPLICIT-GUARDS'] and
            review['implementation'] == pin(SELF) and review['configuration'] == pin(CONFIG) and
            review['independent_of_implementation_author'] is True, 'Independent helper/config review required')
    projection = store.checked(a['projection_coverage'])
    require(projection['status'] == 'PASS-PREPARATION-ONLY' and projection['scope'] == a['successor'] and
            projection['implementation'] == pin(SELF) and projection['configuration'] == pin(CONFIG) and
            projection['counts'] == old['counts'], 'Projection does not cover admitted scope')
    for p in projection['outputs'].values():
        store.observe(p)
    contract = store.checked(a['prospective_contract'])
    require(contract['complete_scope'] == a['successor'] and contract['complete_counts'] == old['counts'] and
            contract['baseline'] == a['baseline_observation'] and contract['blind_admission'] == a['blind_admission'] and
            contract['active_goal'] == a['active_goal'] and
            contract['mandatory_addenda'] == old.get('mandatory_successor_addenda', []), 'Prospective contract inputs differ')
    for field, expected in [('current_search', old['current_search_configuration']), ('current_manual', old['current_manual']),
        ('current_qualifications', old['complete_current_inputs']['current_qualifications']),
        ('inherited_test_portfolio', old['current_execution_test_portfolio']),
        ('materializer', old['current_execution_test_materializer'])]:
        require(contract[field] == expected, 'Prospective exact current input differs: ' + field)
    headers({}, old, contract, a['prospective_contract'])
    return a, old, contract


def opened_scope(a, old, contract, admission_pin, opening_prefix):
    scope = copy.deepcopy(old)
    scope.update(scope_id=CFG['scope_id'], campaign='Theory' + str(CFG['campaign']),
        campaign_index=CFG['campaign_index'], opening_event_count=old['opening_event_count'] + 1,
        opening_prefix=opening_prefix, previous_successor=a['successor'],
        actual_clean_baseline_commit=a['baseline_commit'], blind_halo=a['blind_admission'],
        campaign_scope_achieved=False, goal_scope_achieved=False, goal_complete=False,
        enclosing_goal_still_active=True, opening_root_admission=admission_pin,
        opening_independent_helper_review=a['helper_review'], current_role_projection=a['projection_coverage'],
        execution_status='Open configured campaign; complete inherited scope and addenda remain mandatory.',
        closure_evidence={}, closure_evidence_status='Not executed; exact predecessor evidence retained.')
    headers(scope, old, contract, a['prospective_contract'])
    lane = scope['required_lanes']['blind_benchmark_halo']
    lane['historical_predecessor_freeze'] = copy.deepcopy(lane.get('current_freeze'))
    lane['current_freeze'] = copy.deepcopy(a['blind_admission'])
    return scope


def opening_event(a, old, items):
    evidence = Store()
    blind = evidence.checked(a['blind_admission'])
    freeze = evidence.checked(blind['manifest'])
    chronology = ('preserved earlier blind history with explicitly conditioned dependency rebasing'
                  if freeze.get('freeze_kind') == 'conditioned-dependency-rebase' else 'fresh blind freeze')
    evidence.finish()
    return dict(schema='ResearchCommitmentEvent-v1', sequence=old['opening_event_count'] + 1, event='change',
        scope_id=CFG['scope_id'], reason='Open the complete configured successor after root-admitted clean closure, ' + chronology + ' and prospective contract.',
        evidence=[a[k] for k in ['successor', 'clean_closure', 'blind_admission', 'prospective_contract', 'active_goal',
                                'projection_coverage']] + old.get('mandatory_successor_addenda', []),
        changes=dict(lines=sorted({line for cid in old['carried_commitment_ids'] for line in items[cid]['lines']}),
            inputs=['Theory' + str(CFG['campaign']) + '-complete-successor-opening'],
            commitment_ids=old['carried_commitment_ids']), automatic_promotions=0)


def prepare(path, version):
    s = Store()
    a, old, contract = admission(s, path)
    snap = L.LedgerSnapshot(ROOT)
    snap.verify_prefix(old['opening_prefix'], old['opening_event_count'])
    require(snap.manifest['logical']['events'] == old['opening_event_count'], 'Postclosure events require reconciliation')
    checker, _, _ = C.load_canonical()
    events = list(snap.iter_events())
    checker.validate_scope(events, old)
    event = opening_event(a, old, checker.project(events))
    plan = L.prepare_append(snap, L.encode(event))
    scope = opened_scope(a, old, contract, pin(path), plan.snapshot.prefix())
    out = {CFG['opened_scope']: canonical(scope), **plan.outputs}
    check = C.run(L.LedgerSnapshot(ROOT, plan.manifest_ref, overlay=out), 'validate', CFG['opened_scope'])
    require(check['status'] == 'PASS', 'Canonical staged scope failed')
    rows = [dict(destination=dest, staged=write(OWN + f'staged-v{version}/' + dest, raw, True),
                 expected=L.pin_bytes(dest, raw), ledger_output=dest != CFG['opened_scope']) for dest, raw in out.items()]
    s.finish()
    snap.finish()
    return write(OWN + f'stage-v{version}.json', dict(schema='CampaignOpeningStage-v1',
        status='STAGED-CANONICAL-PASS-ROOT-INSTALLATION-REQUIRED', implementation=pin(SELF), configuration=pin(CONFIG),
        root_admission=pin(path), base_manifest=snap.manifest_ref, opening_manifest=plan.manifest_ref,
        new_alias=plan.alias.decode(), outputs=rows, canonical_staged_validation=check,
        inputs=list(s.pins.values()), complete_counts=scope['counts'],
        scope=L.pin_bytes(CFG['opened_scope'], out[CFG['opened_scope']]), automatic_promotions=0, goal_complete=False))


def install(stage_path, installation_path, root_only):
    require(root_only, 'Root-only operation')
    s = Store()
    m, ia = s.read(stage_path), s.read(installation_path)
    require(m['schema'] == 'CampaignOpeningStage-v1' and m['automatic_promotions'] == 0, 'Opening stage schema/authority')
    require(ia.get('schema') == 'CampaignOpeningInstallationAdmission-v1' and ia.get('root_adjudicated') is True and
            ia.get('adjudicated_by') == 'root' and ia.get('automatic_promotions') == 0, 'Root staged-preview admission')
    require(ia['stage'] == pin(stage_path) and ia['implementation'] == pin(SELF) and ia['configuration'] == pin(CONFIG) and
            ia['opening_admission'] == m['root_admission'], 'Installation exact pins differ')
    a, old, contract = admission(s, m['root_admission']['path'])
    require(m['implementation'] == pin(SELF) and m['configuration'] == pin(CONFIG), 'Staged implementation/config changed')
    for p in m['inputs']:
        s.observe(p)
    outputs, suffix = {}, None
    for row in m['outputs']:
        s.observe(row['staged'])
        raw = (ROOT / row['staged']['path']).read_bytes()
        dest = row['destination']
        require(dest not in outputs and L.pin_bytes(dest, raw) == row['expected'], 'Staged output changed/duplicate')
        require(row['staged']['path'].startswith(OWN + 'staged-v') and row['staged']['path'].endswith('/' + dest), 'Staging path')
        require(row['ledger_output'] == (dest != CFG['opened_scope']), 'Output role')
        if dest != CFG['opened_scope']:
            require(dest.startswith(L.DIRECTORY + '/'), 'Unexpected installation destination')
        if dest.endswith('.jsonl'):
            require(suffix is None, 'Multiple opening suffixes')
            suffix = raw
        target, _ = location(dest)
        require(not target.exists() or target.read_bytes() == raw, 'Immutable installation conflict')
        outputs[dest] = raw
    require(CFG['opened_scope'] in outputs and len(outputs) == 3 and suffix is not None, 'Expected scope, suffix, manifest')
    proposed = L.LedgerSnapshot(ROOT, m['opening_manifest'], overlay=outputs)
    expected = opened_scope(a, old, contract, m['root_admission'], proposed.prefix())
    require(outputs[CFG['opened_scope']] == canonical(expected) and m['scope'] == L.pin_bytes(CFG['opened_scope'], outputs[CFG['opened_scope']])
            and m['complete_counts'] == expected['counts'], 'Staged scope differs from root admission')
    checker, _, _ = C.load_canonical()
    original = L.LedgerSnapshot(ROOT, m['base_manifest'])
    require(suffix == L.encode(opening_event(a, old, checker.project(list(original.iter_events())))), 'Opening event differs from admitted construction')
    original.finish()
    check = C.run(proposed, 'validate', CFG['opened_scope'])
    require(check['status'] == 'PASS', 'Canonical preview failed')
    s.finish()
    with L.root_lock(ROOT) as lock:
        current = L.LedgerSnapshot(ROOT)
        if current.manifest_ref == m['opening_manifest']:
            require((ROOT / CFG['opened_scope']).read_bytes() == outputs[CFG['opened_scope']], 'Installed scope mismatch')
            current.finish()
            result = dict(status='ALREADY-INSTALLED', manifest=current.manifest_ref)
        else:
            require(current.manifest_ref == m['base_manifest'] == old['opening_prefix']['manifest'], 'Ledger head changed')
            plan = L.prepare_append(current, suffix)
            require(plan.manifest_ref == m['opening_manifest'] and plan.alias.decode() == m['new_alias'] and
                    plan.outputs == {k: v for k, v in outputs.items() if k != CFG['opened_scope']}, 'Ledger transport differs')
            s.finish()
            L.atomic_write(ROOT, CFG['opened_scope'], outputs[CFG['opened_scope']], immutable=True)
            result = L.install(plan, lock)
    check = C.run(L.LedgerSnapshot(ROOT, m['opening_manifest']), 'validate', CFG['opened_scope'])
    require(check['status'] == 'PASS', 'Actual canonical scope failed')
    s.finish()
    return dict(status='INSTALLED-CANONICAL-PASS', ledger=result, scope=pin(CFG['opened_scope']),
        canonical=check, authoritative_frontier_pointer_not_modified=True, automatic_promotions=0, goal_complete=False)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    q = sub.add_parser('project'); q.add_argument('--scope', default=CFG['source_scope']); q.add_argument('--version', type=int, default=1)
    q = sub.add_parser('prepare'); q.add_argument('--admission', required=True); q.add_argument('--version', type=int, default=1)
    q = sub.add_parser('install'); q.add_argument('--stage', required=True); q.add_argument('--admission', required=True); q.add_argument('--root-only', action='store_true')
    args = p.parse_args()
    result = project(args.scope, args.version) if args.command == 'project' else prepare(args.admission, args.version) if args.command == 'prepare' else install(args.stage, args.admission, args.root_only)
    print(json.dumps(result, indent=2))
