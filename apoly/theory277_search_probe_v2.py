"""Supplemental exact-goal correction; original frozen defect stays unchanged."""
import argparse
import copy
import json
import time

from theory277_search import ROOT, verify_freeze, FREEZE
from theory277_search_probe import detector_check
from theory274_search import sha, write_new
from atlas_search_driver_v2 import digest

CORRECTION = ROOT/'theory277-search-probe-correction-freeze.json'
INPUTS = ROOT/'theory277-search-probe-inputs-v2.json'


def freeze():
    verify_freeze()
    original=ROOT/'theory277-search-probe-inputs.json'
    data=json.loads(original.read_text())
    data['goal']['accepted_statuses']=['constructed','obstructed']
    write_new(INPUTS,data)
    paths=['apoly/theory277_search_probe_v2.py','theory277-search-probe-correction.md',INPUTS.name,
           original.name,'apoly/theory261_live_search.py','apoly/theory261_search.py']
    receipt={'schema':'Theory277ProbeCorrectionFreeze-v1','time_unix':time.time(),
        'parent_freeze':{'path':FREEZE.name,'sha256':sha(FREEZE)},
        'before_any_native_execution':True,'actual_native_outcomes_consulted':[],
        'only_input_change':'goal.accepted_statuses now literal reviewed interface default',
        'files':{p:sha(ROOT/p) for p in paths},'automatic_promotions':0}
    write_new(CORRECTION,receipt)
    return {'freeze':CORRECTION.name,'sha256':sha(CORRECTION)}


def run():
    from theory276_live_search_current import AtlasObjectBoundSearch, CURRENT
    verify_freeze()
    for path,expected in json.loads(CORRECTION.read_text())['files'].items():
        if sha(ROOT/path)!=expected:
            raise ValueError('changed supplemental probe dependency: '+path)
    data=json.loads(INPUTS.read_text())
    original=json.loads((ROOT/'theory277-search-probe-inputs.json').read_text())
    corrected=copy.deepcopy(original);corrected['goal']['accepted_statuses']=['constructed','obstructed']
    assert data==corrected
    source_path=ROOT/'theory277-search-attempt-001.jsonl'
    sources=[json.loads(line) for line in source_path.read_text().splitlines()]
    assert json.loads((ROOT/'theory277-search-attempt-001.json').read_text())['status']=='completed'
    number=1
    while (ROOT/f'theory277-search-probe-attempt-{number:03d}.json').exists():
        number+=1
    path=ROOT/f'theory277-search-probe-attempt-{number:03d}.json'
    event_path=path.with_suffix('.jsonl')
    state={'schema':'Theory277ProbeAttempt-v2','status':'started','started':time.time(),
        'freeze':{'path':CORRECTION.name,'sha256':sha(CORRECTION)},
        'source_events':{'path':source_path.name,'sha256':sha(source_path)},
        'events':event_path.name,'outcomes':[],'automatic_promotions':0}
    write_new(path,state)
    try:
        with event_path.open('x') as stream:
            for source in sources:
                if source['question']['id']!=data['question_id']:
                    continue
                exposed=any(data['required_exposed_record'] in r['ids'] for r in source['result']['portfolio'])
                if not exposed:
                    row={'arm':source['arm'],'status':'not-executed',
                         'reason':'frozen reviewed recipe not displayed','native_attempts':0,'detector_probes':0}
                    stream.write(json.dumps(row,sort_keys=True)+'\n');stream.flush()
                    state['outcomes'].append(row)
                    continue
                for case in data['cases']:
                    given=[{'id':'t277-chain','type':'RationalChain','value':case['value']}]
                    live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=CURRENT)
                    proposal=None
                    try:
                        try:
                            proposal=live.propose(data['request'])
                            result=live.run(proposal,goal=data['goal'],reviewer='Theory277 supplied finite-input probe',
                                evidence='Independent Q^1 to Q^3 inputs, literal reviewed goal and e1 detector; no geometric/solid binding',
                                checker_budget=case['checker_budget'])
                        except ValueError as error:
                            result={'status':'rejected','reason':str(error),'checker_calls':0}
                        row={'arm':source['arm'],'case':case['id'],'given':given,'proposal':proposal,
                             'result':result,'checker_budget':case['checker_budget'],
                             'source_index_materialized':live.source_materialized,
                             'source_event_sha256':source['event_sha256'],'automatic_promotions':0}
                        if 'expected_homology_ranks' in case:
                            row['detector_probe']=detector_check(case['value'],data['detector'])
                        row['event_sha256']=digest(row)
                        stream.write(json.dumps(row,sort_keys=True)+'\n');stream.flush()
                        summary={'arm':source['arm'],'case':case['id'],'status':result['status'],
                                 'checker_calls':result.get('checker_calls',0),
                                 'detector':row.get('detector_probe')}
                        state['outcomes'].append(summary)
                        print(json.dumps(summary),flush=True)
                        assert not live.source_materialized
                        if 'expected_homology_ranks' in case:
                            assert result['status']=='constructed'
                            assert result['result']['homology_ranks']==case['expected_homology_ranks']
                            assert row['detector_probe']['descends']==case['expected_descent']
                        else:
                            assert result['status']!='constructed'
                    finally:
                        live.close()
        state['status']='completed'
    except Exception as error:
        state.update(status='failed-retained',error=repr(error))
        raise
    finally:
        state['elapsed_seconds']=time.time()-state['started']
        state['events_sha256']=sha(event_path)
        path.write_text(json.dumps(state,indent=2,sort_keys=True)+'\n')
    write_new(ROOT/'theory277-search-probes.json',{
        'schema':'Theory277NativeProbeFeedback-v2','automatic_promotions':0,
        'attempt':{'path':path.name,'sha256':sha(path)},
        'events':{'path':event_path.name,'sha256':sha(event_path)},'outcomes':state['outcomes'],
        'native_attempts':sum('case' in row for row in state['outcomes']),
        'checker_calls':sum(row.get('checker_calls',0) for row in state['outcomes']),
        'detector_probes':sum(row.get('detector') is not None for row in state['outcomes']),
        'mathematical_families':1,'new_native_interfaces':0,'new_record_to_port_bindings':0,
        'feedback':'Equal H0 ranks do not determine detector descent. Retain actual relation map.',
        'origin':'known reviewed finite recipe, manually supplied inputs, not new mathematics',
        'limits':'No supplied Chow or solid objects and no comparison to those receivers.'})
    return {'status':state['status'],'outcomes':len(state['outcomes'])}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=('freeze','run'))
    args=parser.parse_args()
    print(json.dumps(freeze() if args.command=='freeze' else run()))
