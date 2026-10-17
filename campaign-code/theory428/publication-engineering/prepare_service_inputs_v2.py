"""Reviewable14-service registry and strict normalization adapter; no admission."""
from common_v1 import *
from campaign_config_v1 import *
from prepare_root_inputs_v1 import norm,unique
import argparse

WRAPPER='''"""Exact child-call normalizer; mathematical/root authority remains separate."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,tempfile
ROOT=Path(__file__).resolve().parents[4]
SPEC=Path(__file__).with_name('service-specifications.json')
SPEC_DIGEST='__SPEC_DIGEST__'
def need(v,reason):
 if not v:raise ValueError(reason)
def strict(raw):
 def pairs(rows):
  d={}
  for k,v in rows:need(k not in d,'Duplicate JSON key');d[k]=v
  return d
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:need(False,'Nonfinite JSON'))
def verify(p):
 target=ROOT/p['path'];need(target.resolve()==target and '..'not in Path(p['path']).parts,'Noncanonical dependency')
 b=target.read_bytes();need(len(b)==p['bytes']and sha256(b).hexdigest()==p['sha256'],'Changed dependency: '+p['path'])
def execute(ident,path):
 raw=Path(path).read_bytes();need(len(raw)<=100000,'Input byte budget');q=strict(raw);need(type(q)is dict,'Object request required')
 body=SPEC.read_bytes();need(sha256(body).hexdigest()==SPEC_DIGEST,'Changed service specification');spec=strict(body)
 need(ident in spec['services'],'Unknown exact service');row=spec['services'][ident]
 need(len(raw)<=row['max_input_bytes'],'Exact service byte budget')
 need(q.get('schema')==row['request_schema'],'Exact service request schema')
 if row['request_kind'] is not None:need(q.get('kind')==row['request_kind'],'Exact service operation required')
 deps=[row['child'],*row['dependencies']]
 for p in deps:verify(p)
 with tempfile.TemporaryDirectory(prefix='t428-checked-')as d:
  frozen=Path(d)/'input.json';frozen.write_bytes(raw)
  prefix=['bash','campaign-code/theory361/run-python.sh']if row['environment']=='sage'else[sys.executable,'-B']
  result=subprocess.run([*prefix,row['child']['path'],str(frozen)],cwd=ROOT,capture_output=True,timeout=row['timeout_seconds'])
  need(frozen.read_bytes()==raw,'Frozen caller input changed')
 need(SPEC.read_bytes()==body,'Specification changed during call')
 for p in deps:verify(p)
 value=strict(result.stdout);need(type(value)is dict and type(value.get('automatic_promotions'))is int and value['automatic_promotions']==0,'Missing child authority boundary')
 status=value.get('status');refused=status in ['REFUSED','REJECT','REJECTED','rejected','GUARD_REJECTED','guard-rejected']
 need(result.returncode==0 or result.returncode==2 and refused,'Unexpected child failure')
 if not refused:need(status=='PASS'and value.get('schema')==row['child_output_schema'],'Unknown child status or output schema')
 out=dict(schema='Theory428CheckedServiceResponse-v1',status='guard-rejected'if refused else'checked',service=ident,child_status=status,child_returncode=result.returncode,child_output=value,stderr=result.stderr.decode(),exact_dependency_checks='before-and-after',native_composable=False,automatic_promotions=0)
 return out,2 if refused else 0
if __name__=='__main__':
 try:
  need(len(sys.argv)==3,'Exact service ID and request path required');out,code=execute(sys.argv[1],sys.argv[2])
 except(subprocess.TimeoutExpired)as e:out=dict(schema='Theory428CheckedServiceResponse-v1',status='budget-stop',reason=str(e),automatic_promotions=0);code=3
 except(ValueError,KeyError,TypeError,OSError,RecursionError)as e:out=dict(schema='Theory428CheckedServiceResponse-v1',status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,ensure_ascii=False));raise SystemExit(code)
'''

