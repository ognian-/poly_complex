"""Actual supplied construction ASTs, with strict receiver and copy guards."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory303_probe import example_payloads
from theory331_interfaces import SPECS,engine
from theory331_services import verify,DEPENDENCY_PATH,DEPENDENCY_SHA

MODES={'geometry':['residual','effective-relation'], 'work2':['derived-cover','cycle-filling','cup-intersection'],
       'hodge':['tube','overlap'], 'metric':['boundary-flux-gluing','finite-schur-companion'],
       'completion':['fracture-sections','stationary-sections','selection-obstruction','topology-hostiles','finite-free-sections']}

def build():
 verify();events=[];bad=[];examples={}
 rows=[(fn.__name__,n,i,o) for n,i,o,fn in SPECS]
 def run(row,label,p,budget=1):
  given,request,goal=example_payloads((*row,p),deepcopy(p));e=engine(given);plan=e.plan(goal)
  assert e.translate(request)['goal']==goal
  probe=e.execute(plan,goal=goal,reviewer='Theory331 main',evidence='actual receiver-local written proof and exact scoped checks; theorem-defined objects retained',checker_budget=budget)
  for suffix,obj in [('inputs',given),('request',request),('goal',goal)]:examples[f'search-examples/t331-{label}-{suffix}.json']=obj
  return {'origin_family':row[0],'question':request,'proposal':plan,'probe':probe,'example_prefix':'search-examples/t331-'+label,
    'chronology':'semantic question frozen before proof; literal AST supplied after manual proof',
    'feedback':'receiver realization or separator; not a general benchmark theorem or record-to-port binding'}
 for row in rows:
  m=__import__('theory331_'+row[0]);p=m.fixture()
  for mode in MODES[row[0]]:
   e=run(row,row[0]+'-'+mode,m.fixture(mode));assert e['probe']['status']=='constructed',e;events.append(e)
  e=run(row,'hostile-global-'+row[0],{**p,'promote_to_global_theorem':True});assert e['probe']['status']=='no-certificate',e;bad.append(e)
  pcopy=deepcopy(p);out=SPECS[rows.index(row)][3](pcopy);assert type(out)==dict
  frozen=deepcopy(out);pcopy['malicious_mutation']=True;assert out==frozen
 for family,field,value in [('geometry','coefficient','Q'),('work2','deck_map',[1,0]),('hodge','sheet','opposite-branch'),('metric','receiver','global-Kummer'),('completion','site','solid-perfectoid')]:
  row=next(r for r in rows if r[0]==family);p=__import__('theory331_'+family).fixture()
  e=run(row,'hostile-guard-'+family,{**p,field:value});assert e['probe']['status']=='no-certificate',e;bad.append(e)
 e=run(rows[0],'zero-checker-budget',__import__('theory331_geometry').fixture(),budget=0);assert e['probe']['status']=='budget-stop',e;bad.append(e)
 native=engine([]);assert (len(native._rules),len(native._interfaces))==(305,317)
 for p,obj in examples.items():install(p,json_data(obj))
 install('theory331-native-probes-v1.json',json_data({'schema':'Theory331NativeProbes-v1','events':events,'hostile_events':bad,
   'native_rules':305,'native_interfaces':317,'catalogue_objects':54,'new_primitives':5,'source_record_bindings':0,
   'first_origin_discoveries_from_these_executions':0,'public_copy_contract_checked':True,
   'dependencies':{'path':DEPENDENCY_PATH,'sha256':DEPENDENCY_SHA},'automatic_promotions':0}))
 verify();print('PASS native realizations',len(events),'hostile/budget rejections',len(bad))
if __name__=='__main__':build()
