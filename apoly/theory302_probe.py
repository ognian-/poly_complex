"""Actual question/proposal/execution feedback for the three new services."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory302_interfaces import engine,interval_service,join_service,words_service

def fixtures():
    return [
      ('interval','conditional-triangle-interval-recovery','TriangleSpectralEnclosureInput','ConditionalTriangleEnclosures',
       {'receiver':'conditional-native-triangle-spectral-enclosures','coefficient':'Q','epsilon':1,'codes':[1],
        'observations':[{'lambda':'1/2','lambda_error':'1/10000','residue':[['1/2',0],[0,0]],'residue_entry_error':'1/10000'}]}),
      ('join','native-octic-skew-join','OcticSkewJoinInput','NativeOcticSkewJoin',
       {'receiver':'fixed-fermat-octic-skew-join-family','coefficient':'Q','blocks':['surface4','surface4'],'upper_entries':['2/3']}),
      ('words','native-completed-word-jet','CompletedWordJetInput','NativeCompletedWordJet',
       {'receiver':'native-completed-free-word-jets','coefficient':'Q','precision':5,
        'expression':{'op':'inverse_one_minus','arg':{'op':'generator','index':0}}})]

def hostiles():
    a,b,c=[row[4] for row in fixtures()]
    return [(name,fn,{**deepcopy(v),**update}) for name,fn,v,update in [
      ('unknown-incidence',interval_service,a,{'receiver':'all-metric-complexes'}),
      ('zero-probe',interval_service,a,{'epsilon':0}),
      ('unbounded-uncertainty',interval_service,a,{'observations':[{'lambda':1,'lambda_error':1,'residue':[[1,0],[0,1]],'residue_entry_error':0}]}),
      ('wrong-field',interval_service,a,{'coefficient':'C'}),
      ('nonFermat',join_service,b,{'receiver':'all-projective-varieties'}),
      ('missing-skew-entry',join_service,b,{'upper_entries':[]}),
      ('symbolic-parser',join_service,b,{'upper_entries':['x0']}),
      ('unknown-block',join_service,b,{'blocks':['quintic']}),
      ('commutative-cast',words_service,c,{'expression':{'op':'commute','arg':{}}}),
      ('bad-inverse',words_service,c,{'expression':{'op':'inverse_one_minus','arg':{'op':'const','value':1}}}),
      ('infinite-support',words_service,c,{'expression':{'op':'infinite_sum'}}),
      ('source-cast',words_service,c,{'source_record':'t301-solid'})]]

def build():
    events=[]
    for tag,name,ins,out,v in fixtures():
        given=[{'id':'input','type':ins,'value':v}];request={'interface':name,'inputs':['input']}
        goal={'output_type':out,'alternatives':[{'rule':name,'inputs':[{'object':'input'}]}],
          'accepted_statuses':['constructed','obstructed'],'label':name}
        for suffix,payload in [('inputs',given),('request',request),('goal',goal)]:install(f'search-examples/t302-{tag}-{suffix}.json',json_data(payload))
        e=engine(given);assert e.translate(request)['goal']==goal
        result=e.execute(e.plan(goal),goal=goal,reviewer='Theory302 main',evidence='reviewed literal native or explicitly conditional receiver',checker_budget=1)
        assert result['status']=='constructed',result
        events.append({'question':request,'proposal':e.plan(goal),'probe':result,
          'feedback':{'interval':'conditional enclosures, not native existence','join':'actual fixed-Fermat contained equations','words':'native finite I-adic word jet'}[tag]})
    controls=[]
    for name,fn,v in hostiles():
        try:fn(v)
        except ValueError as ex:controls.append({'name':name,'rejected':str(ex)})
        else:raise AssertionError(name)
    e=engine([]);assert (len(e._rules),len(e._interfaces))==(140,146)
    install('theory302-native-probes.json',json_data({'schema':'Theory302Probes-v1','events':events,'hostile_controls':controls,
      'native_rules':140,'native_interfaces':146,'catalogue_objects':54,'source_record_bindings':0,
      'origin':'manual constructions and literal checks; not autonomous discovery','automatic_promotions':0}))
    print('PASS3 literal probes,12 hostile rejections')
if __name__=='__main__':build()
