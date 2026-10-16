#!/usr/bin/env python3
"""Pure helper/hostile review. Never calls prepare, install, or ledger mutation.

The positive admission object exists only in memory, with an explicitly synthetic
review reference intercepted by a test Store. It is not a root admission artifact.
"""
from pathlib import Path
import ast
import copy
import importlib.util
import json
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OPENING = ROOT / 'campaign-code/theory427/opening'
sys.path.insert(0, str(OPENING))
import transport_v1 as T


def main():
    protected = ['research-frontier-current.json', T.L.ALIAS,
                 T.SOURCE_SCOPE['path'], T.OBSERVER_ADDENDUM['path']]
    before = {p: T.pin(p) for p in protected}
    store = T.Store()
    old = store.checked(T.SOURCE_SCOPE)
    registry = T.pin('campaign-code/theory427/root/mandatory-addenda-registry-v1.json')
    effective = T.merge_addenda(store, old, registry)
    T.validate_operands(store, old)
    contract_pin = T.pin('campaign-code/theory427/root/prospective-contract-v1.json')
    contract = store.checked(contract_pin)
    review_pin = dict(path='IN-MEMORY-REVIEW-FIXTURE-NOT-A-FILE', bytes=0, sha256='0' * 64)
    admission_pin = dict(path='IN-MEMORY-ADMISSION-FIXTURE-NOT-A-FILE', bytes=0, sha256='0' * 64)
    admitted = dict(schema='Theory427OpeningAdmission-v1', root_adjudicated=True,
        adjudicated_by='root', automatic_promotions=0, implementation=T.pin(T.SELF),
        all_complete_successor_obligations_admitted=True, predecessor_clean_push_verified=True,
        mandatory_addenda_complete=True, goal_complete=False, completed_campaigns=[424,425,426],
        baseline_commit=T.BASELINE, successor=T.SOURCE_SCOPE,
        clean_closure=T.pin('campaign-code/theory426/actual-clean-closure-v1.json'),
        blind_admission=T.pin('campaign-code/theory427/root/blind-adjudication-v1.json'),
        prospective_contract=contract_pin, helper_review=review_pin,
        predecessor_pointer=T.pin('research-frontier-current.json'),
        baseline_observation=T.pin('campaign-code/theory427/root/baseline-observation-v1.json'),
        mandatory_addenda_registry=registry, predecessor_authority_inputs=[],
        complete_counts=effective['counts'], completed_scoped_operands=42)
    fixture_review = dict(status='PASS', implementation=T.pin(T.SELF),
                          independent_of_implementation_author=True)

    class FixtureStore:
        def __init__(self, a, replacements=None):
            self.a = a
            self.replacements = replacements or {}

        def read(self, path):
            T.need(path == admission_pin['path'], 'Unexpected fixture read')
            return self.a

        def checked(self, exact):
            if exact == review_pin:
                return fixture_review
            return self.replacements.get(exact['path'], store.checked(exact))

        def observe(self, exact):
            return exact if exact == review_pin else store.observe(exact)

        def resolve(self, exact):
            return store.resolve(exact)

    actual, original, merged = T.admission(FixtureStore(admitted), admission_pin['path'])
    T.need(actual == admitted and original == old and merged == effective, 'Positive admission drift')
    prefix = copy.deepcopy(old['opening_prefix'])
    prefix['events'] = 4706
    new = T.opened_scope(admitted, old, effective, admission_pin, prefix)
    changed = set(T.CURRENT_CONTRACT_FIELDS) | {
        'historical_theory426_opening_metadata', 'prospective_research_contract',
        'prospective_campaign_contract', 'campaign_opened', 'current_goal_authorization',
        'mandatory_successor_addenda', 'mandatory_successor_addenda_must_be_materialized',
        'mandatory_opening_addenda_registry', 'complete_current_inputs', 'counts',
        'opening_effective_counts', 'opening_count_precedence', 'scope_id', 'campaign_index',
        'opening_event_count', 'opening_prefix', 'previous_successor', 'actual_clean_baseline_commit',
        'completed_campaigns_in_batch', 'blind_halo', 'execution_status', 'campaign_scope_achieved',
        'goal_scope_achieved', 'goal_complete', 'enclosing_goal_still_active',
        'opening_root_admission', 'opening_independent_helper_review', 'required_lanes',
        'closure_evidence', 'closure_evidence_status'}
    for key, value in old.items():
        if key not in changed:
            T.need(new[key] == value, 'Inherited scope field changed: ' + key)
    T.need({k:v for k,v in new['complete_current_inputs'].items()
            if k != 'mandatory_opening_addenda_registry'} == old['complete_current_inputs'],
           'Inherited complete input replaced')
    lanes = copy.deepcopy(new['required_lanes'])
    lanes['blind_benchmark_halo'].pop('historical_predecessor_freeze')
    lanes['blind_benchmark_halo']['current_freeze'] = old['required_lanes']['blind_benchmark_halo']['current_freeze']
    T.need(lanes == old['required_lanes'], 'Inherited lane requirements changed')
    T.need(new['successor_campaign'] == 428 and new['successor_opened'] is False and
           new['goal_complete'] is False and new['current_goal_authorization']['campaign_index'] == 4,
           'Campaign authorization headers')
    for key, value in contract.items():
        if key in T.CURRENT_CONTRACT_FIELDS:
            T.need(new[key] == value, 'Current contract header drift: ' + key)
    rejections = []

    def reject(name, action):
        try:
            action()
        except (ValueError, KeyError) as exc:
            rejections.append(dict(name=name, rejected=True, reason=str(exc)))
        else:
            raise AssertionError('Hostile mutation accepted: ' + name)

    for key, value in [('root_adjudicated', False), ('adjudicated_by', 'agent'),
                       ('automatic_promotions', 1), ('mandatory_addenda_complete', False),
                       ('all_complete_successor_obligations_admitted', False),
                       ('predecessor_clean_push_verified', False), ('goal_complete', True),
                       ('completed_campaigns', [424,425]), ('baseline_commit', '0' * 40),
                       ('completed_scoped_operands', 41)]:
        candidate = copy.deepcopy(admitted); candidate[key] = value
        reject('admission_' + key, lambda c=candidate: T.admission(FixtureStore(c), admission_pin['path']))
    candidate = copy.deepcopy(admitted); candidate.pop('root_adjudicated')
    reject('missing_root_admission', lambda: T.admission(FixtureStore(candidate), admission_pin['path']))
    candidate = copy.deepcopy(admitted); candidate['implementation']['sha256'] = '0' * 64
    reject('stale_implementation_pin', lambda: T.admission(FixtureStore(candidate), admission_pin['path']))
    candidate = copy.deepcopy(admitted); candidate['complete_counts']['current_discoveries'] = 1296
    reject('stale_effective_counts', lambda: T.admission(FixtureStore(candidate), admission_pin['path']))
    candidate = copy.deepcopy(old); candidate['counts']['tests'] = 88
    reject('changed_inherited_count', lambda: T.merge_addenda(store, candidate, registry))
    candidate = copy.deepcopy(old)
    candidate['complete_current_inputs']['current_qualifications']['sha256'] = '0' * 64
    reject('stale_current_input_pin', lambda: T.validate_operands(store, candidate))
    candidate = copy.deepcopy(store.checked(registry)); candidate['mandatory_addenda'] = []
    reject('mandatory_addendum_dropped', lambda: T.merge_addenda(
        FixtureStore(admitted, {registry['path']: candidate}), old, registry))
    candidate = copy.deepcopy(store.checked(T.OBSERVER_ADDENDUM)); candidate['questions'][0]['tests'] = [83,89]
    reject('mandatory_addendum_consumer_dropped', lambda: T.merge_addenda(
        FixtureStore(admitted, {T.OBSERVER_ADDENDUM['path']: candidate}), old, registry))
    for key, value in [('campaign_goal_status', 'complete'), ('successor_campaign', 427),
                       ('successor_opened', True), ('complete_successor_freeze_pending', False),
                       ('successor_authorized_in_current_batch', True),
                       ('successor_requires_new_authorization', False)]:
        candidate = copy.deepcopy(contract); candidate[key] = value
        reject('current_contract_' + key, lambda c=candidate:
               T.current_headers(copy.deepcopy(effective), old, c, contract_pin))
    original_materializer = T.materialize_tests
    tests = original_materializer(store.checked(old['current_execution_test_portfolio']), store)
    for field in ['current_statement', 'current_guards', 'guards', 'inherited_guards']:
        def mutated_materializer(portfolio, reader, field=field):
            altered = copy.deepcopy(tests)
            altered[0][field] = ['HOSTILE-GUARD-OR-STATEMENT']
            return altered
        T.materialize_tests = mutated_materializer
        try:
            reject('changed_test_' + field, lambda: T.validate_operands(store, old))
        finally:
            T.materialize_tests = original_materializer
    # Static execution order, because actual prepare/install are forbidden here.
    tree = ast.parse((ROOT / T.SELF).read_text())
    functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    source = (ROOT / T.SELF).read_text()
    prepare = ast.get_source_segment(source, functions['prepare'])
    install = ast.get_source_segment(source, functions['install'])
    T.need(prepare.index('admission(s, path)') < prepare.index('L.prepare_append') <
           prepare.index('C.run(') < prepare.index('staged = write('),
           'Staged canonical validation must precede preview writes')
    T.need(install.index("need(root_only") < install.index('admission(s,') <
           install.index('expected = opened_scope') < install.index('check = C.run(') <
           install.index('with L.root_lock') < install.index('L.atomic_write') < install.index('L.install'),
           'Root/semantic/canonical installation gate order')
    T.need('research-frontier-current.json' not in source, 'Unexpected frontier pointer access')
    store.finish()
    T.need(before == {p:T.pin(p) for p in protected}, 'Protected ledger/pointer/input changed')
    return dict(schema='Theory427IndependentTransportReviewChecks-v1', status='PASS',
        implementation=T.pin(T.SELF), check_implementation=T.pin(
            'campaign-code/theory427/review-opening/independent_transport_review_v1.py'),
        hostile_rejections=rejections, inherited_scope_fields_preserved=len(old)-len(set(old)&changed),
        complete_counts=new['counts'], pure_opening_scope_rederived=True,
        root_positive_admission='IN-MEMORY TEST FIXTURE ONLY; not a root artifact',
        canonical_staged_validation='Static pre-write and pre-install ordering checked; actual run reserved to root',
        prepare_called=False, install_called=False, protected_inputs_unchanged=before,
        automatic_promotions=0, mathematical_execution_credit=0, paper_to_execution_credit=0)


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
