"""Post-adjudication supplied executions; not blind theorem discovery."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory312_interfaces import engine,SPECS
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads

def fixtures():
    values=[
      ('square',{'coefficient':'Z','receiver':'P1-times-P1-graph-square','endpoints':[0,2,3,5]}),
      ('interchange',{'coefficient':'finite-set','receiver':'common-unit-interchange',
                      'horizontal':[[0,1],[1,0]],'vertical':[[0,1],[1,0]],'unit':0}),
      ('fold',{'coefficient':'Q','receiver':'named-DGA-contraction','case':'ideal-kernel'}),
      ('graph',{'coefficient':'Q','receiver':'native-varying-graph-Tate-surface-block',
                'beta':[2,6,1,7],'map':'anti-diagonal-two-isogeny','left':'plus','right':'minus'}),
      ('integral',{'coefficient':'Z','receiver':'nested-three-state-integral-fold'})]
    return [(tag,name,ins,out,value) for (tag,value),(name,ins,out,_) in zip(values,SPECS)]

def build():
    template=engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
    def execute(row,name,value=None):
        given,request,goal=example_payloads(row,value)
        for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
            install(f'search-examples/t312-{name}-{suffix}.json',json_data(data))
        runner=SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),
                            extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
        assert runner.translate(request)['goal']==goal
        proposal=runner.plan(goal)
        probe=runner.execute(proposal,goal=goal,reviewer='Theory312 main',
                             evidence='reviewed exact native receiver',checker_budget=1)
        return {'question':request,'proposal':proposal,'probe':probe,
                'feedback':'retained local scope; no inferred source binding',
                'example_prefix':f'search-examples/t312-{name}'}
    events=[];hostiles=[]
    for row in fixtures():
        out=execute(row,row[0]);assert out['probe']['status']=='constructed',out
        events.append(out)
        for key,val in [('receiver','unbound-atlas-record'),('coefficient','R')]:
            out=execute(row,'hostile-'+row[0]+'-'+key,{**deepcopy(row[4]),key:val})
            assert out['probe']['status']=='no-certificate';hostiles.append(out)
    row=fixtures()[2]
    out=execute(row,'nonformal-fold',{**row[4],'case':'Heisenberg-times-circle'})
    assert out['probe']['status']=='constructed';events.append(out)
    for ix,key,val in [(0,'endpoints',[0,0,1,2]),(1,'unit',True),
                       (3,'beta',[2,2,2,2]),(3,'map','equal-j')]:
        row=fixtures()[ix]
        out=execute(row,'hostile-'+row[0]+'-'+key,{**row[4],key:val})
        assert out['probe']['status']=='no-certificate';hostiles.append(out)
    assert (len(template._rules),len(template._interfaces))==(179,185)
    install('theory312-native-probes.json',json_data({
        'schema':'Theory312NativeProbes-v1','events':events,'hostile_events':hostiles,
        'native_rules':179,'native_interfaces':185,'catalogue_objects':54,
        'source_record_bindings':0,'automatic_promotions':0,
        'origin':'post-proof constructive execution, not prospective autonomous discovery'}))
    print('PASS six constructive executions and14 hostiles',flush=True)

if __name__=='__main__':build()
