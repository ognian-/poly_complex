"""Migration-only comparison, frozen literal probes and bounded feedback."""
import time,json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory293_native import engine as old_engine
from theory294_native import engine,inverse_cycle,period_service,spectral_fold,comparison_five,product_heat
from theory294_live_search_current import AtlasObjectBoundSearch
from theory293_live_search_current import CURRENT as OLD

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def fixtures():
    rows=[[0,0,0,0] for _ in range(24)]
    rows[6]=['1024/3',2048,512,-1536]
    rows[9]=['2048/3',-3072,-1024,4096]
    rows[14]=['1024/3',-2048,512,1536]
    rows[17]=['2048/3',3072,-1024,-4096]
    return [
      ('inverse','calibrated-cycle-inverse-exact','CalibratedCycleInverseInput','CalibratedCycleInverseCertificate',
       {'carrier':'Fermat-octic-T0-e-Hodge4','coefficient':'Q','calibration':'Theory293-actual-Betti-residue-comparison','rows':rows}),
      ('period','octic-projective-period-exact','OcticProjectivePeriodInput','OcticProjectivePeriodCertificate',
       {'block':1,'order':7,'receiver':'octic-marked-local-projective-period','coefficient':'Q'}),
      ('fold','spectral-fold-leakage-exact','SpectralFoldLeakageInput','SpectralFoldLeakageCertificate',
       {'operator':[[2,1],[1,2]],'inclusion':[[1],[0]],'receiver':[[2]],'coefficient':'Q'}),
      ('comparison','cochain-comparison-five-exact','CochainComparisonFiveInput','CochainComparisonFiveCertificate',
       {'dimension':1,'inputs':[{'degree':1,'values':[1]}]*5,'direction':'whitney-to-aw'}),
      ('heat','gamma-product-heat-exact','GammaProductHeatInput','GammaProductHeatCertificate',
       {'shape_a':'1','shape_b':'1','power_a':'1','power_b':'1','receiver':'independent-gamma-product-positive-trace','coefficient':'Q'})]

def build():
    t=time.perf_counter();old=old_engine([]);old_time=time.perf_counter()-t
    t=time.perf_counter();flat=engine([],include_new=False);flat_time=time.perf_counter()-t
    assert old._rules_digest==flat._rules_digest
    assert list(old._rules)==list(flat._rules) and list(old._interfaces)==list(flat._interfaces)
    assert old.registry.raw_types==flat.registry.raw_types
    assert all(flat._pins.get(p)==h for p,h in old._pins.items())
    assert old._rules['transfer-coinvariant-detector'].contract_id=='T267-canonical-retraction-metadata-v1'
    # Same literal receiver checks under both contracts (not a full historical replay).
    sample=fixtures()[2][4]
    t=time.perf_counter();live=AtlasObjectBoundSearch(given=[],use_catalogue=False,config=OLD)
    facade_time=time.perf_counter()-t
    assert not live.source_materialized and len(live.native._rules)==118
    live.close()
    performance={'schema':'Theory294SearchInitialization-v1',
      'old_engine_seconds':old_time,'flattened_inherited_seconds':flat_time,'new_facade_seconds':facade_time,
      'same_process_single_run_not_benchmark_distribution':True,
      'profiler_diagnostic':{'profiled_old_total_seconds':201.241,'inherited_scanner_calls':18,
          'profiled_AST_walk_calls':4249377,'direct_timing_comparable_to_profiled_timing':False},
      'inherited_contract_digest_equal':True,'rule_and_interface_order_equal':True,'raw_types_equal':True,
      'all_inherited_source_pins_retained':True,'registry_and_verdict_cache':False,
      'historical_transfer_guard_preserved':True,'new_rule_count':118,'new_interface_count':124,
      'old_source_index_materialization_optimized':False,'automatic_promotions':0}
    if not (ROOT/'theory294-search-performance-final.json').exists():
        performance['includes_reviewed_package_import_closure']=True
        install('theory294-search-performance-final.json',json_data(performance))
    events=[]
    for tag,name,ins,out,value in fixtures():
        given=[{'id':'input','type':ins,'value':value}]
        req={'interface':name,'inputs':['input']}
        goal={'output_type':out,'alternatives':[{'rule':name,'inputs':[{'object':'input'}]}],
          'accepted_statuses':['constructed','obstructed'],'label':name}
        for suffix,payload in [('inputs',given),('request',req),('goal',goal)]:
            install('search-examples/t294-'+tag+'-'+suffix+'.json',json_data(payload))
        native=engine(given);translation=native.translate(req)
        assert translation['goal']==goal
        plan=native.plan(goal)
        result=native.execute(plan,goal=goal,reviewer='Theory294 main',
          evidence='literal guarded receiver; external calibration and native realization guards retained',checker_budget=1)
        assert result['status']=='constructed',result
        events.append({'tag':tag,'frozen_request':req,'independent_goal':goal,'proposal':plan,'result':result,
          'origin':'manual exact receiver fixture; not blind discovery','checker_calls':1})
    hostile=[]
    for tag,fn,base,key,bad in [
      ('uncalibrated',inverse_cycle,fixtures()[0][4],'calibration','rational-deRham-only'),
      ('wrong-fibre',inverse_cycle,fixtures()[0][4],'carrier','generic-octic'),
      ('float-period',period_service,fixtures()[1][4],'block',1.0),
      ('global-period',period_service,fixtures()[1][4],'receiver','absolute-integral-period-matrix'),
      ('non-isometry',spectral_fold,fixtures()[2][4],'inclusion',[[1],[1]]),
      ('nonselfadjoint',spectral_fold,fixtures()[2][4],'operator',[[1,-1],[0,0]]),
      ('arity-six',comparison_five,fixtures()[3][4],'inputs',[{'degree':1,'values':[1]}]*6),
      ('unknown-coefficient',product_heat,fixtures()[4][4],'coefficient','Fp'),
      ('not-positive',product_heat,fixtures()[4][4],'shape_a',0),
      ('unrelated-trace',product_heat,fixtures()[4][4],'receiver','group-von-Neumann-trace')]:
        value=deepcopy(base);value[key]=bad
        try:fn(value)
        except (ValueError,TypeError) as err:hostile.append({'name':tag,'status':'rejected','message':str(err)})
        else:raise AssertionError(tag)
    feedback=[
      {'question':'Does the exact mixed Hodge branch have a cycle producer?',
       'proposal':'use old two quadratics and fourth-power-linear quartics',
       'probe':'actual3x3minors force s²=t²','feedback':'reject stated ansatz; retain broad producer hole'},
      {'question':'Can exact fold heat intertwining certify native filling?',
       'proposal':'use coarse spectral equality','probe':'square fold hides filling mode0->4',
       'feedback':'retain invisible fibre chain and native cell witness'},
      {'question':'Can Fox-H absolute values supply rational Betti classes?',
       'proposal':'reuse matching projective ODE','probe':'normalized ratio identified; absolute phase/calibration absent',
       'feedback':'accept projective analytic adapter only'},
      {'question':'Does paid cyclic stripping improve AC exploration?',
       'proposal':'branch compiled conjugations in prefixDAG','probe':'frozen fourteen-source panel',
       'feedback':'no solve gain; do not change default'}]
    install('theory294-native-probes-final.json',json_data({'schema':'Theory294NativeProbes-final','events':events,
       'hostile_controls':hostile,'feedback':feedback,'source_record_bindings':0,
       'live_initialization_pins':pin('theory294-search-performance-final.json'),'automatic_promotions':0}))
    print('PASS equal inherited contracts; five new supplied-input probes; ten hostile controls')

if __name__=='__main__':build()
