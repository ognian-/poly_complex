"""Actual guarded requests, execution and hostile feedback for native services."""
from copy import deepcopy
import sympy as s
from theory257_adjudication import install,json_data
from theory301_metric import forward
from theory301_interfaces import engine,active_inverse_service,active_probe_service,octic_blocks_service

def mat(A):return [[str(A[i,j]) for j in range(2)] for i in range(2)]
def fixtures():
    d=forward([(-1,s.Rational(1,2)),(0,s.Rational(1,2)),(1,s.Rational(1,2))],[1,2,3],1)
    return [
      ('inverse','active-triangle-response-inverse','ActiveTriangleResponseInput','ActiveTriangleInverseCertificate',
       {'receiver':'addressed-active-mass-triangle-response','coefficient':'Q','epsilon':1,'codes':[1,2,3],
        'constant_block':mat(d['constant_block']),
        'poles':[{'pole':str(q),'residue':mat(S)} for q,S in d['poles']]}),
      ('probes','finite-active-triangle-probes','ActiveTriangleFamilyInput','FiniteActiveProbeCertificate',
       {'receiver':'addressed-active-mass-triangle-family','coefficient':'Q','codes':[1,2],'apices':[[0,'1/4'],[1,'1/6']]}),
      ('blocks','fermat-octic-block-producer','EvenOcticCharacterInput','EvenOcticBlockProducer',
       {'receiver':'standard-fermat-octic-even-dimensional','coefficient':'Q','character':[1,5,6,4,1,1,5,5,6,6]})]

def hostiles():
    a,b,c=[r[4] for r in fixtures()]
    entries=[('wrong-energy',active_inverse_service,a,{'constant_block':[[1,0],[0,1]]}),
     ('duplicate-address',active_inverse_service,a,{'codes':[1,1,3]}),
     ('unperturbed-observer',active_inverse_service,a,{'epsilon':0}),
     ('wrong-code-mass',active_inverse_service,a,{'codes':[2,3,4]}),
     ('partial-poles',active_inverse_service,a,{'poles':a['poles'][:2]}),
     ('unknown-incidence',active_inverse_service,a,{'receiver':'arbitrary-metric-complex'}),
     ('degenerate-apex',active_probe_service,b,{'apices':[[0,0],[1,1]]}),
     ('floating-height',active_probe_service,b,{'apices':[[0,0.25],[1,1]]}),
     ('not-rational-hodge',octic_blocks_service,c,{'character':[1,1,4,6,6,6]}),
     ('wrong-fibre',octic_blocks_service,c,{'receiver':'all-smooth-projective-varieties'}),
     ('boolean-character',octic_blocks_service,c,{'character':[True,7]}),
     ('unbound-source',octic_blocks_service,c,{'source_record':'t300-geometry'})]
    return [(name,fn,{**deepcopy(v),**update}) for name,fn,v,update in entries]

def build():
    events=[]
    for tag,name,ins,out,v in fixtures():
        given=[{'id':'input','type':ins,'value':v}];request={'interface':name,'inputs':['input']}
        goal={'output_type':out,'alternatives':[{'rule':name,'inputs':[{'object':'input'}]}],
              'accepted_statuses':['constructed','obstructed'],'label':name}
        for suffix,payload in [('inputs',given),('request',request),('goal',goal)]:
            install(f'search-examples/t301-{tag}-{suffix}.json',json_data(payload))
        e=engine(given);assert e.translate(request)['goal']==goal
        result=e.execute(e.plan(goal),goal=goal,reviewer='Theory301 main',
          evidence='reviewed literal receiver, no source-record binding',checker_budget=1)
        assert result['status']=='constructed',result
        events.append({'question':request,'proposal':e.plan(goal),'probe':result,
          'feedback':{'inverse':'Changed native observer recovers formerly ambiguous geometry.',
            'probes':'One forced collision rejected, second exact probe recovers geometry.',
            'blocks':'Compositional native CI recipe, not numerical periods or general Hodge.'}[tag]})
    controls=[]
    for name,fn,v in hostiles():
        try:fn(v)
        except ValueError as ex:controls.append({'name':name,'rejected':str(ex)})
        else:raise AssertionError(name)
    e=engine([]);assert (len(e._rules),len(e._interfaces))==(137,143)
    install('theory301-native-probes.json',json_data({'schema':'Theory301Probes-v1','events':events,
      'hostile_controls':controls,'native_rules':137,'native_interfaces':143,'catalogue_objects':54,
      'origin':'manual mechanisms, executable literal tests; not autonomous theorem discovery',
      'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS3 literal probes,12 hostile rejections')

if __name__=='__main__':build()
