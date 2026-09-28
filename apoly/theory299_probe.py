"""Actual guarded constructor execution and named hostile inputs."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory299_interfaces import engine,stop_service,triangle_service,gauge_service

def fixtures():
    return [
      ('stop','marked-ruler-stop-exact','MarkedRulerStopInput','MarkedRulerStopCertificate',
       {'receiver':'oriented-marked-ruler-stop','coefficient':'Q','R':'1/2','rho':1,'a':'1/2','b':'-3/2','s':1}),
      ('triangle','metric-triangle-gluing-exact','MetricTriangleGluingInput','MetricTriangleGluingCertificate',
       {'receiver':'two-euclidean-triangles-unit-interface','coefficient':'Q','p':'1/3','h':'1/2','q':'2/3','k':'3/4'}),
      ('gauge','full-gauge-image-exact','FullGaugeImageInput','FullGaugeImageCertificate',
       {'receiver':'finite-square-coefficient-frame','coefficient':'Q','blocks':[[[0,1],[1,0]]]})]

def hostiles():
    a,b,c=[f[4] for f in fixtures()]
    changes=[('zero-rho',stop_service,a,{'rho':0}),('negative-radius',stop_service,a,{'R':-1}),
      ('not-root',stop_service,a,{'s':2}),('singular-real-lift-outside-chart',stop_service,a,{'rho':'1/2','a':0,'b':-1,'s':0}),
      ('singular-no-real-lift',stop_service,a,{'rho':'1/2','a':'6/25','b':'-31/25','s':0}),
      ('float',stop_service,a,{'R':0.5}),('code-text',stop_service,a,{'a':'sqrt(2)'}),
      ('degenerate-triangle',triangle_service,b,{'h':0}),('wrong-geometry',triangle_service,b,{'receiver':'arbitrary-cell-complex'}),
      ('wrong-coefficient',triangle_service,b,{'coefficient':'Z'}),('huge-rational',triangle_service,b,{'p':1000001}),
      ('wrong-mass',gauge_service,c,{'blocks':[[[2,0],[0,1]]]}),('nonsquare',gauge_service,c,{'blocks':[[[1,0]]]}),
      ('unbound-source',gauge_service,c,{'source_record':'t298-kahler'})]
    return [(name,fn,{**deepcopy(base),**update}) for name,fn,base,update in changes]

def build():
    events=[]
    for tag,name,ins,out,v in fixtures():
        given=[{'id':'input','type':ins,'value':v}];request={'interface':name,'inputs':['input']}
        goal={'output_type':out,'alternatives':[{'rule':name,'inputs':[{'object':'input'}]}],
          'accepted_statuses':['constructed','obstructed'],'label':name}
        for suffix,payload in [('inputs',given),('request',request),('goal',goal)]:
            install(f'search-examples/t299-{tag}-{suffix}.json',json_data(payload))
        e=engine(given);assert e.translate(request)['goal']==goal
        plan=e.plan(goal);result=e.execute(plan,goal=goal,reviewer='Theory299 main',
          evidence='literal receiver-local mathematics, not source similarity',checker_budget=1)
        assert result['status']=='constructed',result
        events.append({'question':request,'proposal':plan,'probe':result,
          'feedback':{'stop':'Repeated root has one infinitesimal mode but isolated real placement.',
            'triangle':'Static response loses both horizontal apex positions; fibre data retained.',
            'gauge':'Image invariant but original conjugation equivariance fails.'}[tag]})
    controls=[]
    for name,fn,v in hostiles():
        try:fn(v)
        except ValueError as ex:controls.append({'name':name,'rejected':str(ex)})
        else:raise AssertionError(name)
    e=engine([])
    assert (len(e._rules),len(e._interfaces))==(131,137)
    install('theory299-native-probes.json',json_data({'schema':'Theory299Probes-v1',
      'events':events,'hostile_controls':controls,'native_rules':131,'native_interfaces':137,
      'catalogue_objects':54,'origin':'authored capability probes following manual mathematics',
      'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS3 exact constructor probes and',len(controls),'hostile rejections')

if __name__=='__main__':build()
