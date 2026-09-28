"""Frozen prospective completion and post-proof native constructor probes."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory313_interfaces import engine
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads

def fixtures():
    return [
      ('nontate','nonTate-crosswise-cycle','NonTateCrosswiseInput','NativeNonTateCrosswiseRecipe',
       {'coefficient':'Q','receiver':'native-varying-varying-nonTate-N2222-special',
        'beta':[2,2,2,2],'left':'plus','right':'minus','left_u':'7/9','right_u':'7/9','map':'literal-u7over9-J-to-Ei'}),
      ('hom','nonminimal-hom-transport','NonminimalHomInput','NonminimalHomCertificate',
       {'coefficient':'Q','receiver':'named-nonminimal-Hom-arity-three','case':'strict-source'}),
      ('spectral','coupled-integral-spectral','CoupledIntegralSpectralInput','CoupledIntegralSpectralCertificate',
       {'coefficient':'Q','receiver':'coupled-three-state-integral-pencil','frequency':'10'})]

def build():
    template=engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
    def runner(given):
        return SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),
             extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
    def execute(row,name,value=None):
        given,request,goal=example_payloads(row,value)
        for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
            install(f'search-examples/t313-{name}-{suffix}.json',json_data(data))
        r=runner(given);assert r.translate(request)['goal']==goal
        proposal=r.plan(goal)
        probe=r.execute(proposal,goal=goal,reviewer='Theory313 main',
                        evidence='independently reviewed literal receiver',checker_budget=1)
        return {'question':request,'proposal':proposal,'probe':probe,
                'feedback':'receiver-local only; no inferred source binding',
                'example_prefix':f'search-examples/t313-{name}'}
    events=[];hostiles=[]
    for row in fixtures():
        result=execute(row,row[0]);assert result['probe']['status']=='constructed';events.append(result)
        for key,value in [('coefficient','R'),('receiver','unbound-atlas-record')]:
            result=execute(row,'hostile-'+row[0]+'-'+key,{**row[4],key:value})
            assert result['probe']['status']=='no-certificate';hostiles.append(result)
    row=fixtures()[1]
    result=execute(row,'hom-obstruction',{**row[4],'case':'transferred-source'})
    assert result['probe']['status']=='constructed';events.append(result)
    for ix,key,value in [(0,'beta',[2,6,1,7]),(0,'left_u','-7/9'),(0,'map','equal-j'),
                          (1,'case','arbitrary-DGA'),(2,'frequency',10.0),(2,'frequency','sqrt(2)')]:
        row=fixtures()[ix]
        suffix='-expression' if ix==2 and type(value) is str else ''
        result=execute(row,'hostile-'+row[0]+'-'+key+suffix,{**row[4],key:value})
        assert result['probe']['status']=='no-certificate';hostiles.append(result)
    frozen=json.loads((ROOT/'theory313-prospective-question.json').read_text())
    r=runner(frozen['given']);goal=frozen['goal'];b=frozen['bounds']
    proposal=r.plan(goal,max_steps=b['max_steps'],max_nodes=b['max_nodes'],max_candidates=b['max_candidates'])
    probe=r.execute(proposal,goal=goal,reviewer='Theory313 main',
                    evidence='prospectively frozen graph-to-cap receiver supplied',checker_budget=2)
    assert probe['status']=='constructed',probe
    request={'interface':'graph-square-to-Thom-cap','inputs':['input']}
    translated=r.translate(request)['goal']
    assert translated['alternatives']==goal['alternatives']
    for suffix,data in [('inputs',frozen['given']),('request',request),('goal',translated)]:
        install(f'search-examples/t313-thom-{suffix}.json',json_data(data))
    event={'question':request,'frozen_goal':goal,'proposal':proposal,'probe':probe,
           'question_pin':{'path':'theory313-prospective-question.json','sha256':file_sha(ROOT/'theory313-prospective-question.json')},
           'feedback':'same frozen missing-adapter question now has actual two-step construction; manually supplied mathematics, not autonomous theorem discovery',
           'example_prefix':'search-examples/t313-thom'}
    events.append(event)
    r2=runner(frozen['given']);limited=r2.plan(goal,max_steps=2,max_nodes=16,max_candidates=2)
    stopped=r2.execute(limited,goal=goal,reviewer='Theory313 main',evidence='budget hostile',checker_budget=1)
    assert stopped['status']!='constructed',stopped
    hostiles.append({'question':request,'proposal':limited,'probe':stopped,
                     'feedback':'one checker call cannot discharge two constructors','example_prefix':'search-examples/t313-thom-budget'})
    assert (len(template._rules),len(template._interfaces))==(183,190)
    install('theory313-native-probes.json',json_data({
      'schema':'Theory313NativeProbes-v1','events':events,'hostile_events':hostiles,
      'native_rules':183,'native_interfaces':190,'catalogue_objects':54,
      'source_record_bindings':0,'automatic_promotions':0,
      'origin':'four post-proof probes plus one pre-implementation frozen adapter question; manual mathematics supplied all new rules'}))
    print('PASS five native paths and13 hostile/budget probes',flush=True)

if __name__=='__main__':build()
