"""Post-proof literal question/proposal/probe/feedback and hostile gates."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory306_interfaces import engine,SPECS
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads
from theory305_metric import fixture
from theory306_construction import fixture as construction_fixture

def fixtures():
    noisy,geometry=fixture(perturb=True)
    payloads=[
      ('deformation','native-marked-ruler-deformation',{'R':'1/2','rho':1,'a':'1/2','b':'-3/2','point':[1,0,1],'direction':[0,1,1]}),
      ('module','finite-matrix-module-deformation',{'matrix_size':2,'projection_rank':1}),
      ('construction','singular-marked-ruler-permitted-operations',construction_fixture()),
      ('rational','native-separate-rational-Ore-jet',{'precision':3,'terms':[{'coefficient':1,'word':['s',{'inverse':[1,0,1]}]},{'coefficient':-1,'word':[{'inverse':[1,0,1]},'s']}]}),
      ('ordered','ordered-Heisenberg-swap',{'elements':[[1,0,0,0],[0,1,0,0],[0,0,1,0]],'scales':[2,3,1]}),
      ('witness','shared-noisy-native-triangle-witness',{**noisy,'geometry':[[str(p),str(h)] for p,h in geometry]}),
      ('pencil','rational-dual-load-observed-pencil',{'K':[[0,0],[0,2]],'G':[[1,0],[0,1]],'C':[[1],[0]]})]
    return [(tag,name,ins,out,{'receiver':receiver,'coefficient':'Q',**payload}) for (tag,receiver,payload),(name,ins,out,_) in zip(payloads,SPECS)]
def build():
    template=engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
    def execute(row,name,value=None):
        given,request,goal=example_payloads(row,value)
        for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
            install(f'search-examples/t306-{name}-{suffix}.json',json_data(data))
        runner=SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
        assert runner.translate(request)['goal']==goal
        proposal=runner.plan(goal);probe=runner.execute(proposal,goal=goal,reviewer='Theory306 main',evidence='reviewed explicit literal instance',checker_budget=1)
        return {'question':request,'proposal':proposal,'probe':probe,'feedback':'literal receiver only; no historical binding','example_prefix':f'search-examples/t306-{name}'}
    events=[];hostiles=[]
    for row in fixtures():
        event=execute(row,row[0]);assert event['probe']['status']=='constructed',event
        events.append(event)
        for key,value in [('receiver','unbound-historical-record'),('coefficient','Z')]:
            payload={**deepcopy(row[4]),key:value};event=execute(row,'hostile-'+row[0]+'-'+key,payload)
            assert event['probe']['status']=='no-certificate',event
            hostiles.append(event)
    assert (len(template._rules),len(template._interfaces))==(158,164)
    install('theory306-native-probes.json',json_data({'schema':'Theory306NativeProbes-v1','events':events,'hostile_events':hostiles,
      'native_rules':158,'native_interfaces':164,'catalogue_objects':54,'source_record_bindings':0,
      'origin':'post-proof supplied executions, not autonomous discovery or ranking evaluation','automatic_promotions':0}))
    print('PASS7 supplied constructions,14 engine hostile rejections',flush=True)
if __name__=='__main__':build()
