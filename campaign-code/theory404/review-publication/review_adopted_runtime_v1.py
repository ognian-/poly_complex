#!/usr/bin/env python3
"""Independent actual-receipt checks and changed-input authority regressions.

All hostile mutations live in memory. This script never rewrites root decisions,
sealed runtime receipts, atlas aliases, or the commitment ledger.
"""
from pathlib import Path
from hashlib import sha256
import copy, gzip, json, sys

ROOT = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory404/'
OUT = D + 'review-publication/adopted-runtime-review-v1.json'
sys.path[:0] = [str(ROOT/D/'publication-prep'), str(ROOT/D/'publication-engineering')]
from publication_evidence_v1 import load_adoption, service_contract_bridge, trajectory_v2_check, trajectory_publication_view
from campaign_context_v1 import load_capture
from publication_evidence_v1 import native_bridge


def read(path):
    raw = (ROOT/path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)


def pin(path):
    raw = (ROOT/path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def canon(obj):
    return (json.dumps(obj, sort_keys=True, indent=2, allow_nan=False)+'\n').encode()


def replace_pin(obj, path, ref):
    if isinstance(obj, dict):
        if {'path', 'bytes', 'sha256'} <= obj.keys() and obj['path'] == path:
            obj.update(ref)
        for value in obj.values():
            replace_pin(value, path, ref)
    elif isinstance(obj, list):
        for value in obj:
            replace_pin(value, path, ref)


def main():
    adoption = load_adoption(read, pin)
    roles = adoption['roles']
    runtime = read(roles['runtime']['path'])
    actual = dict(
        adoption_exact=True,
        service=service_contract_bridge(read, pin, adoption, runtime, roles['root_contracts']),
        native=native_bridge(read, pin, adoption, runtime, read(roles['native']['path']), load_capture()),
    )
    evaluation = read(roles['evaluation']['path'])
    actual['trajectory'] = trajectory_v2_check(evaluation, read, pin)
    _, _, publication_check = trajectory_publication_view(read, pin, adoption)
    assert publication_check == actual['trajectory']
    rows = []

    def hostile(name, trace_edit=None, evaluation_edit=None, expected=''):
        test = copy.deepcopy(evaluation)
        index_path = test['canonical_trajectories']['path']
        index = read(index_path)
        target_path = next(o['trace']['path'] for policy in test['policy_results'].values()
                           for o in policy['outcomes'] if o['terminal_class'] == 'useful-partial')
        overlay = {}
        if trace_edit:
            trace = read(target_path)
            trace_edit(trace)
            overlay[target_path] = trace
            ref = dict(path=target_path, bytes=len(canon(trace)), sha256=sha256(canon(trace)).hexdigest())
            replace_pin(index, target_path, ref)
            replace_pin(test, target_path, ref)
            overlay[index_path] = index
            ref = dict(path=index_path, bytes=len(canon(index)), sha256=sha256(canon(index)).hexdigest())
            replace_pin(test, index_path, ref)
        if evaluation_edit:
            evaluation_edit(test)

        def local_read(path):
            return overlay[path] if path in overlay else read(path)

        def local_pin(path):
            if path not in overlay:
                return pin(path)
            raw = canon(overlay[path])
            return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

        try:
            trajectory_v2_check(test, local_read, local_pin)
        except (ValueError, KeyError) as error:
            reason = str(error)
            assert expected in reason, (name, reason, expected)
            rows.append(dict(case=name, rejected=True, exception=type(error).__name__, reason=reason,
                             changed_refs_consistently_repinned=bool(trace_edit)))
        else:
            raise AssertionError('Hostile accepted: '+name)

    hostile('top-terminal-disagrees-with-policy',
            lambda trace: trace.update(terminal_class='validated'),
            expected='Canonical trace terminal differs')
    hostile('final-state-terminal-disagrees-with-policy',
            lambda trace: trace['state_after'].update(terminal_class='validated'),
            expected='Canonical final state terminal differs')
    hostile('trace-and-state-agree-but-disagree-with-policy',
            lambda trace: (trace.update(terminal_class='validated'), trace['state_after'].update(terminal_class='validated')),
            expected='Canonical trace terminal differs')
    hostile('manual-promotion-in-trace',
            lambda trace: trace.update(manual_mathematical_promotion=True),
            expected='Canonical trace count/authority differs')
    hostile('nonzero-automatic-promotions-in-trace',
            lambda trace: trace.update(automatic_promotions=1),
            expected='canonical trace promotion boundary')
    hostile('missing-top-terminal', lambda trace: trace.pop('terminal_class'), expected='terminal_class')
    hostile('missing-final-state-terminal', lambda trace: trace['state_after'].pop('terminal_class'), expected='terminal_class')
    def unequal_budget(test):
        policy = test['policy_results'][list(test['policy_results'])[1]]
        policy['outcomes'][0]['checker_budget'] += 1
        policy['allocated_checker_budget'] += 1
    hostile('equal-total-receipts-with-unequal-policy-budget', evaluation_edit=unequal_budget,
            expected='Equal allocated per-case checker budgets differ')
    hostile('boolean-promotion-zero', evaluation_edit=lambda test: test.update(automatic_promotions=False),
            expected='trajectory promotion boundary')
    hostile('training-enabled', evaluation_edit=lambda test: test.update(training_performed=True),
            expected='Trajectory readiness/authority differs')
    result = dict(schema='Theory404IndependentEvidenceIntegrityReview-v1', status='PASS-ADVISORY',
                  automatic_promotions=0, independent_of_primary=True,
                  mathematical_promotion=False, actual_receipt_checks=actual, hostile_regressions=rows,
                  inputs=[pin(D+'publication-prep/publication_evidence_v1.py'), pin(D+'root/publication-evidence-adoption-v1.json'),
                          roles['runtime'], roles['evaluation'], roles['canonical']],
                  limitation='Integrity and authority review of the actual pinned interfaces; no new mathematical proof and no actual public activation claim.')
    output = ROOT/OUT
    payload = canon(result)
    if output.exists():
        assert output.read_bytes() == payload, 'Refuse changed immutable review'
    else:
        output.write_bytes(payload)
    print(json.dumps(dict(status=result['status'], actual_trajectory=actual['trajectory'], rejected_hostiles=len(rows), output=OUT), indent=2))


if __name__ == '__main__':
    main()
