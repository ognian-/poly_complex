"""Run only the frozen known finite-chain recipe on explicit supplied inputs."""
from fractions import Fraction
import json

from theory277_search import ROOT, verify_freeze, FREEZE
from theory274_search import sha, write_new


def detector_check(value, detector):
    if value['coefficient']!='Q':
        raise ValueError('detector probe requires Q')
    ranks=value['ranks']; boundary=value['boundaries'][0]
    if len(ranks)!=2 or len(detector)!=ranks[0] or len(boundary)!=ranks[0]:
        raise ValueError('detector/boundary dimension mismatch')
    if any(len(row)!=ranks[1] for row in boundary):
        raise ValueError('nonrectangular boundary')
    product=[sum(Fraction(detector[i])*Fraction(boundary[i][j]) for i in range(ranks[0]))
             for j in range(ranks[1])]
    return {'exact_product':[str(x) for x in product],'descends':all(x==0 for x in product),
            'authority':'exact finite Q matrix multiplication; no geometric comparison',
            'automatic_promotions':0}


def main():
    from theory276_live_search_current import AtlasObjectBoundSearch, CURRENT
    verify_freeze()
    inputs_path=ROOT/'theory277-search-probe-inputs.json'
    data=json.loads(inputs_path.read_text())
    events_path=ROOT/'theory277-search-attempt-001.jsonl'
    events=[json.loads(line) for line in events_path.read_text().splitlines()]
    rows=[]
    for event in events:
        if event['question']['id']!=data['question_id']:
            continue
        exposed=any(data['required_exposed_record'] in r['ids'] for r in event['result']['portfolio'])
        if not exposed:
            rows.append({'arm':event['arm'],'status':'not-executed','reason':'frozen reviewed recipe not displayed',
                         'native_attempts':0,'detector_probes':0})
            continue
        for case in data['cases']:
            given=[{'id':'t277-chain','type':'RationalChain','value':case['value']}]
            live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=CURRENT)
            proposal=None
            try:
                try:
                    proposal=live.propose(data['request'])
                    result=live.run(proposal,goal=data['goal'],reviewer='Theory277 bounded finite-input probe',
                        evidence='Read supplied Q^1 to Q^3 matrices, independent homology goal and e1 detector; no Chow or solid binding',
                        checker_budget=case['checker_budget'])
                except ValueError as error:
                    result={'status':'rejected','reason':str(error)}
                row={'arm':event['arm'],'case':case['id'],'given':given,'proposal':proposal,
                     'result':result,'checker_budget':case['checker_budget'],
                     'source_index_materialized':live.source_materialized,
                     'exposed_source_event_sha256':event['event_sha256'],'automatic_promotions':0}
                assert not live.source_materialized
                if 'expected_homology_ranks' in case:
                    assert result['status']=='constructed'
                    assert result['result']['homology_ranks']==case['expected_homology_ranks']
                    row['detector_probe']=detector_check(case['value'],data['detector'])
                    assert row['detector_probe']['descends']==case['expected_descent']
                    row['feedback']=('detector descends on the constructed homology' if case['expected_descent'] else
                                     'equal homology ranks do not determine descent; actual relation map is required')
                else:
                    assert result['status']!='constructed'
                    row['feedback']='retain coefficient refusal or budget stop separately; no nonexistence conclusion'
                rows.append(row)
                print(json.dumps({'arm':event['arm'],'case':case['id'],'status':result['status'],
                                  'detector':row.get('detector_probe')}),flush=True)
            finally:
                live.close()
    write_new(ROOT/'theory277-search-probes.json',{
        'schema':'Theory277NativeProbeFeedback-v1','automatic_promotions':0,
        'freeze':{'path':FREEZE.name,'sha256':sha(FREEZE)},
        'inputs':{'path':inputs_path.name,'sha256':sha(inputs_path)},
        'events':{'path':events_path.name,'sha256':sha(events_path)},'outcomes':rows,
        'native_attempts':sum('case' in row for row in rows),
        'detector_probes':sum('detector_probe' in row for row in rows),
        'mathematical_families':1,'first_origin':'known source recipe plus manually supplied new finite inputs before retrieval',
        'new_native_interfaces':0,'new_record_to_port_bindings':0,
        'limits':'No finite Chow presentation, native solid input, automatic promotion or new mathematical discovery.'})


if __name__=='__main__':
    main()
