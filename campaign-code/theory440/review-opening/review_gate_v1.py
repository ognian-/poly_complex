#!/usr/bin/env python3
"""Independent positive/hostile review of the pinned440 opening gate."""
from copy import deepcopy
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'campaign-code/theory440/continuity'))
import detour_gate_v1 as gate
import stage_closure_v1 as stager


def main():
    scope_path = 'campaign-code/theory440/continuity/execution-scope-v1.json'
    scope = gate.decode((ROOT / scope_path).read_bytes())
    contract_path = scope['prospective_contract']['path']
    contract = gate.decode(gate.read_pin(ROOT, scope['prospective_contract']))
    reviewed_paths = [scope_path, contract_path,
        'campaign-code/theory440/continuity/detour_gate_v1.py',
        'campaign-code/theory440/continuity/stage_closure_v1.py',
        'campaign-code/theory440/continuity/trajectory-plan-v1.json',
        'campaign-code/theory440/continuity/closure-plan-template-v1.json']
    before = [gate.pin_bytes(p, (ROOT / p).read_bytes()) for p in reviewed_paths]
    canonical, cache, canonical_before = gate.load_canonical()
    snapshot = gate.LedgerSnapshot(ROOT, scope['opening_prefix']['manifest'])
    events = list(snapshot.iter_events())

    class FrozenEvents:
        overlay = {}
        def iter_events(self):
            return iter(events)
        def verify_prefix(self, *args):
            return snapshot.verify_prefix(*args)

    frozen = FrozenEvents()
    positive = gate.check(ROOT, scope, frozen, 'opening', canonical=canonical)
    results = []

    def reject(name, mutation, mode='opening'):
        candidate = deepcopy(scope)
        mutation(candidate)
        try:
            gate.check(ROOT, candidate, frozen, mode, canonical=canonical)
        except (ValueError, KeyError) as exc:
            results.append(dict(case=name, status='REJECTED', reason=str(exc)))
        else:
            results.append(dict(case=name, status='ACCEPTED-HOSTILE'))

    def change_contract(name, mutation):
        candidate = deepcopy(contract)
        mutation(candidate)
        path = 'campaign-code/theory440/review-opening/hostile-' + name + '-v1.json'
        raw = gate.encode(candidate)
        (ROOT / path).write_bytes(raw)
        reject(name, lambda s: s.update(prospective_contract=gate.pin_bytes(path, raw)))

    reject('scope-wrong-schema', lambda s: s.update(schema='ResearchDetourExecutionScope-v999'))
    reject('drop-active-id', lambda s: s['active_commitment_ids'].pop())
    reject('drop-deferred-id', lambda s: s['deferred_commitment_ids'].pop())
    reject('duplicate-deferred-id', lambda s: s['deferred_commitment_ids'].append(s['deferred_commitment_ids'][0]))
    reject('drop-deferred-watch-id', lambda s: s['inherited_deferred_watch_changes'].pop(next(iter(s['inherited_deferred_watch_changes']))))
    reject('drop-new6066-watch', lambda s: s['inherited_deferred_watch_changes'][next(iter(s['inherited_deferred_watch_changes']))].remove(6066))
    reject('drop-archived6055-watch', lambda s: s.update(activated_from_deferred_watch_changes={}))
    reject('wrong-baseline', lambda s: s.update(baseline_commit='0' * 40))
    reject('wrong-prefix', lambda s: s['opening_prefix'].update(sha256='0' * 64))
    reject('wrong-next-scope', lambda s: s.update(scope_id='theory441-paper-detour'))
    reject('changed-return-condition', lambda s: s.update(return_condition='Drop remaining questions after campaign count.'))
    reject('unreviewed-gate-required', lambda s: s.update(continuation_gate_required=True))
    for value, name in [(False,'boolean-zero'), (0.0,'floating-zero'), (True,'boolean-one'), (1,'integer-one')]:
        reject(name+'-promotion', lambda s, v=value: s.update(automatic_promotions=v))
    reject('false-full-frontier-credit', lambda s: s.update(full_frontier_execution_claimed=True))
    reject('false-user-acceptance', lambda s: s.update(user_acceptance_recorded=True))
    reject('numeric-false-full-frontier', lambda s: s.update(full_frontier_execution_claimed=0))
    reject('detour-exit-without-user', lambda s: s.update(detour_status='completed'))
    reject('opening-already-closed', lambda s: s.update(closure={'deferred_execution_credit':0}))
    change_contract('valid-pin-wrong-contract-schema', lambda c: c.update(schema='Theory440ProspectiveContinuityContract-v999'))
    change_contract('valid-pin-drop-facet', lambda c: c['active_commitments'][next(iter(c['active_commitments']))]['facets'].pop())
    change_contract('valid-pin-duplicate-facet', lambda c: c['active_commitments'][next(iter(c['active_commitments']))]['facets'].append(c['active_commitments'][next(iter(c['active_commitments']))]['facets'][0]))
    change_contract('valid-pin-change-completion', lambda c: c['active_commitments'][next(iter(c['active_commitments']))].update(completion_test='One smaller example completes this parent.'))
    change_contract('valid-pin-change-original-question', lambda c: c['active_commitments'][next(iter(c['active_commitments']))].update(question='A narrower substituted question.'))
    change_contract('valid-pin-change-dependencies', lambda c: c['active_commitments'][next(iter(c['active_commitments']))].update(dependencies=['invented-producer']))
    change_contract('valid-pin-change-watch-lines', lambda c: c['active_commitments'][next(iter(c['active_commitments']))].update(watch_lines=['invented-line']))
    change_contract('valid-pin-change-watch-inputs', lambda c: c['active_commitments'][next(iter(c['active_commitments']))].update(watch_inputs=['invented-input']))
    change_contract('valid-pin-drop-active-contract', lambda c: c['active_commitments'].pop(next(iter(c['active_commitments']))))
    change_contract('valid-pin-wrong-adjudicator', lambda c: c.update(adjudication_owner='learned-policy'))
    change_contract('valid-pin-boolean-contract-authority', lambda c: c.update(automatic_promotions=False))
    change_contract('valid-pin-misleading-canonical-count', lambda c: c['canonical_summary'].update(unfinished=3))
    change_contract('valid-pin-floating-canonical-count', lambda c: c['canonical_summary'].update(active=3.0))
    change_contract('valid-pin-inconsistent-source-total', lambda c: c['protected_effort']['allocation'][0].update(source_to_execution_units=0))
    change_contract('valid-pin-boolean-source-units', lambda c: c['protected_effort']['allocation'][0].update(source_to_execution_units=True))
    change_contract('valid-pin-floating-total-units', lambda c: c['protected_effort'].update(planned_total_units=float(c['protected_effort']['planned_total_units'])))
    change_contract('valid-pin-misleading-fraction', lambda c: c['protected_effort'].update(planned_fraction=0.99))
    change_contract('valid-pin-weaken-minimum-fraction', lambda c: c['protected_effort'].update(minimum_fraction=0.0))
    change_contract('valid-pin-no-actual-reconciliation', lambda c: c['protected_effort'].update(actual_reconciliation_required=False))

    def underfund(c):
        effort = c['protected_effort']
        for row in effort['allocation']:
            row['source_to_execution_units'] = 0
        effort['allocation'][0]['source_to_execution_units'] = 1
        effort['planned_source_to_execution_units'] = 1
        effort['planned_fraction'] = 1 / effort['planned_total_units']
    change_contract('valid-pin-consistent-under25percent', underfund)
    for value, name in [(False,'boolean-zero'), (0.0,'floating-zero'), (1,'positive')]:
        reject('closure-'+name+'-deferred-credit', lambda s, v=value: s.update(closure={'deferred_execution_credit':v}), mode='closure')

    template = 'campaign-code/theory440/continuity/closure-plan-template-v1.json'
    forbidden_output = 'campaign-code/theory440/review-opening/should-not-be-staged'
    try:
        stager.stage(template, forbidden_output)
    except ValueError as exc:
        assert str(exc) == 'An actual root-approved closure plan is required', str(exc)
        results.append(dict(case='premature-template-closure', status='REJECTED', reason=str(exc)))
    else:
        results.append(dict(case='premature-template-closure', status='ACCEPTED-HOSTILE'))
    assert not (ROOT / forbidden_output).exists()
    for name, raw in [('duplicate-json-member', b'{"automatic_promotions":1,"automatic_promotions":0}'),
                      ('nonfinite-json-number', b'{"planned_fraction":NaN}')]:
        try:
            gate.decode(raw)
        except ValueError as exc:
            results.append(dict(case=name, status='REJECTED', reason=str(exc)))
        else:
            results.append(dict(case=name, status='ACCEPTED-HOSTILE'))

    snapshot.finish()
    assert cache.trail(cache.CHECKER) == canonical_before
    after = [gate.pin_bytes(p, (ROOT / p).read_bytes()) for p in reviewed_paths]
    assert before == after, 'Opening candidate changed during independent review'
    accepted = [x for x in results if x['status'] != 'REJECTED']
    receipt = dict(schema='Theory440IndependentOpeningReview-v1',
        status='FAIL' if accepted else 'PASS-ADVISORY', positive_opening=positive,
        hostile_controls=results, rejected=len(results)-len(accepted), accepted_hostiles=len(accepted), pins=after,
        test_boundary='One physically verified immutable6069event ledger snapshot; each gate call uses complete canonical projection. Valid-pin fixtures exercise semantic rejections. Historical mathematics is not replayed.',
        root_admission_required=True, closure_engine_fully_reviewed=False,
        closure_engine_scope='Malformed deferred credit and unapproved template refusal only; actual closure requires fresh evidence and review.',
        mathematical_authority_created=False, automatic_promotions=0)
    (HERE / 'opening-review-receipt-v1.json').write_text(json.dumps(receipt, indent=2, sort_keys=True)+'\n')
    (HERE / 'opening-check-output-v1.json').write_text(json.dumps(positive, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(status=receipt['status'], rejected=receipt['rejected'], accepted_hostiles=accepted), indent=2))
    if accepted:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
