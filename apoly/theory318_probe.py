"""Post-proof native execution, literal rejection and honest negative analyses."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data
from theory303_probe import example_payloads
from theory318_interfaces import engine,SPECS
from theory318_services import verify

def fixtures():
    from theory318_rdic import example_packet as rdic
    from theory318_ruler import example_packet as ruler
    from theory318_hodge import fixture as hodge
    from theory318_geometry import fixture as geometry
    from theory318_transfer import fixture as transfer
    from theory318_metric import fixture as metric
    from theory318_overlap import fixture as overlap
    from theory318_corner import fixture as corner
    fs=locals()
    return [(fn.__name__,name,ins,out,fs[fn.__name__]()) for name,ins,out,fn in SPECS]

def build():
    verify();rows=fixtures();examples={};events=[];controls=[]
    def run(row,label,value=None,budget=1):
        given,request,goal=example_payloads(row,deepcopy(row[4] if value is None else value))
        native=engine(given);assert native.translate(request)['goal']==goal
        plan=native.plan(goal)
        result=native.execute(plan,goal=goal,reviewer='Theory318 main integration',
          evidence='reviewed literal receiver; negative analysis is not positive realization',checker_budget=budget)
        for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
            examples[f'search-examples/t318-{label}-{suffix}.json']=data
        return {'origin_family':row[0],'question':request,'proposal':plan,'probe':result,
          'example_prefix':f'search-examples/t318-{label}',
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
      ('rdic','constant-weight-positive',{**by['rdic'][4],'weight_exponent':'0'},'uniform_minimal_filling_bound',True),
      ('transfer','missing-binary-negative',{**by['transfer'][4],'p2_scale':'0'},'all_arity_equations',False),
      ('overlap','equal-overlaps-positive',{**by['overlap'][4],'overlap_defect':['1','1']},'global_primitive_correction_exists',True),
      ('hodge','zero-class-positive',{**by['hodge'][4],'combination':['0','0']},'requested_class_representable_over_B',True)]:
        e=run(by[family],label,value);assert e['probe']['status']=='constructed'
        assert e['probe']['result'][field] is answer,e
        e['feedback']=field+'='+str(answer)+'; retain the scoped result, not a blanket positive certificate';events.append(e)
    assert not events[0]['probe']['result']['test_cycle_L2_primitive_exists']
    e=run(by['metric'],'zero-checker-budget',budget=0);assert e['probe']['status']=='budget-stop';controls.append(e)
    native=engine([]);assert (len(native._rules),len(native._interfaces))==(229,241)
    receipt={'schema':'Theory318NativeProbes-v1','events':events,'hostile_events':controls,
      'native_rules':229,'native_interfaces':241,'new_primitives':8,'new_interfaces':8,'catalogue_objects':54,
      'source_record_bindings':0,'automatic_promotions':0,'first_origin_discoveries_from_these_executions':0}
    for p,data in examples.items():install(p,json_data(data))
    install('theory318-native-probes.json',json_data(receipt))
    print('PASS',len(events),'analyses',len(controls),'hostile/budget events',flush=True)

if __name__=='__main__':build()
