"""Actual supplied-input probes after source review; independent receiver goals."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory278_live_search_current import CURRENT as PARENT
from theory279_live_search_current import AtlasObjectBoundSearch
import json

def build():
    assert (ROOT/'theory279-spectral-review.json').is_file(),'independent mathematical review first'
    assert (ROOT/'theory279-search-adjudication.json').is_file(),'main source review first'
    cases=[('diagonal',{'weights':[1,2,1],'N':4,'matrix':[[1,0],[0,2]],'coefficient':'Z'}),
      ('same-degree',{'weights':[1,2,1],'N':4,'matrix':[[1,1],[1,-1]],'coefficient':'Z'}),
      ('dynamic',{'weights':[1,2,1],'N':7,'matrix':[[1,0],[2,7]],'coefficient':'Z'}),
      ('fractional',{'weights':[1,1.5,1],'N':4,'matrix':[[1,0],[0,2]],'coefficient':'Z'}),
      ('singular',{'weights':[1,2,1],'N':4,'matrix':[[1,0],[0,0]],'coefficient':'Z'})]
    goal=json.loads((ROOT/'search-examples/t279-kernel-goal.json').read_text())
    events=[]
    for label,value in cases:
        given=[{'id':'kernel-input','type':'CharacterKernelInput','value':deepcopy(value)}]
        live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=PARENT)
        try:
            request={'interface':'character-kernel-exact','inputs':['kernel-input']}
            envelope=live.propose(request)
            result=live.run(envelope,goal=goal,reviewer='Theory279 main after source and proof review',
              evidence='explicit integer character kernels; no arbitrary record binding or infinite execution',checker_budget=1)
            event={'case':label,'given':given,'envelope':envelope,'result':result,'automatic_promotions':0}
            path=f'theory279-probe-{label}.json';install(path,json_data(event))
            if label in ('fractional','singular'):
                assert result['status']=='no-certificate' and result['certificate'] is None
                assert result['events'][0]['result']['status']=='rejected'
            else:
                assert result['status']=='constructed'
            events.append({'case':label,'receipt':{'path':path,'sha256':file_sha(ROOT/path)},
              'result_status':result['status'],'checker_calls':result['checker_calls']})
            print(label,result['status'],flush=True)
        finally:live.close()
    install('theory279-search-probes.json',json_data({'schema':'Theory279ActualProbes-v1','events':events,
      'parent_data':PARENT,'new_executor':'main-origin character-kernel-exact; not search-discovered',
      'source_to_object_bindings':0,'automatic_promotions':0}))

if __name__=='__main__':build()
