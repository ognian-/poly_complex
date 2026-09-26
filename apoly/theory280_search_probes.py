"""Actual bounded supplied constructor probes, separate from source discovery."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory279_live_search_current import CURRENT as PARENT
from theory280_live_search_current import AtlasObjectBoundSearch
import json

def build():
    assert (ROOT/'theory280-spectral-review.json').is_file()
    assert (ROOT/'theory280-native-review.json').is_file()
    cases=[('disconnected',[[0,2]],2),('identity-component',[[0,1]],2),
      ('finite',[[3,0],[0,2]],1),('dependent',[[0,2],[0,4]],1),('boolean',[[0,2]],True)]
    goal=json.loads((ROOT/'search-examples/t280-lattice-goal.json').read_text())
    events=[]
    for label,basis,p in cases:
        value={'relation_basis':basis,'weights':[1,2,1],'moment_order':p,'coefficient':'Z'}
        given=[{'id':'lattice-input','type':'RelationLatticeMomentInput','value':deepcopy(value)}]
        live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=PARENT)
        try:
            request={'interface':'relation-lattice-moment-exact','inputs':['lattice-input']}
            envelope=live.propose(request)
            result=live.run(envelope,goal=goal,reviewer='Theory280 main receiver review',
              evidence='explicit bounded relation lattice; no inferred convergence or source binding',checker_budget=1)
            path=f'theory280-probe-{label}.json'
            install(path,json_data({'case':label,'given':given,'envelope':envelope,'result':result,'automatic_promotions':0}))
            if label in ('dependent','boolean'):
                assert result['status']=='no-certificate' and result['certificate'] is None
                assert result['events'][0]['result']['status']=='rejected'
            else:assert result['status']=='constructed'
            events.append({'case':label,'receipt':{'path':path,'sha256':file_sha(ROOT/path)},
              'result_status':result['status'],'checker_calls':result['checker_calls']})
            print(label,result['status'],flush=True)
        finally:live.close()
    install('theory280-search-probes.json',json_data({'schema':'Theory280ActualProbes-v1','events':events,
      'parent_data':PARENT,'new_executor':'main-origin relation-lattice-moment-exact, not search-discovered',
      'source_to_object_bindings':0,'automatic_promotions':0}))
if __name__=='__main__':build()
