"""Retain observed outer-status defect and resume without replaying spent cases."""
import argparse
import json
import time
from theory278_search import (ROOT, INPUTS, REGISTRY, CONFIG, FREEZE, read,
    verify_freeze, source_exposed, save_event, check_expected, detector_check)
from theory274_search import sha, write_new
from atlas_search_driver_v2 import digest

CORRECTION = ROOT / 'theory278-search-probe-correction-freeze.json'
OLD = ROOT / 'theory278-search-probe-attempt-001.jsonl'


def checked_rows(path):
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    for row in rows:
        if digest({k:v for k,v in row.items() if k != 'event_sha256'}) != row['event_sha256']:
            raise ValueError('changed event')
    return rows


def check(family, case, result, detector):
    if family == 'root' and case['id'] == 'fractional-native-hostile':
        assert result['status'] == 'no-certificate' and result['certificate'] is None
        assert result['checker_calls'] == 1 and len(result['events']) == 1
        assert result['events'][0]['result']['status'] == 'rejected'
        assert 'literal integer weights1..6' in result['events'][0]['result']['value']['reason']
    else:
        check_expected(family, case, result, detector)


def freeze():
    verify_freeze()
    old = checked_rows(OLD)
    assert len(old) == 2
    assert read(OLD.with_suffix('.json'))['status'] == 'failed-retained'
    for row in old:
        family = read(INPUTS)['families'][row['family']]
        case = next(c for c in family['cases'] if c['id'] == row['case'])
        check(row['family'], case, row['result'], row['detector'])
    paths = ['apoly/theory278_search_probe_v2.py', 'theory278-search-probe-correction.md',
             'theory278-search-probe-attempt-001.json', OLD.name, 'apoly/theory261_search.py']
    write_new(CORRECTION, {'schema':'Theory278PostObservationStatusCorrection-v1',
        'time_unix':time.time(), 'parent_freeze_sha256':sha(FREEZE),
        'observed_events_before_correction':[r['event_sha256'] for r in old],
        'before_remaining_native_execution':True,
        'change':'hostile outer no-certificate plus literal integer-weight inner rejection',
        'inputs_goals_and_budgets_changed':False, 'replay_completed_cases':False,
        'files':{p:sha(ROOT/p) for p in paths}, 'automatic_promotions':0})
    return {'freeze':CORRECTION.name, 'sha256':sha(CORRECTION)}


def summary(row):
    return {k:row[k] for k in ('question','arm','family','case','status','checker_calls','detector')
            if k in row}


