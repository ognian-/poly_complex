"""Explicit finite relation receiver and hostile correction after source reading."""
from copy import deepcopy
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory272_live_search_current import AtlasObjectBoundSearch,CURRENT as PARENT
from theory273_detection import GOOD,BAD,check

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    source=pin('theory273-retrieval-run.json')
    request={'interface':'rational-homology','inputs':['relations']}
    goal={'output_type':'RationalHomology','alternatives':[{
        'rule':'rational-chain-contraction','inputs':[{'object':'relations'}]}],
        'accepted_statuses':['constructed','obstructed'],'label':'rational-homology'}
    coefficient_hostile=deepcopy(GOOD);coefficient_hostile['coefficient']='Z'
    cases=[('split-relations',GOOD),('endpoint-killed',BAD),('wrong-coefficient',coefficient_hostile)]
    frozen={'source_run':source,'request':request,'goal':goal,'cases':cases,
        'origin':'manual supplied finite receiver; neither extracted Chow groups nor an atlas binding',
        'expected':'two successful different homologies; wrong coefficients rejected',
        'automatic_promotions':0}
    install('theory273-probe-freeze.json',json_data(frozen))
    for suffix,value in [('inputs',[{'id':'relations','type':'RationalChain','value':GOOD}]),
                         ('request',request),('goal',goal)]:
        install('search-examples/t273-relations-'+suffix+'.json',json_data(value))
    outcomes=[]
    for label,payload in cases:
        given=[{'id':'relations','type':'RationalChain','value':payload}]
        live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=PARENT)
        try:
            proposal=live.propose(request)
            try:
                result=live.run(proposal,goal=goal,reviewer='Theory273 main receiver adjudication',
                    evidence='Explicit finite Q relation presentation, not global Chow data',checker_budget=1)
            except ValueError as e:result={'status':'rejected','reason':str(e)}
            outcomes.append({'case':label,'given':given,'proposal':proposal,'result':result,
                'source_index_materialized':live.source_materialized})
        finally:live.close()
    assert [r['result']['status'] for r in outcomes[:2]]==['constructed','constructed']
    assert outcomes[2]['result']['status']!='constructed'
    assert not any(r['source_index_materialized'] for r in outcomes)
    algebra=check()
    install('theory273-probe-feedback.json',json_data({
        'schema':'Theory273ProbeFeedback-v1','freeze':pin('theory273-probe-freeze.json'),
        'source_run':source,'probes':outcomes,'exact_receiver_analysis':algebra,
        'native_attempts':3,'checker_budget_each':1,'new_native_interfaces':0,
        'new_record_to_port_bindings':0,'automatic_promotions':0,
        'feedback':'Homology construction succeeds for both relation spaces; a displayed detector must separately annihilate the supplied relations. Successful construction is not successful detection.',
        'first_origin':'manual proof; source retrieval is applicability review, not discovery credit',
        'limits':'No finite Chow presentation or geometric point data was manufactured.'}))
    print({'native_statuses':[r['result']['status'] for r in outcomes],
           'finite_homologies':[[2,0],[1,0]],'automatic_promotions':0},flush=True)

if __name__=='__main__':build()
