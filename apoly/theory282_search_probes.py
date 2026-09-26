"""Real supplied probes after independent review; never source casting."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory281_live_search_current import CURRENT as PARENT
from theory282_live_search_current import AtlasObjectBoundSearch

def build():
    assert (ROOT/'theory282-native-review.json').is_file()
    assert (ROOT/'theory282-spectral-review.json').is_file()
    cases=[('matrix-second',2,2),('half-moment',1,1),('unit-moment',3,0),('boolean',True,1),('wrong-order',2,5)]
    goal=json.loads((ROOT/'search-examples/t282-free-matrix-goal.json').read_text());events=[]
    for name,c,p in cases:
        given=[{'id':'free-matrix-input','type':'FreeMatrixTraceInput','value':{'c':c,'moment_order':p,'coefficient':'Z'}}]
        live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=PARENT)
        try:
            env=live.propose({'interface':'free-matrix-trace-exact','inputs':['free-matrix-input']})
            r=live.run(env,goal=goal,reviewer='Theory282 main',evidence='literal free group matrix moment; no source binding or analytic execution',checker_budget=1)
            if name in ('boolean','wrong-order'):assert r['status']=='no-certificate' and r['events'][0]['result']['status']=='rejected'
            else:assert r['status']=='constructed'
            path='theory282-probe-'+name+'.json';install(path,json_data({'given':given,'envelope':env,'result':r,'automatic_promotions':0}))
            events.append({'case':name,'status':r['status'],'checker_calls':r['checker_calls'],'receipt':{'path':path,'sha256':file_sha(ROOT/path)}})
            print(name,r['status'],flush=True)
        finally:live.close()
    install('theory282-search-probes.json',json_data({'schema':'Theory282ActualProbes-v1','events':events,'parent_data':PARENT,
      'first_origin':'manual nonamenable matrix construction; not search retrieval','source_to_object_bindings':0,'automatic_promotions':0}))
if __name__=='__main__':build()
