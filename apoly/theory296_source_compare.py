"""Compare changed construction against already frozen old source outputs."""
import json,time
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory296_live_search_current import AtlasObjectBoundSearch
from theory295_live_search_current import CURRENT as BASELINE

def build():
    old=json.loads((ROOT/'theory296-source-probes.json').read_text())
    start=time.perf_counter();live=AtlasObjectBoundSearch(config=BASELINE,use_catalogue=False)
    init=time.perf_counter()-start;rows=[]
    try:
        for row in old['queries']:
            start=time.perf_counter();answer=live.source.query(row['question']['text'],limit=4)
            elapsed=time.perf_counter()-start
            # Additional explicitly pinned adapter/annotation files are allowed;
            # all mathematical source rows, scores and warnings must be identical.
            a=dict(answer);b=dict(row['result'])
            a.pop('elapsed_seconds',None);b.pop('elapsed_seconds',None)
            for key in ('source_versions',):
                ap=a.pop(key,None);bp=b.pop(key,None)
                if bp is not None:
                    assert isinstance(ap,dict) and all(ap.get(k)==v for k,v in bp.items()),key
            assert a==b,{'question':row['question']['id'],'new_keys':list(a),'old_keys':list(b)}
            rows.append({'id':row['question']['id'],'exact_result_parity_except_additive_pins':True,
                         'seconds':elapsed,'result':answer})
            print(row['question']['id'],elapsed,flush=True)
        assert live.source.configured_source_pins==old['queries'][0]['result']['source_versions']
        pins=dict(live._pins)
    finally:live.close()
    install('theory296-source-parity.json',json_data({'schema':'Theory296DirectSourceParity-v1',
      'old_profile':{'path':'theory296-source-probes.json','sha256':file_sha(ROOT/'theory296-source-probes.json')},
      'implementation':{'path':'apoly/theory296_source.py','sha256':file_sha(ROOT/'apoly/theory296_source.py')},
      'baseline_configuration':BASELINE,'initialization_seconds':init,'queries':rows,'source_pins':pins,
      'new_run_profiled':False,'old_run_profiled':True,'statistical_speedup_claim':False,
      'scope':'five frozen frontier queries; not exhaustive ranking proof or discovery-yield test',
      'automatic_promotions':0}))
if __name__=='__main__':build()
