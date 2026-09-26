"""Actual supplied construction/guard feedback, independent of retrieved prose."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory280_live_search_current import CURRENT as PARENT
from theory281_live_search_current import AtlasObjectBoundSearch

def build():
    assert (ROOT/'theory281-native-review.json').is_file()
    assert (ROOT/'theory281-spectral-review.json').is_file()
    cases=[('no-alias',7,2,2),('alias',3,3,1),('unit-moment',5,1,0),('boolean',True,1,1),('wrong-exponent',7,0,1)]
    goal=json.loads((ROOT/'search-examples/t281-dihedral-goal.json').read_text());events=[]
    for name,n,a,p in cases:
        given=[{'id':'dihedral-input','type':'DihedralTraceInput','value':{'n':n,'a':a,'moment_order':p,'coefficient':'Z'}}]
        live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=PARENT)
        try:
            envelope=live.propose({'interface':'dihedral-trace-exact','inputs':['dihedral-input']})
            result=live.run(envelope,goal=goal,reviewer='Theory281 main',
              evidence='literal bounded dihedral quotient boundary, no source-record binding or infinite execution',checker_budget=1)
            if name in ('boolean','wrong-exponent'):
                assert result['status']=='no-certificate' and result['events'][0]['result']['status']=='rejected'
            else:assert result['status']=='constructed'
            path='theory281-probe-'+name+'.json'
            install(path,json_data({'case':name,'given':given,'envelope':envelope,'result':result,'automatic_promotions':0}))
            events.append({'case':name,'status':result['status'],'checker_calls':result['checker_calls'],
              'receipt':{'path':path,'sha256':file_sha(ROOT/path)}})
            print(name,result['status'],flush=True)
        finally:live.close()
    install('theory281-search-probes.json',json_data({'schema':'Theory281ActualProbes-v1','events':events,
      'parent_data':PARENT,'first_origin':'manual native group-ring construction, not search retrieval',
      'source_to_object_bindings':0,'automatic_promotions':0}))

if __name__=='__main__':build()