def prepare(version):
 s=Store();specs={};draft=[];prefix=OWN+f'service-inputs-v{version}/'
 def add(ident,child,positive,changed,env,deps,evidence,cap,guards,source_ref,output_schema=None,request_kind=None):
  child=norm_pin(child);deps=unique([norm_pin(p)for p in deps]);positive=norm_pin(positive);changed=norm_pin(changed);evidence=unique([norm_pin(p)for p in evidence]);need(ident not in specs,'Duplicate service')
  for p in [child,positive,changed,*deps,*evidence]:s.observe(p)
  specs[ident]=dict(child=child,environment=env,dependencies=deps,max_input_bytes=cap,timeout_seconds=240,request_schema=s.checked(positive).get('schema'),child_output_schema=output_schema,request_kind=request_kind)
  draft.append(dict(id=ident,name='Theory428 '+ident,capability='checked-instance',input_schema=s.checked(positive).get('schema'),output_schema='Theory428CheckedServiceResponse-v1',positive=positive,changed=changed,environment='python',dependencies=[],evidence=evidence,guards=guards+['Exact child receiver, parameter bounds and retained residuals govern this check. Shared/source/consumer propagation earns no new mathematical credit.','Strict JSON and dependency checks run before and after the child; this is not an atomic snapshot or A-B-A mutation-history guarantee.'],max_input_bytes=cap,timeout_seconds=260,native_source_port=False,native_composable=False,root_adjudicated=False,automatic_promotions=0,exact_candidate_contract=source_ref))
 for role in ['root','analytic']:
  p=pin(D+role+'/candidate-contracts-v1.json')
  for i,row in enumerate(s.checked(p)['contracts']):
   r=norm(row);child=r['code'];deps=[];cap=32768
   if role=='analytic':
    deps=[pin(D+'analytic/service_common_v1.py')];env='sage'
    name=Path(child['path']).name
    for extra in {'selected_fractional_v1.py':['campaign-code/theory427/analytic/selected_normalizer_v1.py'],'noncentral_entropy_v1.py':['campaign-code/theory416/analytic/quantum_haar_v1.py'],'cable_cone_v1.py':['campaign-code/theory414/analytic/cable-labels-output-v1.json']}.get(name,[]):deps.append(pin(extra))
   else:
    env='python';cap=100000
    manifests=[D+'root/c49-geometric-maps-service-pins-v1.json']
    if Path(child['path']).name=='actual_maps_v1.py':manifests.append(D+'trajectory/implementation-pins-v1.json')
    for path in manifests:
     mp=pin(path);deps += [mp]+s.checked(mp)['dependencies']
   add(r['id'],child,r['request'],r['changed_request'],env,deps,[p,r['validation'],r['positive_output'],r['changed_output']],cap,r.get('guards',[]),ref(p,'/contracts/'+str(i)),output_schema=s.checked(r['positive_output']).get('schema'))
 p=pin(D+'integral-history/public-service-checks-v1.json');calls=s.checked(p)['calls'];bykey={(r['service'],r['case']):r for r in calls}
 integral={
  'affine':('t428-affine-q8-full84-checked-v1','affine_q8_service_v1.py','python',['service-pins-v1.json','affine-q8-full-output-v1.json'],10000),
  'choice':('t428-moving-profile-checked-v1','moving_profile_service_v1.py','python',['service-pins-v1.json','moving-profile-output-v1.json'],10000),
  'cable':('t428-energy-adapted-cable-checked-v1','cable_energy_service_v1.py','sage',['service-pins-v1.json','cable_energy_v1.py','cable-energy-output-v1.json'],10000),
  'metric':('t428-metric-principal-minor-checked-v1','metric_minor_v1.py','sage',['work2-two-parameter-output-v1.json'],4096)}
 for key,(ident,script,env,paths,cap)in integral.items():
  deps=[pin(D+'integral-history/'+x)for x in paths]
  if key=='metric':deps.append(pin('campaign-code/theory427/integral-history/original-q8-map-output-v1.json'))
  add(ident,pin(D+'integral-history/'+script),bykey[(key,'valid')]['request'],bykey[(key,'changed')]['request'],env,deps,[p],cap,['The actual original receiver and supplied claim are mandatory; no original arithmetic action, metric identification, state or native composition is inferred.'],ref(p,'/calls/'+str(calls.index(bykey[(key,'valid')]))))
 p=pin(D+'geometry/service-proposals-v1.json');checks=pin(D+'root/geometry-service-checks-v2.json');manifest=pin(D+'root/geometry-service-dependencies-v2.json')
 for i,row in enumerate(s.checked(p)['services']):
  r=norm(row);add(r['id'],pin(D+'root/geometry_service_v2.py'),r['positive_request'],r['changed_request'],'sage',[manifest]+s.checked(manifest)['dependencies'],[p,checks],100000,['The strict v2 adapter qualifies immutable v1: raw duplicate/nonfinite rejection and dependency validation are v2 claims.','The octic rank12 is the marked flat subspace remaining Hodge along the entire specified germ in the retained36; it is not the Hodge dimension at every individual fibre.'],ref(p,'/services/'+str(i)),request_kind=r['request_kind'])
 need(len(draft)==14,'Expected14 proposed checked services')
 spec=write_owned(prefix+'service-specifications.json',dict(schema='Theory428ServiceSpecifications-v1',services=specs,automatic_promotions=0));wrapper=write_owned(prefix+'checked_services_v1.py',WRAPPER.replace('__SPEC_DIGEST__',spec['sha256']).encode(),True)
 for r in draft:
  row=specs[r['id']];r.update(implementation=wrapper,arguments=[r['id'],'{input}'],dependencies=unique([spec,row['child'],*row['dependencies']]))
 contracts=write_owned(prefix+'candidate-service-contracts.json',dict(schema='Theory428CandidateServiceContracts-v1',services=draft,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0))
 report=write_owned(prefix+'service-normalization-report.json',dict(schema='Theory428ServiceNormalization-v1',contracts=contracts,specifications=spec,implementation=wrapper,preparation_implementation=pin(OWN+Path(__file__).name),counts=dict(root=2,analytic=6,integral_history=4,geometry=2,total=14),inputs=list(s.pins.values()),geometry_v1_preserved=True,root_admission_and_actual_public_execution_required=True,automatic_promotions=0))
 s.finish();return report

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
