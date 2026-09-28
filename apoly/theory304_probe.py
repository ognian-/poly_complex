"""Literal construction events and hostile controls, not discovery counts."""
from copy import deepcopy
from theory257_adjudication import install, json_data
from theory304_interfaces import engine, quotient_service, metric_service, curved_service, massey_service
from theory261_search import ObjectRegistry, SearchEngine
from theory303_probe import example_payloads
from theory304_metric import samples_from_native
from theory299_transport import serial


def fixtures():
    return [
      ('quotient', 'quotient-cycle-refinement', 'QuotientCycleRefinementInput',
       'QuotientCycleRefinementCertificate',
       {'receiver':'finite-rational-quotient-refinement','coefficient':'Q',
        'dimensions':[2,4,1],'down':[[1,1,0,0],[0,0,1,-1]],
        'up':[[-1],[1],[0],[0]],'core':[0],'lower_core':[0],'mode':'kernel'}),
      ('samples','sampled-triangle-response-inverse','SampledTriangleResponseInput',
       'SampledTriangleInverseCertificate',
       {'receiver':'sampled-addressed-triangle-response','coefficient':'Q',
        'epsilon':2,'codes':[1,2],
        'samples':serial(samples_from_native([(0,1),(2,2)],[1,2],2))}),
      ('curved','native-curved-Ore-jet','NativeCurvedOreInput','NativeCurvedOreCertificate',
       {'receiver':'native-polynomial-curved-Ore-jet','coefficient':'Q','precision':3,
        'terms':[{'coefficient':1,'word':['s','C']},{'coefficient':-1,'word':['C','s']}]}),
      ('massey','Heisenberg-Massey-defining-system','HeisenbergMasseyInput','HeisenbergMasseyCertificate',
       {'receiver':'native-Heisenberg-defining-system','coefficient':'Q','circle':True,
        'triple':[[1,0,0,0],[1,0,0,0],[0,1,0,0]],'scaling':[2,2,4,4]})]


def hostiles():
    functions=[quotient_service,metric_service,curved_service,massey_service]
    changes=[
      [('not-chain',{'up':[[1],[0],[0],[0]]}),('not-core',{'lower_core':[]}),
       ('float',{'down':[[1.0,1,0,0],[0,0,1,-1]]}),('bad-mode',{'mode':'erase-kernel'})],
      [('sample-count',{'samples':[]}),('wrong-code',{'codes':[1,1]}),
       ('no-intervention',{'epsilon':0}),('wrong-coefficient',{'coefficient':'R'})],
      [('forbidden-inverse',{'terms':[{'coefficient':1,'word':['Cinv']}]}),
       ('excess-precision',{'precision':8}),('nonliteral',{'terms':[{'coefficient':0.2,'word':['C']}]}),
       ('unknown-record',{'source_record':'all-native-coefficients'})],
      [('not-closed',{'triple':[[0,0,1,0],[1,0,0,0],[0,1,0,0]]}),
       ('not-exact',{'triple':[[1,0,0,0],[0,0,0,1],[0,1,0,0]]}),
       ('false-group-map',{'scaling':[2,2,3,4]}),('wrong-field',{'coefficient':'Z'})]]
    for row, fn, cases in zip(fixtures(),functions,changes):
        for name,change in cases:
            yield row, name, fn, {**deepcopy(row[4]),**deepcopy(change)}


def build():
    template=engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
    def execute(row, name, value=None):
        given,request,goal=example_payloads(row,value)
        for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
            install(f'search-examples/t304-{name}-{suffix}.json',json_data(data))
        runner=SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),
                           extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
        assert runner.translate(request)['goal']==goal
        proposal=runner.plan(goal)
        result=runner.execute(proposal,goal=goal,reviewer='Theory304 main',
            evidence='literal receiver; independently reviewed mathematical contract',checker_budget=1)
        return {'question':request,'proposal':proposal,'probe':result,
                'feedback':'supplied instance only; no external atlas-record binding',
                'example_prefix':f'search-examples/t304-{name}'}
    events=[execute(row,row[0]) for row in fixtures()]
    assert all(e['probe']['status']=='constructed' for e in events)
    controls=[];engine_controls=[];remaining={row[0]:2 for row in fixtures()}
    for row,name,fn,value in hostiles():
        try:fn(value)
        except ValueError as error:controls.append({'name':name,'service':row[0],'rejected':str(error)})
        else:raise AssertionError((row[0],name))
        if remaining[row[0]]:
            event=execute(row,'hostile-'+row[0]+'-'+name,value)
            assert event['probe']['status']=='no-certificate'
            assert event['probe']['events'][0]['result']['status']=='rejected'
            engine_controls.append(event);remaining[row[0]]-=1
    assert (len(template._rules),len(template._interfaces))==(147,153)
    install('theory304-native-probes.json',json_data({'schema':'Theory304Probes-v1',
      'events':events,'hostile_events':engine_controls,'hostile_controls':controls,
      'native_rules':147,'native_interfaces':153,'catalogue_objects':54,'source_record_bindings':0,
      'origin':'post-proof supplied tests; no autonomous-discovery or performance claim',
      'automatic_promotions':0}))
    print('PASS4 native executions,8 engine rejections,16 hostile controls',flush=True)

if __name__=='__main__':build()
