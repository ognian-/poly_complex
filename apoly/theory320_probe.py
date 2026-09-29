"""Post-proof native execution, literal rejection and honest negative analyses."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data
from theory303_probe import example_payloads
from theory320_interfaces import engine,SPECS
from theory320_services import verify

def fixtures():
    from theory320_rdic import fixture as rdic
    from theory320_fold import fixture as fold
    from theory320_hodge import fixture as hodge
    from theory320_transfer import fixture as transfer
    from theory320_metric import fixture as metric
    from theory320_joint import fixture as joint
    fs=locals()
    return [(fn.__name__,name,ins,out,fs[fn.__name__]()) for name,ins,out,fn in SPECS]

def build():
    verify();rows=fixtures();examples={};events=[];controls=[]
    def run(row,label,value=None,budget=1):
        given,request,goal=example_payloads(row,deepcopy(row[4] if value is None else value))
        native=engine(given);assert native.translate(request)['goal']==goal
        plan=native.plan(goal)
        result=native.execute(plan,goal=goal,reviewer='Theory320 main integration',
          evidence='reviewed literal receiver; negative analysis is not positive realization',checker_budget=budget)
        for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
            examples[f'search-examples/t320-{label}-{suffix}.json']=data
        return {'origin_family':row[0],'question':request,'proposal':plan,'probe':result,
          'example_prefix':f'search-examples/t320-{label}',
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
    for family,label,value,field,answer in [
      ('joint','nonregular-section',{**by['joint'][4],'parameter':'4'},'cycle_constructed',False),
      ('metric','zero-weight-analysis',{**by['metric'][4],'epsilon':'0'},'positive_s_zero_count',None),
      ('joint','cycle-with-no-L2-primitive',by['joint'][4],'response_L2_primitive',False)]:
        e=run(by[family],label,value);assert e['probe']['status']=='constructed'
        assert e['probe']['result'][field] is answer,e
        e['feedback']=field+'='+str(answer)+'; preserve bounded negative analysis';events.append(e)
    e=run(by['metric'],'zero-checker-budget',budget=0);assert e['probe']['status']=='budget-stop';controls.append(e)
    native=engine([]);assert (len(native._rules),len(native._interfaces))==(243,255)
    receipt={'schema':'Theory320NativeProbes-v1','events':events,'hostile_events':controls,
      'native_rules':243,'native_interfaces':255,'new_primitives':6,'new_interfaces':6,'catalogue_objects':54,
      'source_record_bindings':0,'automatic_promotions':0,'first_origin_discoveries_from_these_executions':0}
    for p,data in examples.items():install(p,json_data(data))
    install('theory320-native-probes.json',json_data(receipt))
    print('PASS',len(events),'analyses',len(controls),'hostile/budget events',flush=True)

if __name__=='__main__':build()
