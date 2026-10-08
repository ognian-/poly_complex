"""Actual supplied constructor probes; explicit question/proposal/probe feedback."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory303_probe import example_payloads
from theory329_interfaces import engine,SPECS
from theory329_services import verify,DEPENDENCY_PATH,DEPENDENCY_SHA
from theory329_runtime_revision import ACTIVATION_PATH,NATIVE_PROBES_PATH

def fixtures():
    from theory329_scroll import fixture as c
    from theory329_work2 import fixture as w
    from theory329_hodge import fixture as h
    from theory329_metric import fixture as m
    from theory329_completion import fixture as a
    return [c(),w(),w('marked'),h('relative'),m(),a('cone')]

def build():
    verify();rows=[(fn.__name__,n,i,o,p) for (n,i,o,fn),p in zip(SPECS,fixtures())]
    events=[];hostiles=[];examples={}
    def run(row,label,p=None,budget=1):
        given,request,goal=example_payloads(row,deepcopy(row[4] if p is None else p));native=engine(given)
        assert native.translate(request)['goal']==goal
        plan=native.plan(goal);probe=native.execute(plan,goal=goal,reviewer='Theory329 main',
          evidence='reviewed producer-bearing local construction; actual internal authority and residual retained',checker_budget=budget)
        for suffix,obj in [('inputs',given),('request',request),('goal',goal)]:examples[f'search-examples/t329-{label}-{suffix}.json']=obj
        return {'origin_family':row[0],'question':request,'proposal':plan,'probe':probe,
          'example_prefix':'search-examples/t329-'+label,'chronology':'semantic deck before proof; concrete AST and execution after proof',
          'feedback':'inspect internal scoped construction or obstruction; constructed analysis is not broad theorem promotion'}
    for row in rows:
        e=run(row,row[1]);assert e['probe']['status']=='constructed',e;events.append(e)
        e=run(row,'hostile-'+row[1],{**row[4],'promote_to_global_theorem':True})
        assert e['probe']['status']=='no-certificate',e;hostiles.append(e)
    by={r[0]:r for r in rows}
    from theory329_hodge import fixture as h
    from theory329_completion import fixture as a
    for family,label,p in [('hodge','period-pole-obstruction',h('regulator')),
                           ('hodge','first-singular-homotopy',h('integration')),
                           ('completion','punctured-raw-reconstruction',a('puncture'))]:
        e=run(by[family],label,p);assert e['probe']['status']=='constructed',e;events.append(e)
    p=deepcopy(by['scroll'][4]);p['comparison_scope']='full exact-fibre rational Hodge exhaustion'
    e=run(by['scroll'],'unsupported-full-target',p);assert e['probe']['status']=='no-certificate';hostiles.append(e)
    parent=e['example_prefix'];e=run(by['scroll'],'produced-span-after-feedback')
    assert e['probe']['status']=='constructed';e['feedback_parent']=parent
    e['feedback']='Restrict the target to its actual supplied producer span, retain full ambient exhaustion debt.';events.append(e)
    for family,label,change in [('marked','erased-cap',{'cap':'bare projection'}),
                              ('metric','borrowed-global-inverse',{'inverse_scope':'all mean-zero forcing'})]:
        e=run(by[family],label,{**by[family][4],**change});assert e['probe']['status']=='no-certificate';hostiles.append(e)
    e=run(rows[0],'zero-checker-budget',budget=0);assert e['probe']['status']=='budget-stop';hostiles.append(e)
    n=engine([]);assert(len(n._rules),len(n._interfaces))==(295,307)
    original=deepcopy(rows[0][4]);result=SPECS[0][3](original);original['cycle_coefficients'][0]='8'
    assert result['cycle_coefficients'][0]=='-1'
    for p,obj in examples.items():install(p,json_data(obj))
    verify()
    install(NATIVE_PROBES_PATH,json_data({'schema':'Theory329NativeProbes-v2',
      'events':events,'hostile_events':hostiles,'native_rules':295,'native_interfaces':307,'catalogue_objects':54,
      'new_primitives':6,'public_service_copy_contract_checked':True,
      'source_record_bindings':0,'first_origin_discoveries_from_these_executions':0,
      'runtime_dependencies':{'path':DEPENDENCY_PATH,'sha256':DEPENDENCY_SHA},
      'runtime_activation':{'path':ACTIVATION_PATH,'sha256':file_sha(ROOT/ACTIVATION_PATH)},
      'producer':{'path':'apoly/theory329_probe.py','sha256':file_sha(ROOT/'apoly/theory329_probe.py')},
      'supersedes_incomplete_runtime_receipt':{'path':'theory329-native-probes.json',
                                            'sha256':file_sha(ROOT/'theory329-native-probes.json')},
      'reexecution_reason':'fresh review detected missing flattened inherited direct-service guard',
      'mathematical_claims_changed':False,'automatic_promotions':0}))
    print('PASS supplied constructors v2',len(events),'analyses',len(hostiles),'hostile/budget rejections')
if __name__=='__main__':build()
