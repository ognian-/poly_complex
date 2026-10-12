"""Changed-count and hostile checks of the actual predecessor capture adapter."""
from copy import deepcopy
from pathlib import Path
import json
import subprocess
import sys
import campaign_context_v1 as context

R = context.ROOT
HERE = Path(__file__).resolve().parent


def read(path):
    return json.loads((R/path).read_bytes())


def run():
    checks = []

    def ok(name, condition):
        assert condition, name
        checks.append(dict(name=name, status='PASS'))

    captured = context.load_capture()
    descriptor = read(context.DESCRIPTOR)
    capture = context.read_pinned(R, descriptor['capture'])
    args = [capture, context.read_pinned(R, capture['checked_service_prefix']),
            context.read_pinned(R, capture['previous_work_manifest']),
            context.read_pinned(R, capture['previous_frontier_manifest']),
            context.read_pinned(R, capture['current_search']),
            read(f'halo-deltas/theory{context.PREVIOUS}/manifest.json')]
    ok('actual clean predecessor is consumed', captured == context.validate_capture(*args))
    changed = deepcopy(args)
    c, registry, works, frontier, search, halo = changed
    c.update(first_work_number=904, previous_checked_service_count=2,
             next_manifest_version=78, ledger_events=123, historical_closed_ledger_events=122)
    c['discussion_extension']['exact_suffix_events'][0]['sequence'] = 123
    c['previous_frontier_manifest']['path'] = 'discovery-frontier/manifest-v77.json'
    c['counts'].update(parents=3, facets=5, bindings=8, source_actions=2, contexts=13)
    registry['services'] = registry['services'][:2]
    works['works'] = [dict(path='work-901.md'), dict(path='work-903.md')]
    frontier['event_count'] = 122
    search['runtime_revision'].update(native_rules=17, native_interfaces=19)
    halo['hard_gates'] = 4
    actual = context.validate_capture(*changed)
    ok('work service manifest ledger and native counts are derived',
       actual['first_work_number'] == 904 and actual['previous_checked_service_count'] == 2
       and actual['next_manifest_version'] == 78 and actual['ledger_events'] == 123
       and actual['native_rules'] == 17 and actual['native_interfaces'] == 19
       and actual['hard_gates'] == 4 and actual['counts']['bindings'] == 8)

    def reject(name, mutation):
        trial = deepcopy(changed)
        mutation(trial)
        try:
            context.validate_capture(*trial)
        except (ValueError, KeyError):
            checks.append(dict(name=name, status='PASS'))
        else:
            raise AssertionError(name + ' accepted')

    reject('stale campaign rejected', lambda x:x[0].update(campaign=385))
    reject('nonconsecutive predecessor rejected', lambda x:x[0].update(previous_campaign=380))
    reject('goal completion rejected', lambda x:x[0].update(goal_complete=True))
    reject('automatic promotion rejected', lambda x:x[0].update(automatic_promotions=1))
    reject('legacy chain ordinal rejected', lambda x:x[0].update(five_campaign_ordinal=1))
    reject('legacy enclosing goal rejected', lambda x:x[0].update(enclosing_goal={}))
    reject('wrong standalone successor rejected', lambda x:x[0].update(successor_campaign=389))
    reject('unqualified discussion suffix rejected', lambda x:x[0]['discussion_extension'].update(historical_prefix_unchanged=False))
    reject('extra discussion events rejected', lambda x:x[0]['discussion_extension']['exact_suffix_events'].append({}))
    reject('wrong discussion namespace rejected', lambda x:x[0]['discussion_extension']['exact_suffix_events'][0].update(scope_id='after-theory387-other'))
    reject('retroactive closure count rejected', lambda x:x[3].update(event_count=123))
    reject('wrong standalone goal rejected', lambda x:x[0]['campaign_goal'].update(path='theory381-385-goal-v1.json'))
    reject('short commit rejected', lambda x:x[0].update(repository_commit='b1ce8f3'))
    reject('old service count rejected', lambda x:x[0].update(previous_checked_service_count=24))
    reject('old work number rejected', lambda x:x[0].update(first_work_number=41968))
    reject('old manifest number rejected', lambda x:x[0].update(next_manifest_version=42))
    reject('stale ledger count rejected', lambda x:x[0].update(ledger_events=1732))
    reject('changed predecessor successor rejected', lambda x:x[3].update(successor={}))
    reject('new standing gate policy rejected', lambda x:x[5].update(hard_gates_closed=1))

    baseline = dict(campaign=context.CAMPAIGN,
        **{k:deepcopy(capture[k]) for k in ('repository_commit','ledger_events','ledger_prefix',
                                        'complete_predecessor_scope','counts','current_search','current_manual')},
        checked_services=deepcopy(capture['checked_service_prefix']))
    ok('root baseline agrees with actual capture', context.validate_baseline(baseline,capture))
    for key, wrong in [('repository_commit','0'*40), ('ledger_events',0),
                       ('complete_predecessor_scope',{}), ('checked_services',{})]:
        bad = deepcopy(baseline)
        bad[key] = wrong
        try:
            context.validate_baseline(bad,capture)
        except ValueError:
            checks.append(dict(name='baseline mismatch rejected: '+key,status='PASS'))
        else:
            raise AssertionError('Baseline mismatch accepted: '+key)
    actual_baseline = R/f'theory{context.CAMPAIGN}-baseline.json'
    if actual_baseline.exists():
        ok('actual root opening baseline matches capture',
           context.validate_baseline(json.loads(actual_baseline.read_bytes()),capture))
    result = subprocess.run([sys.executable,'-O',str(HERE/'run_publication_v2.py'),'all'],
                            capture_output=True,text=True)
    ok('optimized publication refuses before planning',
       result.returncode != 0 and 'unsupported' in result.stderr)
    return dict(schema='Theory387PublicationContextEngineeringChecks-v1',status='PASS',
        checks=checks,root_adjudicated=False,authoritative_writes=0,
        actual_campaign_publication_executions=0,automatic_promotions=0,
        actual_capture=descriptor['capture'])


if __name__ == '__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
