"""Execute supplied pole certificates after independent review, not source casting."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory282_live_search_current import CURRENT as PARENT
from theory283_live_search_current import AtlasObjectBoundSearch

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    assert (ROOT/'theory283-native-review.json').is_file()
    base={'left':[[0,1]]*3,'right':[[0,1]],'contour':[1,10],'branch':0,'coefficient':'Q'}
    cases=[]
    for name,changes in [('separated',{'right':[[1,5]]}),('opposed',{}),
        ('same-side',{'left':[[0,1]]*4,'right':[]}),
        ('interlaced',{'left':[[1,2]],'right':[[0,1]]}),
        ('boolean',{'branch':True}),('zero-denominator',{'contour':[1,0]})]:
        cases.append((name,{**deepcopy(base),**changes}))
    goal=json.loads((ROOT/'search-examples/t283-poles-goal.json').read_text());events=[]
    for i,(name,value) in enumerate(cases):
        given=[{'id':'unit-poles-input','type':'UnitPoleSeparationInput','value':value}]
        live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=PARENT)
        try:
            env=live.propose({'interface':'unit-pole-separation-exact','inputs':['unit-poles-input']})
            result=live.run(env,goal=goal,reviewer='Theory283 main',
                evidence='reviewed literal pole geometry; no source binding or analytic authority',checker_budget=1)
            expected='constructed' if i<4 else 'no-certificate'
            assert result['status']==expected and result['checker_calls']==1
            if i>=4:assert result['events'][0]['result']['status']=='rejected'
            p='theory283-probe-'+name+'.json'
            install(p,json_data({'given':given,'envelope':env,'result':result,'automatic_promotions':0}))
            events.append({'case':name,'status':expected,'checker_calls':1,'receipt':pin(p)})
            print(name,expected,flush=True)
        finally:live.close()
    install('theory283-search-probes.json',json_data({'schema':'Theory283ActualProbes-v1',
        'events':events,'parent_data':PARENT,'source_to_object_bindings':0,
        'first_origin':'manual source-mechanism specialization after fixed reading; no blind discovery',
        'constructed_means':'diagnostic certificate, not separating contour existence',
        'automatic_promotions':0}))
    install('theory283-search-feedback.json',json_data({'schema':'Theory283MechanismFeedback-v1',
        'design':pin('theory283-search-design.json'),'review':pin('theory283-search-review.json'),
        'probes':pin('theory283-search-probes.json'),'actual_local_checks':4,'native_checker_calls':6,
        'metadata_guard':'convergence false, arbitrary curved contour and parameter pole order unknown; branch is provenance',
        'source_to_object_bindings':0,'ranking_comparison_performed':False,
        'reservations':{'opposed':'useful known partial mechanism','canonical':'false producer contact','frame':'useful partial warning'},
        'complete_native_routes_from_retrieval':0,'automatic_promotions':0}))

if __name__=='__main__':build()
