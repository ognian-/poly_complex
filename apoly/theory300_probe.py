"""Actual native calls; route recipes do not pretend to output numerical cycles."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory300_interfaces import engine,singular_service,response_service,fermat_route_service

def fixtures():
    return [
      ('singular','singular-marked-ruler-exact','SingularMarkedRulerInput','SingularMarkedRulerCertificate',
       {'receiver':'singular-oriented-marked-ruler-stop','coefficient':'Q','R':'1/2','rho':'1/2','a':0,'b':-1,'s':0}),
      ('response','multi-apex-response-exact','MultiApexResponseInput','MultiApexResponseCertificate',
       {'receiver':'unit-base-independent-triangle-family','coefficient':'Q','apices':[[-1,'1/2'],[0,'1/2'],[1,'1/2']]}),
      ('fermat','fermat-octic-producer-route','FermatOcticCharacterInput','FermatOcticProducerRoute',
       {'receiver':'signed-fermat-octic-fourfold-at-zero','coefficient':'Q','character':[1,1,5,5,6,6]})]

def hostiles():
    a,b,c=[f[4] for f in fixtures()]
    changes=[('zero-rho',singular_service,a,{'rho':0}),('not-singular',singular_service,a,{'s':1}),
      ('float',singular_service,a,{'R':0.5}),('code-text',singular_service,a,{'a':'sqrt(2)'}),
      ('degenerate-triangle',response_service,b,{'apices':[[0,0]]}),
      ('wrong-geometry',response_service,b,{'receiver':'arbitrary-cell-complex'}),
      ('wrong-coefficient',response_service,b,{'coefficient':'Z'}),
      ('too-many-apices',response_service,b,{'apices':[[0,1]]*9}),
      ('complex-middle-not-rational',fermat_route_service,c,{'character':[1,1,4,6,6,6]}),
      ('wrong-fibre',fermat_route_service,c,{'receiver':'all-smooth-octic-fourfolds'}),
      ('boolean-entry',fermat_route_service,c,{'character':[True,1,5,5,6,6]}),
      ('unbound-source',fermat_route_service,c,{'source_record':'t300-geometry'})]
    return [(name,fn,{**deepcopy(base),**update}) for name,fn,base,update in changes]

def build():
    events=[]
    for tag,name,ins,out,v in fixtures():
        given=[{'id':'input','type':ins,'value':v}];request={'interface':name,'inputs':['input']}
        goal={'output_type':out,'alternatives':[{'rule':name,'inputs':[{'object':'input'}]}],
          'accepted_statuses':['constructed','obstructed'],'label':name}
        for suffix,payload in [('inputs',given),('request',request),('goal',goal)]:
            install(f'search-examples/t300-{tag}-{suffix}.json',json_data(payload))
        e=engine(given);assert e.translate(request)['goal']==goal
        plan=e.plan(goal);result=e.execute(plan,goal=goal,reviewer='Theory300 main',
          evidence='literal reviewed receiver, not source-record binding',checker_budget=1)
        assert result['status']=='constructed',result
        events.append({'question':request,'proposal':plan,'probe':result,
          'feedback':{'singular':'Two actual lifts recovered from previously excluded chart.',
            'response':'Three equal-height apices retain a circle of metric ambiguity.',
            'fermat':'Actual correspondence recipe for rational character sector, not numerical divisor coordinates.'}[tag]})
    controls=[]
    for name,fn,v in hostiles():
        try:fn(v)
        except ValueError as ex:controls.append({'name':name,'rejected':str(ex)})
        else:raise AssertionError(name)
    e=engine([]);assert (len(e._rules),len(e._interfaces))==(134,140)
    install('theory300-native-probes-v2.json',json_data({'schema':'Theory300Probes-v2',
      'events':events,'hostile_controls':controls,'native_rules':134,'native_interfaces':140,
      'catalogue_objects':54,'origin':'authored capability probes following manual mathematics',
      'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS3 exact constructor probes and',len(controls),'hostile rejections')

if __name__=='__main__':build()
