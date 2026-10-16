#!/usr/bin/env python3
"""Bounded Theory427 opening transport over the reviewed segmented-ledger API.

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
OWN = 'campaign-code/theory427/opening/'
SELF = OWN + 'transport_v1.py'
SCOPE = OWN + 'scope-v1.json'
DEPS = {
    'campaign-code/theory426/publication-engineering/common_v1.py':
        'd160afcd590aa07cfe04ca8727030585f2123e4d72284f7d80bc248fcde4ce82',
    'campaign-code/theory426/publication-engineering/materialize_successor_v1.py':
        'dffa4af1388103d3b6ac673323a2e4ee3f362edc450d67c64fc8acd87bd238d5',
    'campaign-code/theory424/ledger-engineering/segmented_ledger_v1.py':
        'bf5ef2774c3af611e501d867bf81789fd98d2f38e00909fba67b1293a0abd8c1',
    'campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py':
        '43f9bb13cd6e6e20e9503e5c90c567d2204de0b7804d121d75328855fb0cdf94',
}
for _p, _digest in DEPS.items():
    if sha256((ROOT / _p).read_bytes()).hexdigest() != _digest:
        raise ValueError('Changed dependency: ' + _p)
sys.path.insert(0, str(ROOT / 'campaign-code/theory426/publication-engineering'))
from common_v1 import Store, pin, need, canonical, location, ref
from materialize_successor_v1 import materialize_tests
sys.path.insert(0, str(ROOT / 'campaign-code/theory424/ledger-engineering'))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C

SOURCE_SCOPE = dict(path='planning/after-theory426/scope-v1.json', bytes=419333,
    sha256='a19bc0513ec000fd9521f70175cbd8e4c883dc9addea5f44fcc33981dac8f142')
OBSERVER_ADDENDUM = dict(path='planning/after-theory426/mandatory-observer-addendum-v1.json',
    bytes=2290, sha256='6574de2fa49ea86d69e99c977140213aa9d2f73ab816562f58f8eade4ba70bd8')
BASELINE = '6fc0aa12a69e3f15cde1ce3292326a379c64b4fe'
EXPECTED = dict(tests=89, pending_bindings=2272, pending_facets=557,
    historical_contexts=5353, active_contexts=5067, completed_contexts=286,
    discussion_consumers=54, current_discoveries=1296,
    current_discovery_consumer_pairs=7567, current_source_identities=207,
    current_source_consumer_pairs=1581, qualifications=846, current_records=32)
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
    need(contract.get('schema') == 'Theory427RootProspectiveContract-v1' and
         contract.get('root_adjudicated') is True and contract.get('adjudicated_by') == 'root' and
         contract.get('automatic_promotions') == 0 and contract.get('campaign') == 427,
         'Explicit root427 prospective contract required')
    historical = CURRENT_CONTRACT_FIELDS + [
        'blind_halo', 'prospective_research_contract', 'prospective_campaign_contract',
        'campaign_opened', 'current_goal_authorization']
    scope['historical_theory426_opening_metadata'] = {k: copy.deepcopy(old.get(k)) for k in historical}
    for key in CURRENT_CONTRACT_FIELDS:
        need(key in contract, 'Missing prospective current field: ' + key)
        scope[key] = copy.deepcopy(contract[key])
    need(contract['campaign_goal_status'] == 'active', 'Enclosing goal must remain active')
    need(contract['successor_campaign'] == 428 and contract['successor_opened'] is False and
         contract['complete_successor_freeze_pending'] is True and
         contract['successor_authorized_in_current_batch'] is False and
         contract['successor_requires_new_authorization'] is True,
         'Successor428 must remain unopened and outside the424-427 execution authorization')
    scope['prospective_research_contract'] = copy.deepcopy(contract_pin)
    scope['prospective_campaign_contract'] = copy.deepcopy(contract_pin)
    scope['campaign_opened'] = True
    # The inherited goal authorization retains its exact origin; current context
    # explicitly names the fourth campaign and never authorizes428 execution.
    scope['current_goal_authorization'] = copy.deepcopy(old['current_goal_authorization'])
    scope['current_goal_authorization'].update(campaign_index=4,
        goal_continuation=copy.deepcopy(contract['goal_continuation']),
        eligible_for_tool_goal_completion=False)


def merge_addenda(store, old, registry_pin):
    need(old['campaign'] == 'Theory427' and old['campaign_opened'] is False and
         old['successor_opened'] is False, 'Expected unopened427 predecessor scope')
    for key, value in EXPECTED.items():
        need(old['counts'][key] == value, 'Changed inherited count: ' + key)
    need(old['mandatory_successor_addenda'] == [], 'Unexpected predecessor addenda')
    registry = store.checked(registry_pin)
    need(registry.get('schema') == 'Theory427MandatoryOpeningAddenda-v1' and
         registry.get('root_adjudicated') is True and registry.get('adjudicated_by') == 'root' and
         registry.get('completeness_adjudicated') is True and registry.get('automatic_promotions') == 0,
         'Complete root mandatory-addendum registry required')
    need(registry['mandatory_addenda'] == [OBSERVER_ADDENDUM], 'Mandatory observer addendum lost/changed')
    addendum = store.checked(OBSERVER_ADDENDUM)
    need(addendum['inherited_complete_scope'] == SOURCE_SCOPE and
         addendum['additional_discovery_count'] == 1 and addendum['additional_consumer_count'] == 3 and
         addendum['automatic_promotions'] == 0, 'Addendum inherited scope/count mismatch')
    questions = addendum['questions']
    need(len(questions) == 1 and questions[0]['id'] == 'batch425-source-gram-expanded-observer-kernel' and
         questions[0]['tests'] == [83, 87, 89] and questions[0]['question_closed'] is False,
         'Observer question or consumers lost')
    for key in ['producer', 'evidence', 'root_admission']:
        store.observe(questions[0][key])
    decision = store.checked(questions[0]['root_admission'])
    need(decision.get('root_adjudicated') is True and decision.get('adjudicated_by') == 'root' and
         decision.get('automatic_promotions') == 0, 'Observer source audit lacks root admission')
    scope = copy.deepcopy(old)
    scope['mandatory_successor_addenda'] = [copy.deepcopy(OBSERVER_ADDENDUM)]
    scope['mandatory_successor_addenda_must_be_materialized'] = True
    scope['mandatory_opening_addenda_registry'] = copy.deepcopy(registry_pin)
    scope['complete_current_inputs']['mandatory_opening_addenda_registry'] = copy.deepcopy(registry_pin)
    scope['counts']['current_discoveries'] += 1
    scope['counts']['discovery_groups'] += 1
    scope['counts']['current_discovery_consumer_pairs'] += 3
    scope['counts']['discovery_consumer_pairs'] += 3
    scope['opening_effective_counts'] = copy.deepcopy(scope['counts'])
    scope['opening_count_precedence'] = (
        'Current counts include the mandatory observer addendum:1297 discoveries/7570 consumers. '
        'The exact426 portfolio/discovery handoff and inherited actual_final_successor_counts '
        'retain1296/7567; consume the mandatory addendum as well. No source identity is added.')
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
    need(len(completed['rows']) == 42 and len(quals['qualifications']) == 846,
         'Current completed operands or qualifications lost')
    need(inputs['current_completed_scoped_operands'] == quals['current_completed_scoped_operands'] ==
         completed_pin, 'Completed operand precedence differs')
    need(all(q['current_completion_precedence'] == completed_pin for q in quals['qualifications']),
         'Stale completion precedence in current qualification')
    store.observe(quals['current_guard_precedence'])
    portfolio = store.checked(old['current_execution_test_portfolio'])
    tests = materialize_tests(portfolio, store)
    need(len(tests) == 89 and portfolio['distinct_mathematical_record_count'] == 32,
         'Current32-record/89-test multiplicity changed')
    records = store.checked(quals['current_selection'])['records']
    need(len(records) == len({r['id'] for r in records}) == 32, 'Current record identity differs')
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
    need(a.get('schema') == 'Theory427OpeningAdmission-v1' and a.get('root_adjudicated') is True and
         a.get('adjudicated_by') == 'root' and a.get('automatic_promotions') == 0,
         'Explicit root opening admission required')
    need(a['implementation'] == pin(SELF), 'Helper changed')
    need(a['all_complete_successor_obligations_admitted'] is True and
         a['predecessor_clean_push_verified'] is True and a['mandatory_addenda_complete'] is True,
         'Complete scope, addenda and clean push admission required')
    need(a['goal_complete'] is False and a['completed_campaigns'] == [424, 425, 426],
         'Wrong enclosing goal state')
    need(a['baseline_commit'] == BASELINE and a['successor'] == SOURCE_SCOPE,
         'Frozen clean baseline or complete predecessor scope differs')
    for key in ['successor', 'clean_closure', 'blind_admission', 'prospective_contract',
                'helper_review', 'predecessor_pointer', 'baseline_observation', 'mandatory_addenda_registry']:
        store.observe(a[key])
    for p in a['predecessor_authority_inputs']:
        store.observe(p)
    baseline = store.checked(a['baseline_observation'])
    need(baseline['baseline_commit'] == BASELINE and baseline['complete_scope'] == SOURCE_SCOPE and
         baseline['actual_closure'] == a['clean_closure'] and
         baseline['clean_HEAD_upstream_live_remote_verified'] is True, 'Baseline receipt differs')
    blind = store.checked(a['blind_admission'])
    need(blind.get('schema') == 'Theory427RootBlindAdjudication-v1' and
         blind.get('root_adjudicated') is True and blind.get('adjudicated_by') == 'root' and
         blind.get('automatic_promotions') == 0 and blind.get('all_four_clients') is True and
         blind.get('blind_packet_frozen_before_corpus') is True,
         'Fresh blind packet root admission required')
    for key in ['seal', 'packet', 'script', 'output']:
        store.observe(blind[key])
    review = store.checked(a['helper_review'])
    need(review.get('status') in ['PASS', 'PASS-WITH-EXPLICIT-GUARDS'] and
         review.get('implementation') == a['implementation'] and
         review.get('independent_of_implementation_author') is True,
         'Independent exact helper review required')
    old = store.checked(a['successor'])
    validate_operands(store, old)
    effective = merge_addenda(store, old, a['mandatory_addenda_registry'])
    need(a['complete_counts'] == effective['counts'] and a['completed_scoped_operands'] == 42,
         'Admitted effective counts differ')
    contract = store.checked(a['prospective_contract'])
    need(contract['complete_counts'] == effective['counts'] and
         contract['complete_scope'] == SOURCE_SCOPE and
         contract['mandatory_addenda'] == [OBSERVER_ADDENDUM] and
         contract['baseline'] == a['baseline_observation'] and
         contract['blind_admission'] == a['blind_admission'], 'Prospective contract inputs/counts differ')
    for key, expected in [('current_search', old['current_search_configuration']),
                          ('current_manual', old['current_manual']),
                          ('current_qualifications', old['complete_current_inputs']['current_qualifications']),
                          ('inherited_test_portfolio', old['current_execution_test_portfolio']),
                          ('materializer', old['current_execution_test_materializer'])]:
        need(contract[key] == expected, 'Prospective current input differs: ' + key)
    return a, old, effective


def opened_scope(a, old, effective, admission_pin, opening_prefix):
    scope = copy.deepcopy(effective)
    scope.update(scope_id='theory427-complete-execution-scope-v1', campaign='Theory427',
        campaign_index=4, opening_event_count=4706, opening_prefix=opening_prefix,
        previous_successor=a['successor'], actual_clean_baseline_commit=a['baseline_commit'],
        completed_campaigns_in_batch=[424, 425, 426], blind_halo=a['blind_admission'],
        execution_status='Theory427 open; all inherited questions, facets, sources and observer addendum remain mandatory.',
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
    need(snap.manifest['logical']['events'] == old['opening_event_count'] == 4705 and
         snap.manifest['version'] == 5, 'Unreconciled events after predecessor closure')
    checker, _, _ = C.load_canonical()
    events = list(snap.iter_events())
    checker.validate_scope(events, old)
    items = checker.project(events)
    event = dict(schema='ResearchCommitmentEvent-v1', sequence=4706, event='change',
        scope_id='theory427-complete-execution-scope-v1',
        reason='Open complete426 successor and admitted observer question under the424-427 goal after fresh blind freeze.',
        evidence=[a['successor'], a['clean_closure'], a['blind_admission'], a['prospective_contract'],
                  a['mandatory_addenda_registry'], OBSERVER_ADDENDUM],
        changes=dict(lines=sorted({line for cid in old['carried_commitment_ids'] for line in items[cid]['lines']}),
            inputs=['Theory427-complete-successor-opening', 'batch425-source-gram-expanded-observer-kernel'],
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
    return write(OWN + f'stage-v{version}.json', dict(schema='Theory427OpeningStage-v1',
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
    need(m.get('schema') == 'Theory427OpeningStage-v1', 'Wrong staged schema')
    need(a.get('schema') == 'Theory427OpeningInstallationAdmission-v1' and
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
    # exact guard-bearing old scope and the mandatory addendum/count increment.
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
