"""Literal construction events and hostile controls, not discovery counts."""
from copy import deepcopy
from theory257_adjudication import install, json_data
from theory305_interfaces import engine, k7_service, noisy_service, laurent_service, massey_service
from theory261_search import ObjectRegistry, SearchEngine
from theory303_probe import example_payloads
from theory305_metric import fixture
from theory299_transport import serial


def fixtures():
    noisy,_=fixture(perturb=True)
    return [
      ('noisy','noisy-triangle-certified-enclosure','NoisyTriangleEnclosureInput','NoisyTriangleEnclosureCertificate',
       {'receiver':'noisy-addressed-native-triangle-model','coefficient':'Q',**noisy}),
      ('laurent','native-Laurent-C-Ore-jet','NativeLaurentOreInput','NativeLaurentOreCertificate',
       {'receiver':'native-completed-Laurent-C-Ore-jet','coefficient':'Q','precision':3,
        'terms':[{'coefficient':1,'word':['s','Cinv']},{'coefficient':-1,'word':['Cinv','s']}]}),
      ('k7','Work2-K7-metric-refinement','Work2K7MetricRefinementInput','Work2K7MetricRefinementCertificate',
       {'receiver':'addressed-Work2-K7-chain','coefficient':'Q','filled':True,'weighted':False,'retain_facet':False}),
      ('ordered','ordered-Heisenberg-Massey-evaluation','OrderedHeisenbergMasseyInput','OrderedHeisenbergMasseyCertificate',
       {'receiver':'ordered-integral-Heisenberg-circle-nerve','coefficient':'Q','g':[1,0,0,0],'h':[0,0,1,0],'scaling':[2,2,4]})]


def hostiles():
    functions=[noisy_service,laurent_service,k7_service,massey_service]
    changes=[
      [('wrong-code',{'codes':[1,1]}),('no-intervention',{'epsilon':0}),
       ('sample-count',{'samples':[]}),('wrong-coefficient',{'coefficient':'R'})],
      [('forbidden-inverse',{'terms':[{'coefficient':1,'word':['einv']}]}),
       ('excess-precision',{'precision':8}),('nonliteral',{'terms':[{'coefficient':0.2,'word':['C']}]}),
       ('unknown-record',{'source_record':'all-native-coefficients'})],
      [('not-boolean',{'filled':1}),('wrong-carrier',{'receiver':'universal-chain'}),
       ('wrong-field',{'coefficient':'Z'}),('unbound-carrier',{'source_record':'unknown-K7'})],
      [('not-integral',{'g':[0.5,0,0,0]}),('bad-scaling',{'scaling':[2,2]}),
       ('not-group-element',{'h':[0,0,1]}),('wrong-nerve',{'receiver':'arbitrary-massey-triple'})]]
    for row,fn,cases in zip(fixtures(),functions,changes):
        for name,change in cases:
            yield row,name,fn,{**deepcopy(row[4]),**deepcopy(change)}


def build():
    template=engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
    def execute(row, name, value=None):
        given,request,goal=example_payloads(row,value)
        for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
            install(f'search-examples/t305-{name}-{suffix}.json',json_data(data))
        runner=SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),
                           extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
        assert runner.translate(request)['goal']==goal
        proposal=runner.plan(goal)
        result=runner.execute(proposal,goal=goal,reviewer='Theory305 main',
            evidence='literal receiver; independently reviewed mathematical contract',checker_budget=1)
        return {'question':request,'proposal':proposal,'probe':result,
                'feedback':'supplied instance only; no external atlas-record binding',
                'example_prefix':f'search-examples/t305-{name}'}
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
    assert (len(template._rules),len(template._interfaces))==(151,157)
    install('theory305-native-probes.json',json_data({'schema':'Theory305Probes-v1',
      'events':events,'hostile_events':engine_controls,'hostile_controls':controls,
      'native_rules':151,'native_interfaces':157,'catalogue_objects':54,'source_record_bindings':0,
      'origin':'post-proof supplied tests; no autonomous-discovery or performance claim',
      'automatic_promotions':0}))
    print('PASS4 native executions,8 engine rejections,16 hostile controls',flush=True)

if __name__=='__main__':build()
