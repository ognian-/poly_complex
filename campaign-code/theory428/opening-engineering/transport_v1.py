#!/usr/bin/env python3
"""Bounded Theory428 opening transport over the reviewed segmented-ledger API.

Prepare writes only immutable previews under opening/. Install requires a second
exact root admission. No atlas, grammar or research-frontier pointer mutation.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import copy
import json
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OWN = 'campaign-code/theory428/opening-engineering/'
SELF = OWN + 'transport_v1.py'
SCOPE = OWN + 'scope-v1.json'
DEPS = {
    'campaign-code/theory427/publication-engineering/common_v1.py':
        'c01cf3575a6f1424a261c648a16ecd0f68b57ae566148046cb2f20ba8523f26a',
    'campaign-code/theory427/publication-engineering/materialize_successor_v1.py':
        '67267b8662e8d6b54f681122cf3245f779602fd8368fc947f4956b21933ead74',
    'campaign-code/theory424/ledger-engineering/segmented_ledger_v1.py':
        'bf5ef2774c3af611e501d867bf81789fd98d2f38e00909fba67b1293a0abd8c1',
    'campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py':
        '43f9bb13cd6e6e20e9503e5c90c567d2204de0b7804d121d75328855fb0cdf94',
}
for _p, _digest in DEPS.items():
    if sha256((ROOT / _p).read_bytes()).hexdigest() != _digest:
        raise ValueError('Changed dependency: ' + _p)
sys.path.insert(0, str(ROOT / 'campaign-code/theory427/publication-engineering'))
from common_v1 import Store, pin, need, canonical, location, ref
from materialize_successor_v1 import materialize_tests
sys.path.insert(0, str(ROOT / 'campaign-code/theory424/ledger-engineering'))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C

SOURCE_SCOPE = {'path': 'planning/after-theory427/scope-v1.json', 'bytes': 446387, 'sha256': '63c6c6de5c8d9f99a332985febde232ed138a730efcb41851d1e1c317e923eba'}
SEARCH_ADDENDUM = {'path': 'campaign-code/theory427/root/search-successor-addendum-v1.json', 'bytes': 1955, 'sha256': '8b1427a7f7d3e5bc5d4eb6bd3799b580bc40972048c18e904e58bf59337478b1'}
DISCUSSION_EXTENSION = {'path': 'campaign-code/theory428/opening-engineering/accepted-discussion-extension-v1.json', 'bytes': 8226, 'sha256': 'febd9e92be27ebc0d0374ad7559ade484ea5c064d88a094ec80217d131ca827f'}
BASELINE = 'f4e70904b8e33c75935a6cdaaf0d78d933b172d7'
EXPECTED = dict(tests=89, pending_bindings=2272, pending_facets=557,
    historical_contexts=5353, active_contexts=5067, completed_contexts=286,
    discussion_consumers=54, current_discoveries=1342,
    current_discovery_consumer_pairs=7867, current_source_identities=217,
    current_source_consumer_pairs=1696, qualifications=879, current_records=33)
AUTHORIZED = list(range(428, 434))

CURRENT_CONTRACT_FIELDS = [
    'paper_to_execution_allocation', 'campaign_success_criteria',
    'campaign_hostile_controls', 'campaign_nonclaims', 'campaign_goal',
    'campaign_goal_status', 'goal_continuation', 'mathematical_scope',
    'primary_frontier', 'successor_campaign', 'successor_opened',
    'complete_successor_freeze_pending', 'successor_authorized_in_current_batch',
    'successor_requires_new_authorization',
]


def write(path, value, raw=False):
    need(path.startswith(OWN), 'Write outside owned opening staging')
    data = value if raw else canonical(value)
    need(type(data) is bytes and len(data) < 100_000_000, 'Physical cap')
    target, _ = location(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    need(not target.exists() or target.read_bytes() == data, 'Immutable output conflict: ' + path)
    if not target.exists():
        target.write_bytes(data)
    return pin(path)


def current_headers(scope, old, contract, contract_pin):
    need(contract.get('schema') == 'Theory428RootProspectiveContract-v1' and
         contract.get('root_adjudicated') is True and contract.get('adjudicated_by') == 'root' and
         contract.get('automatic_promotions') == 0 and contract.get('campaign') == 428,
         'Explicit root428 prospective contract required')
    historical = CURRENT_CONTRACT_FIELDS + ['blind_halo', 'prospective_research_contract',
        'prospective_campaign_contract', 'campaign_opened', 'current_goal_authorization',
        'active_goal', 'authorized_campaigns', 'requested_campaign_count',
        'completed_campaigns_in_batch', 'enclosing_goal_still_active']
    scope['historical_theory427_successor_authorization'] = {k: copy.deepcopy(old.get(k)) for k in historical}
    for key in CURRENT_CONTRACT_FIELDS:
        need(key in contract, 'Missing prospective current field: ' + key)
        scope[key] = copy.deepcopy(contract[key])
    need(contract['campaign_goal_status'] == 'active', 'Enclosing goal must remain active')
    need(contract['successor_campaign'] == 429 and contract['successor_opened'] is False and
         contract['complete_successor_freeze_pending'] is True and
         contract['successor_authorized_in_current_batch'] is True and
         contract['successor_requires_new_authorization'] is False,
         'Successor429 remains unopened within the new six-campaign authorization')
    need(contract['authorized_campaigns'] == AUTHORIZED and contract['campaign_index'] == 1 and
         contract['successor_after_batch'] == 434 and contract['successor_after_batch_opened'] is False,
         'Exactly428–433 authorized,434 unopened')
    scope['prospective_research_contract'] = copy.deepcopy(contract_pin)
    scope['prospective_campaign_contract'] = copy.deepcopy(contract_pin)
    scope['campaign_opened'] = True
    scope['active_goal'] = copy.deepcopy(contract['active_goal'])
    scope['authorized_campaigns'] = AUTHORIZED
    scope['requested_campaign_count'] = 6
    scope['current_goal_authorization'] = dict(active_goal=copy.deepcopy(contract['active_goal']),
        authorized_campaigns=AUTHORIZED, automatic_promotions=0, campaign_index=1,
        eligible_for_tool_goal_completion=False, goal_continuation=copy.deepcopy(contract['goal_continuation']),
        new_active_goal_required=False, new_goal=True, requested_campaign_count=6,
        same_active_enclosing_goal_required=True, successor_after_batch=434,
        successor_after_batch_opened=False, successor_after_batch_requires_new_authorization=True)
    scope['pending_discussion_requirement_extensions'] = [copy.deepcopy(DISCUSSION_EXTENSION)]


def merge_addenda(store, old, registry_pin, require_root=True):
    need(old['campaign'] == 'Theory428' and old['campaign_opened'] is False and
         old['successor_opened'] is False, 'Expected unopened428 predecessor scope')
    for key, value in EXPECTED.items():
        need(old['counts'][key] == value, 'Changed inherited count: ' + key)
    need(old['mandatory_successor_addenda'] == [SEARCH_ADDENDUM] and
         old['mandatory_successor_addenda_must_be_materialized'] is True,
         'Inherited mandatory search addendum lost')
    mandatory = [SEARCH_ADDENDUM, DISCUSSION_EXTENSION]
    registry = store.checked(registry_pin) if registry_pin else None
    if require_root:
        need(registry is not None and registry.get('schema') == 'Theory428MandatoryOpeningAddenda-v1' and
             registry.get('root_adjudicated') is True and registry.get('adjudicated_by') == 'root' and
             registry.get('completeness_adjudicated') is True and registry.get('automatic_promotions') == 0 and
             registry.get('discussion_extension_adopted_as_pending_existing_requirements') is True,
             'Complete root mandatory-addendum registry required')
    if registry is not None:
        need(registry['mandatory_addenda'] == mandatory, 'Mandatory addenda changed/lost')
    search = store.checked(SEARCH_ADDENDUM)
    need(search['existing_question_id'] == 't427-runtime-published427-replay' and
         search['execution_test'] == 87 and search['new_independent_discovery_count'] == 0 and
         search['successor_must_materialize'] is True and search['automatic_promotions'] == 0,
         'Search addendum semantics differ')
    store.observe(search['evidence'])
    extension = store.checked(DISCUSSION_EXTENSION)
    need(extension['pending'] is True and extension['additional_discovery_count'] == 0 and
         extension['additional_consumer_count'] == 0 and extension['automatic_promotions'] == 0,
         'Discussion extension must remain a pending existing-question requirement')
    need(extension['existing_discussion_questions'] == old['mandatory_discussion_question_ids'],
         'Existing discussion questions changed')
    rows = store.checked(old['complete_current_inputs']['mandatory_discussion_consumer_results'])['rows']
    joins = {(r['persistent_question_id'], r['consumer_test_ordinal']) for r in rows}
    expected_joins = {(qid, n) for qid, ns in extension['existing_discussion_consumers'].items() for n in ns}
    need(joins == expected_joins and len(joins) == 54, 'Discussion extension join lost/added')
    need(len(extension['requirements']) == 4 and all(r['question'] and r['completion_test'] and
         r['watchers'] and set(r['consumer_tests']) <= {n for q, n in joins}
         for r in extension['requirements']), 'Incomplete discussion extension')
    completed = extension['completed_input_qualification']
    store.observe({k: completed[k] for k in ['path', 'bytes', 'sha256']})
    scope = copy.deepcopy(old)
    scope['mandatory_successor_addenda'] = copy.deepcopy(mandatory)
    scope['mandatory_successor_addenda_must_be_materialized'] = True
    scope['mandatory_opening_addenda_registry'] = copy.deepcopy(registry_pin)
    if registry_pin:
        scope['complete_current_inputs']['mandatory_opening_addenda_registry'] = copy.deepcopy(registry_pin)
    scope['pending_discussion_requirement_extensions'] = [copy.deepcopy(DISCUSSION_EXTENSION)]
    scope['mandatory_runtime_addendum_materialization'] = dict(addendum=SEARCH_ADDENDUM,
        existing_question_id=search['existing_question_id'], execution_test=87,
        completed_operand=search['completed_operand'], pending_question=search['pending_question'],
        completion_test=search['completion_test'], hostile_controls=search['hostile_controls'],
        additional_discovery_count=0, status='PENDING-RESEARCH-NOT-DISCHARGED-BY-OPENING')
    scope['opening_effective_counts'] = copy.deepcopy(scope['counts'])
    scope['opening_count_precedence'] = (
        'All inherited1342 discoveries/7867 consumers,54 discussion consumers and other counts stay exact. '
        'The mandatory search addendum qualifies existing test87; the accepted discussion extension '
        'adds mandatory requirements to the existing five questions/54 joins, not independent findings. '
        'Theory422 effective moving-branch recipe remains completed;427 central supports have a distinct extension question.')
    return scope


def validate_operands(store, old):
    inputs = old['complete_current_inputs']
    for key in ['current_search_configuration', 'current_manual',
                'current_execution_test_portfolio', 'completed_scoped_operand_metadata']:
        store.observe(old[key])
    for value in inputs.values():
        for p in value if isinstance(value, list) else [value]:
            store.observe(p)
    completed_pin = old['completed_scoped_operand_metadata']
    completed = store.checked(completed_pin)
    quals = store.checked(inputs['current_qualifications'])
    need(len(completed['rows']) == 75 and len(quals['qualifications']) == 879,
         'Current completed operands or qualifications lost')
    need(inputs['current_completed_scoped_operands'] == quals['current_completed_scoped_operands'] ==
         completed_pin, 'Completed operand precedence differs')
    need(all(q.get('current_completion_precedence', completed_pin) == completed_pin for q in quals['qualifications']),
         'Stale completion precedence in current qualification')
    store.observe(quals['root_qualification'])
    portfolio = store.checked(old['current_execution_test_portfolio'])
    tests = materialize_tests(portfolio, store)
    need(len(tests) == 89 and portfolio['distinct_mathematical_record_count'] == 33,
         'Current33-record/89-test multiplicity changed')
    records = store.checked(quals['current_selection'])['records']
    need(len(records) == len({r['id'] for r in records}) == 33, 'Current record identity differs')
    need({q['record_id'] for q in quals['qualifications'] if 'current_completion_precedence' not in q}
         == {r['id'] for r in records}, 'Only current33 records may inherit top-level completion precedence')
    seen = set()
    for t in tests:
        handoff = store.resolve(t['current_root_test_handoff'])
        for field in ['ordinal', 'current_statement', 'current_guards', 'current_qualified_producers',
                      'actual_receiver', 'remaining_operand', 'next_exact_test']:
            need(t[field] == handoff[field], 'Current test handoff mismatch: ' + field)
        need(t['completed_scoped_operands'] == completed_pin, 'Stale completed test inputs')
        need(t['current_guards'] == t['guards'] == t['inherited_guards'],
             'Current and operative test guards diverge')
        for producer in t['current_qualified_producers']:
            need(producer['manifest'] == quals['current_selection'], 'Stale producer mapping')
            seen.add(store.resolve(producer)['id'])
    need(seen == {r['id'] for r in records}, 'Lost current record')


def admission(store, path):
    a = store.read(path)
    need(a.get('schema') == 'Theory428OpeningAdmission-v1' and a.get('root_adjudicated') is True and
         a.get('adjudicated_by') == 'root' and a.get('automatic_promotions') == 0,
         'Explicit root opening admission required')
    need(a['implementation'] == pin(SELF), 'Helper changed')
    need(a['all_complete_successor_obligations_admitted'] is True and
         a['predecessor_clean_push_verified'] is True and a['mandatory_addenda_complete'] is True,
         'Complete scope, addenda and clean push admission required')
    need(a['goal_complete'] is False and a['completed_campaigns'] == [] and
         a['authorized_campaigns'] == AUTHORIZED, 'Wrong new six-campaign goal state')
    need(a['baseline_commit'] == BASELINE and a['successor'] == SOURCE_SCOPE,
         'Frozen clean baseline or complete predecessor scope differs')
    for key in ['successor', 'clean_closure', 'blind_admission', 'prospective_contract',
                'helper_review', 'predecessor_pointer', 'baseline_observation',
                'mandatory_addenda_registry', 'active_goal']:
        store.observe(a[key])
    for x in a['predecessor_authority_inputs']:
        store.observe(x)
    baseline = store.checked(a['baseline_observation'])
    need(baseline['baseline_commit'] == BASELINE and baseline['complete_scope'] == SOURCE_SCOPE and
         baseline['clean_before_first_campaign_write'] is True and
         baseline['HEAD_upstream_live_remote_equal'] is True, 'Baseline receipt differs')
    goal = store.checked(a['active_goal'])
    need(goal.get('root_adjudicated') is True and goal.get('adjudicated_by') == 'root' and
         goal.get('automatic_promotions') == 0 and goal['authorized_campaigns'] == AUTHORIZED and
         goal['tool_goal']['status'] == 'active' and goal['completed_campaigns'] == [] and
         goal['successor_after_batch'] == 434 and goal['successor_after_batch_opened'] is False,
         'Fresh active six-campaign goal required')
    blind = store.checked(a['blind_admission'])
    need(blind.get('schema') == 'Theory428BlindHaloRootAdjudication-v1' and
         blind.get('root_adjudicated') is True and blind.get('adjudicated_by') == 'root' and
         blind.get('automatic_promotions') == 0 and blind.get('four_clients') is True and
         blind.get('corpus_may_now_be_read') is True,
         'Fresh blind packet root admission required')
    freeze = store.checked(blind['manifest'])
    store.observe(blind['advisory'])
    need(freeze['client_count'] == 4 and freeze['corpus_read_before_freeze'] is False and
         freeze['repository_commit'] == BASELINE and freeze['automatic_promotions'] == 0,
         'Blind freeze order/baseline changed')
    for item in freeze['artifacts']:
        store.observe(item)
    script = pin(freeze['script']['path'])
    need(script['sha256'] == freeze['script']['sha256'], 'Blind script changed')
    store.observe(script)
    review = store.checked(a['helper_review'])
    need(review.get('status') in ['PASS', 'PASS-WITH-EXPLICIT-GUARDS'] and
         review.get('implementation') == a['implementation'] and
         review.get('independent_of_implementation_author') is True,
         'Independent exact helper review required')
    old = store.checked(a['successor'])
    validate_operands(store, old)
    effective = merge_addenda(store, old, a['mandatory_addenda_registry'])
    need(a['complete_counts'] == effective['counts'] and a['completed_scoped_operands'] == 75,
         'Admitted effective counts differ')
    contract = store.checked(a['prospective_contract'])
    need(contract['complete_counts'] == effective['counts'] and
         contract['complete_scope'] == SOURCE_SCOPE and contract['mandatory_addenda'] ==
         [SEARCH_ADDENDUM, DISCUSSION_EXTENSION] and contract['baseline'] == a['baseline_observation'] and
         contract['blind_admission'] == a['blind_admission'] and contract['active_goal'] == a['active_goal'],
         'Prospective contract inputs/counts differ')
    for key, expected in [('current_search', old['current_search_configuration']),
                          ('current_manual', old['current_manual']),
                          ('current_qualifications', old['complete_current_inputs']['current_qualifications']),
                          ('inherited_test_portfolio', old['current_execution_test_portfolio']),
                          ('materializer', old['current_execution_test_materializer'])]:
        need(contract[key] == expected, 'Prospective current input differs: ' + key)
    allocation = contract['paper_to_execution_allocation']
    need(allocation['minimum_fraction'] >= .25 and allocation['target_fraction_range'] == [.4, .45],
         'Protected substantive effort allocation missing')
    return a, old, effective


def opened_scope(a, old, effective, admission_pin, opening_prefix):
    scope = copy.deepcopy(effective)
    scope.update(scope_id='theory428-complete-execution-scope-v1', campaign='Theory428',
        campaign_index=1, opening_event_count=4771, opening_prefix=opening_prefix,
        previous_successor=a['successor'], actual_clean_baseline_commit=a['baseline_commit'],
        completed_campaigns_in_batch=[], blind_halo=a['blind_admission'],
        execution_status='Theory428 open under new428–433 goal; full inherited scope and mandatory search/discussion extensions remain mandatory.',
        campaign_scope_achieved=False, goal_scope_achieved=False, goal_complete=False,
        enclosing_goal_still_active=True, opening_root_admission=admission_pin,
        opening_independent_helper_review=a['helper_review'])
    s = Store()
    contract = s.checked(a['prospective_contract'])
    current_headers(scope, old, contract, a['prospective_contract'])
    scope['required_lanes']['blind_benchmark_halo']['historical_predecessor_freeze'] = copy.deepcopy(
        old['required_lanes']['blind_benchmark_halo'].get('current_freeze'))
    scope['required_lanes']['blind_benchmark_halo']['current_freeze'] = copy.deepcopy(a['blind_admission'])
    scope['closure_evidence'] = {}
    scope['closure_evidence_status'] = 'Not executed; predecessor evidence retained at exact previous_successor.'
    s.finish()
    return scope


def prepare(path, version):
    s = Store()
    a, old, effective = admission(s, path)
    snap = L.LedgerSnapshot(ROOT)
    snap.verify_prefix(old['opening_prefix'], old['opening_event_count'])
    need(snap.manifest['logical']['events'] == old['opening_event_count'] == 4770 and
         snap.manifest['version'] == 7, 'Unreconciled events after predecessor closure')
    checker, _, _ = C.load_canonical()
    events = list(snap.iter_events())
    checker.validate_scope(events, old)
    items = checker.project(events)
    event = dict(schema='ResearchCommitmentEvent-v1', sequence=4771, event='change',
        scope_id='theory428-complete-execution-scope-v1',
        reason='Open complete427 successor under the newly authorized428–433 goal after fresh blind freeze; materialize runtime and accepted-discussion extensions without dropping inherited obligations.',
        evidence=[a['successor'], a['clean_closure'], a['blind_admission'], a['prospective_contract'],
                  a['mandatory_addenda_registry'], SEARCH_ADDENDUM, DISCUSSION_EXTENSION, a['active_goal']],
        changes=dict(lines=sorted({line for cid in old['carried_commitment_ids'] for line in items[cid]['lines']}),
            inputs=['Theory428-complete-successor-opening', 't427-runtime-published427-replay', 'accepted-breakthrough-novelty-marking-extension'],
            commitment_ids=old['carried_commitment_ids']), automatic_promotions=0)
    plan = L.prepare_append(snap, L.encode(event))
    scope = opened_scope(a, old, effective, pin(path), plan.snapshot.prefix())
    out = {SCOPE: canonical(scope), **plan.outputs}
    check = C.run(L.LedgerSnapshot(ROOT, plan.manifest_ref, overlay=out), 'validate', SCOPE)
    need(check['status'] == 'PASS', 'Canonical staged scope validation failed')
    rows = []
    for dest, raw in out.items():
        staged = write(OWN + f'staged-v{version}/' + dest, raw, True)
        rows.append(dict(destination=dest, staged=staged, expected=L.pin_bytes(dest, raw), ledger_output=dest != SCOPE))
    s.finish()
    snap.finish()
    return write(OWN + f'stage-v{version}.json', dict(schema='Theory428OpeningStage-v1',
        status='STAGED-CANONICAL-PASS-ROOT-INSTALLATION-REQUIRED', implementation=pin(SELF),
        root_admission=pin(path), base_manifest=snap.manifest_ref, opening_manifest=plan.manifest_ref,
        new_alias=plan.alias.decode(), outputs=rows, canonical_staged_validation=check,
        inputs=list(s.pins.values()), dependencies=[pin(p) for p in DEPS],
        complete_counts=scope['counts'], scope=L.pin_bytes(SCOPE, out[SCOPE]),
        automatic_promotions=0, goal_complete=False))


def install(stagepath, admissionpath, root_only):
    need(root_only, 'Root-only operation')
    s = Store()
    m, a = s.read(stagepath), s.read(admissionpath)
    need(m.get('schema') == 'Theory428OpeningStage-v1', 'Wrong staged schema')
    need(a.get('schema') == 'Theory428OpeningInstallationAdmission-v1' and
         a.get('root_adjudicated') is True and a.get('adjudicated_by') == 'root' and
         a.get('automatic_promotions') == 0, 'Explicit root staged-preview admission required')
    need(a['stage'] == pin(stagepath) and a['implementation'] == pin(SELF) and
         a['opening_admission'] == m['root_admission'], 'Preview/helper/admission mismatch')
    original, old, effective = admission(s, m['root_admission']['path'])
    need(m['implementation'] == pin(SELF), 'Staged implementation changed')
    for p in m['dependencies'] + m['inputs']:
        s.observe(p)
    outputs, suffix = {}, None
    for row in m['outputs']:
        s.observe(row['staged'])
        raw = (ROOT / row['staged']['path']).read_bytes()
        dest = row['destination']
        need(dest not in outputs and L.pin_bytes(dest, raw) == row['expected'], 'Duplicate or changed staged output')
        need(row['staged']['path'].startswith(OWN + 'staged-v') and
             row['staged']['path'].endswith('/' + dest), 'Invalid staging path')
        need(row['ledger_output'] == (dest != SCOPE), 'Incorrect output role')
        if dest != SCOPE:
            need(dest.startswith(L.DIRECTORY + '/'), 'Unexpected destination')
        if dest.endswith('.jsonl'):
            need(suffix is None, 'Multiple opening suffixes')
            suffix = raw
        target, _ = location(dest)
        need(not target.exists() or target.read_bytes() == raw, 'Immutable destination conflict')
        outputs[dest] = raw
    need(SCOPE in outputs and len(outputs) == 3 and suffix is not None, 'Expected scope, suffix, manifest')
    # Independently recompute scope bytes before any installation, including the
    # exact guard-bearing old scope and mandatory existing-question addenda and unchanged inherited counts.
    proposed = L.LedgerSnapshot(ROOT, m['opening_manifest'], overlay=outputs)
    expected = opened_scope(original, old, effective, m['root_admission'], proposed.prefix())
    need(outputs[SCOPE] == canonical(expected) and m['scope'] == L.pin_bytes(SCOPE, outputs[SCOPE]) and
         m['complete_counts'] == expected['counts'], 'Staged scope differs from admitted complete scope')
    check = C.run(proposed, 'validate', SCOPE)
    need(check['status'] == 'PASS', 'Canonical staged scope failed before installation')
    s.finish()
    with L.root_lock(ROOT) as lock:
        current = L.LedgerSnapshot(ROOT)
        if current.manifest_ref == m['opening_manifest']:
            need((ROOT / SCOPE).read_bytes() == outputs[SCOPE], 'Installed scope mismatch')
            current.finish()
            result = dict(status='ALREADY-INSTALLED', manifest=current.manifest_ref)
        else:
            need(current.manifest_ref == m['base_manifest'] == old['opening_prefix']['manifest'], 'Changed ledger head')
            plan = L.prepare_append(current, suffix)
            need(plan.manifest_ref == m['opening_manifest'] and plan.alias.decode() == m['new_alias'] and
                 plan.outputs == {k: v for k, v in outputs.items() if k != SCOPE}, 'Rebuilt ledger preview differs')
            s.finish()
            L.atomic_write(ROOT, SCOPE, outputs[SCOPE], immutable=True)
            result = L.install(plan, lock)
    check = C.run(L.LedgerSnapshot(ROOT, m['opening_manifest']), 'validate', SCOPE)
    need(check['status'] == 'PASS', 'Actual canonical scope failed')
    s.finish()
    return dict(status='INSTALLED-CANONICAL-PASS', ledger=result, scope=pin(SCOPE), canonical=check,
        authoritative_frontier_pointer_not_modified=True, automatic_promotions=0, goal_complete=False)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    q = sub.add_parser('prepare')
    q.add_argument('--admission', required=True)
    q.add_argument('--version', type=int, default=1)
    q = sub.add_parser('install')
    q.add_argument('--stage', required=True)
    q.add_argument('--admission', required=True)
    q.add_argument('--root-only', action='store_true')
    a = p.parse_args()
    print(json.dumps(prepare(a.admission, a.version) if a.command == 'prepare' else
                     install(a.stage, a.admission, a.root_only), indent=2))
