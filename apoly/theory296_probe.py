"""Executable literal inputs and exact guard rejection, separately adjudicated."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory296_native import engine,marked_lattice_service,cancellation_service

def fixtures():
    return [('lattice','marked-octic-lattice-exact','MarkedOcticLatticeInput','MarkedOcticLatticeCertificate',
      {'coordinates':[8,0,0,0],'coefficient':'Q','receiver':'octic-Fermat-Theory293-ABCD-Betti'}),
      ('cancel','integral-unit-cancellation-exact','IntegralUnitCancellationInput','IntegralUnitCancellationCertificate',
      {'boundary_matrix':[[1,2],[3,7]],'coefficient':'Z','receiver':'finite-free-chain-unit-pivot'})]

def build():
    events=[]
    for tag,name,ins,out,value in fixtures():
        given=[{'id':'input','type':ins,'value':value}]
        req={'interface':name,'inputs':['input']}
        goal={'output_type':out,'alternatives':[{'rule':name,'inputs':[{'object':'input'}]}],
          'accepted_statuses':['constructed','obstructed'],'label':name}
        for suffix,payload in [('inputs',given),('request',req),('goal',goal)]:
            install(f'search-examples/t296-{tag}-{suffix}.json',json_data(payload))
        e=engine(given);assert e.translate(req)['goal']==goal
        p=e.plan(goal);r=e.execute(p,goal=goal,reviewer='Theory296 main',evidence='literal reviewed input; retain mathematical scope',checker_budget=1)
        assert r['status']=='constructed',r
        events.append({'question':req,'proposal':p,'probe':r,'feedback':'supplied input construction, not source binding'})
    host=[]
    for name,fn,base,key,bad in [
      ('unmarked',marked_lattice_service,fixtures()[0][4],'receiver','arbitrary-octic'),
      ('float',marked_lattice_service,fixtures()[0][4],'coordinates',[8.0,0,0,0]),
      ('torsion',cancellation_service,fixtures()[1][4],'boundary_matrix',[[2,0],[0,1]]),
      ('rational',cancellation_service,fixtures()[1][4],'coefficient','Q'),
      ('directed-cast',cancellation_service,fixtures()[1][4],'receiver','native-directed-filler')]:
        v=deepcopy(base);v[key]=bad
        try:fn(v)
        except ValueError as ex:host.append({'name':name,'rejection':str(ex)})
        else:raise AssertionError(name)
    v=deepcopy(fixtures()[0][4]);v['coordinates']=[1,0,0,0]
    negative=marked_lattice_service(v);assert not negative['integral']
    install('theory296-native-probes-v2.json',json_data({'schema':'Theory296NativeProbes-v2',
      'events':events,'hostile_controls':host,'nonintegral_certificate':negative,
      'retained_development_receipts':['theory296-native-probes.json','theory296-native-probes-final.json'],
      'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS two native constructions, five rejections, one exact negative certificate')
if __name__=='__main__':build()
