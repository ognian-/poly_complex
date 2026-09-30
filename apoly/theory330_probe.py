"""Supplied-analysis executions; theorem-defined receivers stay explicit."""
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory303_probe import example_payloads
from theory330_interfaces import SPECS,engine
from theory330_services import verify,DEPENDENCY_PATH,DEPENDENCY_SHA

def fixtures():
    return [__import__('theory330_'+name).fixture() for name in
            ('geometry','work2','hodge','metric','completion')]

def build():
    verify();events=[];bad=[];examples={}
    rows=[(fn.__name__,n,i,o,p) for (n,i,o,fn),p in zip(SPECS,fixtures())]
    def run(row,label,p=None,budget=1):
        given,request,goal=example_payloads(row,deepcopy(row[4] if p is None else p))
        e=engine(given);plan=e.plan(goal)
        assert e.translate(request)['goal']==goal
        probe=e.execute(plan,goal=goal,reviewer='Theory330 main',
           evidence='actual receiver-local written argument and supplied bounded analysis; internal residuals retained',checker_budget=budget)
        for suffix,obj in [('inputs',given),('request',request),('goal',goal)]:
            examples[f'search-examples/t330-{label}-{suffix}.json']=obj
        return {'origin_family':row[0],'question':request,'proposal':plan,'probe':probe,
                'example_prefix':'search-examples/t330-'+label,
                'chronology':'frozen semantic question before proof; literal AST after proof',
                'feedback':'constructed analysis is not a general theorem, algorithmic solution, or record binding'}
    for row in rows:
        e=run(row,row[1]);assert e['probe']['status']=='constructed',e;events.append(e)
        e=run(row,'hostile-'+row[1],{**row[4],'promote_to_global_theorem':True})
        assert e['probe']['status']=='no-certificate',e;bad.append(e)
    by={r[0]:r for r in rows}
    for family,label,mode in [('geometry','scroll-section-chamber','sections'),('geometry','all-degree-PDE','PDE'),
       ('hodge','basepoint-triple-comparison','comparison'),('completion','polynomial-coefficient-fracture','polynomial-fracture'),
       ('completion','stationary-derived-debt','roos'),('metric','observable-overlap','overlap-observability'),
       ('metric','symmetric-flip-witness','flip-witness')]:
        p=__import__('theory330_'+family).fixture(mode)
        e=run(by[family],label,p);assert e['probe']['status']=='constructed',e;events.append(e)
    for family,label,field,value in [('geometry','pairing-only-membership','target','arbitrary rational Hodge class'),
       ('geometry','wrong-coefficient','coefficient','Z'),('completion','silent-analytic-site','site','solid-analytic-stack')]:
        e=run(by[family],label,{**by[family][4],field:value});assert e['probe']['status']=='no-certificate',e;bad.append(e)
    e=run(rows[0],'zero-checker-budget',budget=0);assert e['probe']['status']=='budget-stop',e;bad.append(e)
    native=engine([]);assert (len(native._rules),len(native._interfaces))==(300,312)
    original=deepcopy(rows[0][4]);result=SPECS[0][3](original);original['cycle_coefficients'][0]='8'
    assert result['cycle_action'][0]=='-1'
    for p,obj in examples.items():install(p,json_data(obj))
    install('theory330-native-probes-v1.json',json_data({'schema':'Theory330NativeProbes-v1',
       'events':events,'hostile_events':bad,'native_rules':300,'native_interfaces':312,
       'catalogue_objects':54,'new_primitives':5,'source_record_bindings':0,
       'first_origin_discoveries_from_these_executions':0,'public_copy_contract_checked':True,
       'dependencies':{'path':DEPENDENCY_PATH,'sha256':DEPENDENCY_SHA},'automatic_promotions':0}))
    verify();print('PASS native analyses',len(events),'hostile/budget rejections',len(bad))
if __name__=='__main__':build()
