"""Post-proof literal question/proposal/probe/feedback and hostile gates."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory307_interfaces import engine,SPECS
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads

def fixtures():
    payloads=[
      ('characters','finite-rational-commuting-involutions',{'generators':[[[1,0],[0,-1]]]}),
      ('projectors','rational-one-sided-projector-flag',{'P1':[[1,0],[0,0]],'P2':[[1,2],[0,0]],'E':[[1,0],[0,1]]}),
      ('metric','rational-port-complete-gluing',{'components':[
        {'K':[[1,0,0],[0,2,0],[0,0,7]],'G':[[1,0,0],[0,1,0],[0,0,1]],'external':[[1],[0],[0]],'ports':[[1],[1],[0]]},
        {'K':[[3]],'G':[[1]],'external':[[1]],'ports':[[1]]}],
        'coupling':[[1,-1],[-1,1]],'probes':[1,3]})]
    return [(tag,name,ins,out,{'receiver':receiver,'coefficient':'Q',**payload}) for (tag,receiver,payload),(name,ins,out,_) in zip(payloads,SPECS)]
def build():
    template=engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
    def execute(row,name,value=None):
        given,request,goal=example_payloads(row,value)
        for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
            install(f'search-examples/t307-{name}-{suffix}.json',json_data(data))
        runner=SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
        assert runner.translate(request)['goal']==goal
        proposal=runner.plan(goal);probe=runner.execute(proposal,goal=goal,reviewer='Theory307 main',evidence='reviewed explicit literal instance',checker_budget=1)
        return {'question':request,'proposal':proposal,'probe':probe,'feedback':'literal receiver only; no historical binding','example_prefix':f'search-examples/t307-{name}'}
    events=[];hostiles=[]
    for row in fixtures():
        event=execute(row,row[0]);assert event['probe']['status']=='constructed',event
        events.append(event)
        for key,value in [('receiver','unbound-historical-record'),('coefficient','Z')]:
            payload={**deepcopy(row[4]),key:value};event=execute(row,'hostile-'+row[0]+'-'+key,payload)
            assert event['probe']['status']=='no-certificate',event
            hostiles.append(event)
    assert (len(template._rules),len(template._interfaces))==(161,167)
    install('theory307-native-probes.json',json_data({'schema':'Theory307NativeProbes-v1','events':events,'hostile_events':hostiles,
      'native_rules':161,'native_interfaces':167,'catalogue_objects':54,'source_record_bindings':0,
      'origin':'post-proof supplied executions, not autonomous discovery or ranking evaluation','automatic_promotions':0}))
    print('PASS3 supplied constructions,6 engine hostile rejections',flush=True)
if __name__=='__main__':build()
