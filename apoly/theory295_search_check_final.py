"""Question-led inherited atlas probes, literal constructors and measured costs."""
import json,time
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory295_native import engine,lattice_service,collision_service
from theory295_live_search_current import AtlasObjectBoundSearch
from theory294_live_search_current import CURRENT as BASE

QUESTIONS=[
 'curved octic Hodge class algebraic correspondence product curves Tate divisor blowup',
 'spectral fold hidden fibre integral torsion native filling memory',
 'native noncentral unit commutator quadratic involution completion',
 'Gamma Mellin colliding poles uniform contour remainder']

def fixtures():
    return [('lattice','integral-fold-image-exact','IntegralFoldImageInput','IntegralFoldImageCertificate',
      {'boundary_matrix':[[2],[-2]],'target':[[1],[-1]],'coefficient':'Z','receiver':'finite-integral-chain-image'}),
      ('collision-box','uniform-gamma-collision-exact','UniformGammaCollisionInput','UniformGammaCollisionCertificate',
      {'r0':'1','r1':'2','v0':'1/2','v1':'2','eta':'1/10','shift':'1/4','receiver':'independent-gamma-product-positive-trace'})]

def build():
    plan={'schema':'Theory295FrozenSearchQuestions-v1','questions':QUESTIONS,
      'source_data':BASE,'budget':{'per_question':6,'native_checkers':1},
      'origin':'authored after manual frontier development, before retrieval; not blind',
      'automatic_promotions':0}
    install('theory295-search-questions.json',json_data(plan))
    if (ROOT/'theory295-source-probes.json').exists():
        return native_probes()
    t=time.perf_counter();live=AtlasObjectBoundSearch(use_catalogue=False,config=BASE)
    init=time.perf_counter()-t
    proposals=[]
    for q in QUESTIONS:
        t=time.perf_counter();r=live.source.query(q,limit=6);elapsed=time.perf_counter()-t
        proposals.append({'question':q,'result':r,'elapsed_seconds':elapsed})
    live.close()
    install('theory295-source-probes.json',json_data({'schema':'Theory295SourceProbes-v1',
      'initialization_seconds':init,'queries':proposals,'first_query_includes_materialization':True,
      'single_process_timing_not_statistical_benchmark':True,'new_record_port_bindings':0,
      'automatic_promotions':0}))
    native_probes()

def native_probes():
    events=[]
    for tag,name,ins,out,value in fixtures():
        given=[{'id':'input','type':ins,'value':value}];req={'interface':name,'inputs':['input']}
        goal={'output_type':out,'alternatives':[{'rule':name,'inputs':[{'object':'input'}]}],
          'accepted_statuses':['constructed','obstructed'],'label':name}
        for suffix,payload in [('inputs',given),('request',req),('goal',goal)]:
            install(f'search-examples/t295-{tag}-{suffix}.json',json_data(payload))
        e=engine(given);assert e.translate(req)['goal']==goal;p=e.plan(goal)
        result=e.execute(p,goal=goal,reviewer='Theory295 main',evidence='explicit exact receiver, retained inner residual',checker_budget=1)
        assert result['status']=='constructed',result
        events.append({'question':req,'proposal':p,'probe':result,'origin':'authored literal input, not discovered source binding'})
    hostile=[]
    for tag,fn,value,key,bad in [('rationalization',lattice_service,fixtures()[0][4],'coefficient','Q'),
       ('fractional-boundary',lattice_service,fixtures()[0][4],'boundary_matrix',[['1/2'],[-2]]),
       ('wrong-receiver',lattice_service,fixtures()[0][4],'receiver','directed-native-pasting'),
       ('float',collision_service,fixtures()[1][4],'eta',0.1),
       ('second-pole',collision_service,fixtures()[1][4],'shift','1/2'),
       ('tube-cast',collision_service,fixtures()[1][4],'receiver','subfactor-tube-trace')]:
        v=deepcopy(value);v[key]=bad
        try:fn(v)
        except ValueError as ex:hostile.append({'name':tag,'rejected':str(ex)})
        else:raise AssertionError(tag)
    install('theory295-native-probes-final.json',json_data({'schema':'Theory295NativeProbes-final',
      'events':events,'hostile_controls':hostile,'checker_calls':2,'source_record_bindings':0,
      'feedback':[{'question':'Does rational fold feasibility imply integral filling?',
        'probe':'primitive vector versus degree2 boundary','answer':'No; Hermite image rejects, retain integral lattice'},
       {'question':'Can isolated residue terms extend uniformly through collision?',
        'probe':'two-pole compact contour guard','answer':'Keep divided difference; group receiver remains absent'}],
      'supersedes':'theory295-native-probes-v2.json: corrected publication routing now has v2 manifest paths; same native receiver contracts',
      'automatic_promotions':0}))
    print('PASS four source probes, two native constructors, six hostiles',flush=True)

if __name__=='__main__':build()
