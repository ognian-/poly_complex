"""Frozen supplied-input proofs, hostile checks and append-only feedback."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory297_interfaces import engine,projection_service,chain_service,cycle_service

def fixtures():
    return [('projection','projection-incidence-exact','ProjectionIncidenceInput','ProjectionIncidenceCertificate',
      {'projection':[[1,0],[0,1]],'blocks':[[['3/5',0],[0,'3/5']],[['4/5',0],[0,'4/5']]],
       'coefficient':'Q','receiver':'finite-rational-projection-incidence'}),
      ('leakage','chain-coisometry-leakage-exact','ChainCoisometryInput','ChainCoisometryCertificate',
       {'d1':[[1,1]],'d2':[[1],[-1]],'w0':[[1]],'w1':[[1,0]],'w2':[[1]],
        'coefficient':'Q','receiver':'finite-rational-chain-coisometry'}),
      ('cycles','octic-integral-scheme-assembly-exact','OcticIntegralSchemeInput','OcticIntegralSchemeCertificate',
       {'basis_coefficients':[1,-2,0,1],'coefficient':'Z','receiver':'Fermat-octic-saturated-8ABCD'})]

def build():
    events=[]
    for tag,name,ins,out,value in fixtures():
        given=[{'id':'input','type':ins,'value':value}];req={'interface':name,'inputs':['input']}
        goal={'output_type':out,'alternatives':[{'rule':name,'inputs':[{'object':'input'}]}],
              'accepted_statuses':['constructed','obstructed'],'label':name}
        for suffix,payload in [('inputs',given),('request',req),('goal',goal)]:
            install(f'search-examples/t297-{tag}-{suffix}.json',json_data(payload))
        e=engine(given);assert e.translate(req)['goal']==goal
        plan=e.plan(goal);r=e.execute(plan,goal=goal,reviewer='Theory297 main',
            evidence='literal checked rational operators; no native provenance cast',checker_budget=1)
        assert r['status']=='constructed',r
        events.append({'question':req,'proposal':plan,'probe':r,
          'feedback':{'projection':'projection is exact','leakage':'nonzero compressed boundary defect; not a chain map',
                      'cycles':'integral signed scheme assembly in the marked four-lattice only'}[tag]})
    host=[]
    for label,fn,base,key,val in [
      ('floating-entry',projection_service,fixtures()[0][4],'projection',[[1.0,0],[0,1]]),
      ('trace-cast',projection_service,fixtures()[0][4],'receiver','arbitrary-real-trace-module'),
      ('multiplication-cast',projection_service,fixtures()[0][4],'receiver','native-Hamilton-product'),
      ('source-not-chain',chain_service,fixtures()[1][4],'d2',[[1],[1]]),
      ('noncoisometry',chain_service,fixtures()[1][4],'w1',[[2,0]]),
      ('coefficient-cast',chain_service,fixtures()[1][4],'coefficient','Z'),
      ('unmarked-cycle',cycle_service,fixtures()[2][4],'receiver','arbitrary-octic'),
      ('half-cycle',cycle_service,fixtures()[2][4],'basis_coefficients',['1/2',0,0,0])]:
        v=deepcopy(base);v[key]=val
        try:fn(v)
        except ValueError as ex:host.append({'name':label,'rejection':str(ex)})
        else:raise AssertionError(label)
    install('theory297-native-probes-reviewed.json',json_data({'schema':'Theory297NativeProbes-v3',
       'events':events,'hostile_controls':host,'source_record_bindings':0,
       'origin':'authored capability probes after manual mathematics; not blind discovery','automatic_promotions':0}))
    print('PASS three constructor probes, eight hostile rejections')

if __name__=='__main__':build()