def run():
    from theory277_live_search_current import AtlasObjectBoundSearch
    verify_freeze()
    for p, expected in read(CORRECTION)['files'].items():
        if sha(ROOT/p) != expected: raise ValueError('changed correction dependency: '+p)
    old = checked_rows(OLD)
    done = {(r['question'],r['arm'],r['case']) for r in old}
    inputs = read(INPUTS); cards = {c['id']:c for c in read(REGISTRY)['cards']}
    source = ROOT/'theory278-search-attempt-001.jsonl'
    path = ROOT/'theory278-search-probe-attempt-002.json'
    events = path.with_suffix('.jsonl')
    state = {'schema':'Theory278ProbeContinuation-v2','status':'started','started':time.time(),
        'correction_freeze_sha256':sha(CORRECTION), 'inherited_event_file':OLD.name,
        'inherited_event_sha256':sha(OLD), 'inherited_native_calls':2,
        'outcomes':[], 'automatic_promotions':0}
    write_new(path,state)
    try:
        with events.open('x') as stream:
            for exposure in checked_rows(source):
                q, arm = exposure['question'], exposure['arm']
                common = {'question':q['id'],'arm':arm,
                    'exposure_event_sha256':exposure['event_sha256'],'automatic_promotions':0}
                family = q['probe_family']
                if family is None:
                    row = {**common,'status':'missing-native-producer','native_attempts':0,
                        'checker_calls':0,'residual':q['residual'],
                        'reopening':'Supply exact native producer or exactness hypotheses; no finite-shadow substitute'}
                    save_event(stream,row);state['outcomes'].append(row);continue
                data = inputs['families'][family]
                if not source_exposed(exposure['portfolio'],cards[data['mechanism']]):
                    row = {**common,'status':'source-not-exposed','native_attempts':0,'checker_calls':0,
                        'mechanism':data['mechanism'],'reopening':'New frozen source exposure, not a mathematical obstruction'}
                    save_event(stream,row);state['outcomes'].append(row);continue
                for case in data['cases']:
                    if (q['id'],arm,case['id']) in done: continue
                    live = AtlasObjectBoundSearch(given=case['given'],use_catalogue=False,config=read(CONFIG)['data'])
                    proposal = None
                    try:
                        try:
                            proposal = live.propose(data['request'])
                            result = live.run(proposal,goal=data['goal'],
                                reviewer='Theory278 pre-frozen finite-input reviewer',
                                evidence='Original frozen supplied inputs and independent goal; corrected status-envelope assertion only',
                                checker_budget=case['checker_budget'])
                        except ValueError as error:
                            result = {'status':'rejected','reason':str(error),'checker_calls':0}
                        detector = detector_check(case['given'][0]['value'],data['detector']) if family == 'chain' else None
                        row = {**common,'family':family,'case':case['id'],'given':case['given'],
                            'request':data['request'],'independent_goal':data['goal'],'proposal':proposal,
                            'result':result,'detector':detector,'source_index_materialized':live.source_materialized,
                            'checker_cap':case['checker_budget'],'native_attempts':1,
                            'checker_calls':result.get('checker_calls',0),'status':result['status'],'origin':inputs['origin']}
                        save_event(stream,row);state['outcomes'].append(summary(row))
                        print(json.dumps(summary(row)),flush=True)
                        assert not live.source_materialized
                        check(family,case,result,detector)
                    finally:
                        live.close()
        state['status']='completed'
    except Exception as error:
        state.update(status='failed-retained',error=repr(error));raise
    finally:
        state['elapsed_seconds']=time.time()-state['started']
        if events.exists():state['events_sha256']=sha(events)
        path.write_text(json.dumps(state,indent=2,sort_keys=True)+'\n')
    all_rows = old + checked_rows(events)
    write_new(ROOT/'theory278-search-feedback.json',{
        'schema':'Theory278OneRoundFeedback-v2','attempts':[OLD.with_suffix('.json').name,path.name],
        'events':[{'path':p.name,'sha256':sha(p)} for p in (OLD,events)],
        'correction':{'path':CORRECTION.name,'sha256':sha(CORRECTION)},
        'outcomes':[summary(r) if 'case' in r else r for r in all_rows],
        'native_attempts':sum('case' in r for r in all_rows),
        'checker_calls':sum(r.get('checker_calls',0) for r in all_rows),
        'detector_probes':sum(r.get('detector') is not None for r in all_rows),
        'independent_calibration_families':3,'new_native_interfaces':0,
        'feedback':['Retain integer boundary versus fractional spectral-input guard.',
            'Equal ranks do not decide detector descent; actual relation columns are required.',
            'Periodic nilpotent inverse and identity-bond failure remain finite shadows.',
            'Missing native solid/Chow producers and nonflat exactness are not repaired by source exposure.'],
        'original_harness_failure_retained':True,'completed_native_cases_replayed':0,
        'second_retrieval_round':False,'mathematical_outcome_retuning':False,
        'status_assertion_corrected_after_observation':True,'default_promoted':False,'automatic_promotions':0})
    return {'status':state['status'],'native_attempts_total':sum('case' in r for r in all_rows)}


if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('command',choices=('freeze','run'))
    args=parser.parse_args();print(json.dumps(freeze() if args.command=='freeze' else run()))
