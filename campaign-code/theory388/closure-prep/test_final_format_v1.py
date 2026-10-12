"""Regression for final-report formatting; never observes or mutates closure."""
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('closure_v2', HERE / 'finish_campaign_v2.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def main():
    checks = []
    state = dict(campaign=388, successor_campaign=389, clean_tree=True,
                 actual_clean_receipt_verified=True, complete_successor_verified=True,
                 documentary_receipt_committed=True, baseline_is_ancestor=True,
                 synthesis_is_ancestor=True, head='a' * 40, upstream_head='a' * 40,
                 remote_head='a' * 40, automatic_promotions=0)
    result = module.final_state_assertions(state)
    try:
        dict(**state, **result)
    except TypeError:
        checks.append('original duplicate-field exception reproduced')
    else:
        raise AssertionError('regression did not reproduce original exception')
    merged = module.merge_final_report(state, result, schema='SyntheticFixture',
                                       status='PASS', repository_writes=0)
    assert merged['automatic_promotions'] == 0 and merged['goal_complete'] is False
    assert merged['eligible_for_tool_goal_completion'] is True
    assert json.loads(json.dumps(merged)) == merged
    checks.append('equal shared predicates serialize once and preserve goal boundary')
    for right, metadata in [({**result, 'automatic_promotions': 1}, {}),
                            (result, {'goal_complete': True}),
                            (result, {'automatic_promotions': 0})]:
        try:
            module.merge_final_report(state, right, **metadata)
        except ValueError:
            checks.append('conflict or metadata shadow rejected')
        else:
            raise AssertionError('conflict accepted')
    pin = lambda p: dict(path=str(p.relative_to(module.R)), bytes=p.stat().st_size,
                         sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    report = dict(schema='Theory388FinalReadinessFormatRegression-v1', status='PASS',
                  automatic_promotions=0, synthetic_fixtures_only=True,
                  actual_final_readiness_executed=False, checks=checks,
                  implementation=pin(HERE / 'finish_campaign_v2.py'),
                  original_implementation=pin(HERE / 'finish_campaign_v1.py'),
                  test=pin(Path(__file__).resolve()))
    target = HERE / 'final-format-regression-v1.json'
    raw = json.dumps(report, indent=2) + '\n'
    if target.exists():
        assert target.read_text() == raw
    else:
        target.write_text(raw)
    print(json.dumps(dict(status='PASS', checks=len(checks))))


if __name__ == '__main__':
    main()
