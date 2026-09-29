"""Post-proof native execution, literal rejection and honest negative analyses."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data
from theory303_probe import example_payloads
from theory322_interfaces import engine,SPECS
from theory322_services import verify

def fixtures():
    from theory322_rdic import fixture as rdic
    from theory322_fold import fixture as fold
    from theory322_hodge import fixture as hodge
    from theory322_specialization import fixture as specialization
    fs=locals()
    return [(fn.__name__,name,ins,out,fs[fn.__name__]()) for name,ins,out,fn in SPECS]

def build():
    verify();rows=fixtures();examples={};events=[];controls=[]
    def run(row,label,value=None,budget=1):
        given,request,goal=example_payloads(row,deepcopy(row[4] if value is None else value))
        native=engine(given);assert native.translate(request)['goal']==goal
        plan=native.plan(goal)
        result=native.execute(plan,goal=goal,reviewer='Theory322 main integration',
          evidence='reviewed literal receiver; negative analysis is not positive realization',checker_budget=budget)
        for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
            examples[f'search-examples/t322-{label}-{suffix}.json']=data
        return {'origin_family':row[0],'question':request,'proposal':plan,'probe':result,
          'example_prefix':f'search-examples/t322-{label}',
          'chronology':'post-proof supplied literal execution, not first-origin discovery',
          'feedback':'inspect exact receiver/domain and inner realization/obstruction flags'}
    for row in rows:
        e=run(row,row[1]);assert e['probe']['status']=='constructed',e
        events.append(e);print('native',row[1],flush=True)
        for kind,value in [('unknown-field',{**row[4],'source_record':'unbound'}),
                           ('coefficient',{**row[4],'coefficient':'F2'})]:
            e=run(row,'hostile-'+row[1]+'-'+kind,value)
            assert e['probe']['status']=='no-certificate',e
            e['feedback']='hard receiver/literal rejection, not universal no-go';controls.append(e)
    by={row[0]:row for row in rows}
    from theory322_hodge import fixture as hodge_fixture
    higher=run(by['hodge'],'resolved-higher-function-cycle',hodge_fixture('higher'))
    assert higher['probe']['status']=='constructed'
    higher['feedback']='Literal divisor cancellation constructs a higher cycle; nonzero regulator at this numeric parameter is not certified.'
    events.append(higher)
    before=next(e for e in events if e['origin_family']=='specialization')
    assert before['probe']['result']['weak_convergence_preserves_kernel'] is False
    revised=run(by['specialization'],'special-fibre-after-feedback',
                {**by['specialization'][4],'parameter':'0'})
    assert revised['probe']['result']['fibre_kernel_trace']=='1/3'
    revised['feedback']='Earlier kernel-continuity rejection changes the next request to the actual special fibre; zero-mode jump retained, not silently identified.'
    revised['feedback_parent']=before['example_prefix']
    events.append(revised)
    e=run(by['specialization'],'zero-checker-budget',budget=0);assert e['probe']['status']=='budget-stop';controls.append(e)
    native=engine([]);assert (len(native._rules),len(native._interfaces))==(253,265)
    receipt={'schema':'Theory322NativeProbes-v1','events':events,'hostile_events':controls,
      'native_rules':253,'native_interfaces':265,'new_primitives':4,'new_interfaces':4,'catalogue_objects':54,
      'source_record_bindings':0,'automatic_promotions':0,'first_origin_discoveries_from_these_executions':0}
    for p,data in examples.items():install(p,json_data(data))
    install('theory322-native-probes.json',json_data(receipt))
    print('PASS',len(events),'analyses',len(controls),'hostile/budget events',flush=True)

if __name__=='__main__':build()
