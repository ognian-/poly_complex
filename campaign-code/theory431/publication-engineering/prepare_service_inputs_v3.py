"""Strict fourteen-service adapters; schemaless theta remains callable through inherited core.
Version 1 is preserved: its named input_schema prevented public theta dispatch.
The metadata name and the literal schema-field requirement are separate.
Version3 also refines every child timeout to at most280 seconds, leaving20 seconds
for the wrapper under the unchanged retained public300-second ceiling.
"""
from common_v1 import *
from campaign_config_v1 import *
from prepare_root_inputs_v2 import norm,unique
import argparse

def prepare(version):
 require_calibrated()
 s=Store();specs={};draft=[];prefix=OWN+f'service-inputs-v{version}/'
 def expand(p,seen=None):
  p=norm_pin(norm(p));seen={}if seen is None else seen
  if p['path']in seen:return list(seen.values())
  s.observe(p);seen[p['path']]=p
  if p['path'].endswith('.json'):
   body=s.checked(p)
   for sub in body.get('dependencies',body.get('pins',[]))if type(body)is dict else[]:
    if type(sub)is dict and {'name','bytes','sha256'}<=set(sub):sub=dict(path=str(Path(p['path']).parent/sub['name']),bytes=sub['bytes'],sha256=sub['sha256'])
    if type(sub)is dict and {'path','bytes','sha256'}<=set(sub):
     # Analytic children themselves check mirror bytes; keep the exact manifest.
     path=sub['path']
     if path.startswith('../')or Path(path).is_absolute()and not Path(path).is_relative_to(ROOT):continue
     expand(sub,seen)
  return list(seen.values())
 def add(ident,child,positive,changed,env,deps,evidence,cap,guards,source_ref,output_schema,request_guards=None,timeout=240,arguments=None,success_status='PASS',allowed_success_statuses=None,declared_input_schema=None):
  need(type(timeout)is int and timeout>0,'Positive declared child timeout required');source_timeout=timeout;timeout=min(timeout,280)
  child=norm_pin(norm(child));positive=norm_pin(norm(positive));changed=norm_pin(norm(changed));evidence=unique([norm_pin(norm(p))for p in evidence]);all_deps={}
  if env=='sage':deps=[*deps,pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
  for dep in deps:
   for p in expand(dep):all_deps[p['path']]=p
  deps=list(all_deps.values());need(ident not in specs,'Duplicate service')
  for p in [child,positive,changed,*deps,*evidence]:s.observe(p)
  request=s.checked(positive);changed_request=s.checked(changed);request_guards=request_guards or{}
  need(request.get('schema')==changed_request.get('schema'),'Changed request schema differs')
  need(request.get('schema')is not None or declared_input_schema is not None,'Explicit contract schema required')
  allowed_success_statuses=allowed_success_statuses or [success_status]
  need(type(allowed_success_statuses)is list and allowed_success_statuses and set(allowed_success_statuses)<=set(['PASS','REFINE','constructed']),'Reviewed success/partial statuses required')
  need(all(request.get(k)==v and changed_request.get(k)==v for k,v in request_guards.items()),'Positive/changed service operation mismatch')
  need(type(output_schema)is str and output_schema,'Exact child output schema required');arguments=arguments or ['{input}'];need(arguments.count('{input}')==1,'One frozen input argument required')
  specs[ident]=dict(child=child,environment=env,dependencies=deps,max_input_bytes=cap,timeout_seconds=timeout,request_schema=request.get('schema'),child_output_schema=output_schema,request_guards=request_guards,arguments=arguments,success_status=success_status,allowed_success_statuses=allowed_success_statuses)
  draft.append(dict(id=ident,name='Theory431 '+ident,capability='checked-instance',input_schema=request.get('schema'),input_contract_name=declared_input_schema or request['schema'],input_schema_field='absent' if request.get('schema') is None else 'literal',output_schema='Theory431CheckedServiceResponse-v1',positive=positive,changed=changed,environment='python',dependencies=[],evidence=evidence,guards=guards+['Exact child receiver, parameter bounds and retained residuals govern this check; repeated source or consumer transport earns no new mathematical credit.','Strict JSON and dependency checks run before and after the child. This is not an atomic snapshot or A-B-A mutation-history guarantee.'],max_input_bytes=cap,timeout_seconds=timeout+20,native_source_port=False,native_composable=False,root_adjudicated=False,automatic_promotions=0,exact_candidate_contract=source_ref,execution_budget_refinement=dict(source_declared_child_seconds=source_timeout,wrapper_child_seconds=timeout,public_outer_seconds=timeout+20,source_ceiling_shortened=timeout<source_timeout,timeout_means='Bounded budget stop, not a mathematical obstruction')))
 p=pin(D+'root/candidate-contracts-v1.json')
 for i,row in enumerate(s.checked(p)['contracts']):
  r=norm(row);add(r['id'],r['implementation'],r['positive'],r['changed'],r['environment'],r['dependencies'],r['evidence']+[p],r['max_input_bytes'],r['guards'],ref(p,'/contracts/'+str(i)),r['output_schema'],dict(receiver=r['receiver']),r['timeout_seconds'],r['arguments'],allowed_success_statuses=r['allowed_success_statuses'])
 p=pin(D+'analytic/candidate-contracts-v2.json')
 for i,row in enumerate(s.checked(p)['contracts']):
  r=norm(row);deps=[r['runtime_inputs'],pin(D+'analytic/service_common_v1.py')]
  add(r['id'],r['code'],r['request'],r['changed_request'],'sage',deps,[p,r['validation'],r['positive_output'],r['changed_output']],32768,[r['guard']],ref(p,'/contracts/'+str(i)),s.checked(r['positive_output'])['schema'])
 p=pin(D+'integral-history/candidate-contracts-v1.json')
 for i,row in enumerate(s.checked(p)['contracts']):
  r=norm(row);add(r['id'],r['implementation'],r['positive'],r['changed'],'python',[r['dependency_manifest']],r['evidence']+[p],r['max_input_bytes'],r['guards'],ref(p,'/contracts/'+str(i)),r['output_schema'],dict(operation=r['operation'],receiver=r['receiver']),r['timeout_seconds'])
 p=pin(D+'geometry/service-proposals-v1.json')
 for i,row in enumerate(s.checked(p)['services']):
  r=norm(row);manifest=r['dependency_manifest'];rawdeps=s.checked(manifest)
  deps=[manifest]
  for path,digest in rawdeps.items():
   dep=pin(path);need(dep['sha256']==digest,'Geometry dependency digest changed');deps.append(dep)
  add(r['id'],r['script'],r['positive_request'],r['changed_request'],'sage',deps,[p,r['validation']],4096,[r['guard']],ref(p,'/services/'+str(i)),r['output_schema'],dict(receiver=r['input_schema']['receiver_const']),120,['{input}'],declared_input_schema='Theory431CanonicalThetaProductRequest-v1')
 need(len(draft)==EXPECTED_NEW_SERVICES,'Expected fourteen exact services')
 need(all(type(r['timeout_seconds'])is int and 1<=r['timeout_seconds']<=300 for r in draft),'Retained public loader timeout ceiling')
 need(all(type(r['timeout_seconds'])is int and 1<=r['timeout_seconds']<=280 for r in specs.values()),'Child timeout leaves wrapper allowance')
 spec=write_owned(prefix+'service-specifications.json',dict(schema='Theory431ServiceSpecifications-v1',services=specs,external_source_boundary='Analytic children validate pinned read-only mirror source dependencies before/after; wrapper freezes the manifest and every repository dependency.',automatic_promotions=0))
 wrapper=write_owned(prefix+'checked_services_v1.py',WRAPPER.replace('__SPEC_DIGEST__',spec['sha256']).encode(),True)
 for r in draft:
  row=specs[r['id']];r.update(implementation=wrapper,arguments=[r['id'],'{input}'],dependencies=unique([spec,row['child'],*row['dependencies']]))
 contracts=write_owned(prefix+'candidate-service-contracts.json',dict(schema='Theory431CandidateServiceContracts-v1',services=draft,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0))
 report=write_owned(prefix+'service-normalization-report.json',dict(schema='Theory431ServiceNormalization-v1',contracts=contracts,specifications=spec,implementation=wrapper,preparation_implementation=pin(OWN+Path(__file__).name),counts=dict(root=2,analytic=9,integral_history=2,geometry=1,total=14),inputs=list(s.pins.values()),root_admission_and_actual_public_execution_required=True,automatic_promotions=0));s.finish();return report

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
 raw=Path(path).read_bytes();need(len(raw)<=131072,'Input byte budget');q=strict(raw);need(type(q)is dict,'Object request required')
 body=SPEC.read_bytes();need(sha256(body).hexdigest()==SPEC_DIGEST,'Changed service specification');spec=strict(body)
 need(ident in spec['services'],'Unknown exact service');row=spec['services'][ident]
 need(len(raw)<=row['max_input_bytes'],'Exact service byte budget')
 need(q.get('schema')==row['request_schema'],'Exact service request schema')
 if row['request_schema']is None:need('schema'not in q,'Native schemaless request must omit schema field')
 for key,value in row['request_guards'].items():need(q.get(key)==value,'Exact service '+key+' required')
 deps=[row['child'],*row['dependencies']]
 for p in deps:verify(p)
 with tempfile.TemporaryDirectory(prefix='t431-checked-')as d:
  frozen=Path(d)/'input.json';frozen.write_bytes(raw)
  prefix=['bash','campaign-code/theory361/run-python.sh']if row['environment']=='sage'else[sys.executable,'-B']
  args=[str(frozen)if a=='{input}'else a for a in row['arguments']]
  result=subprocess.run([*prefix,row['child']['path'],*args],cwd=ROOT,capture_output=True,timeout=row['timeout_seconds'])
  need(frozen.read_bytes()==raw,'Frozen caller input changed')
 need(SPEC.read_bytes()==body,'Specification changed during call')
 for p in deps:verify(p)
 value=strict(result.stdout);need(type(value)is dict and type(value.get('automatic_promotions'))is int and value['automatic_promotions']==0,'Missing child authority boundary')
 status=value.get('status');refused=status in ['REFUSED','REJECT','REJECTED','rejected','refused','GUARD_REJECTED','guard-rejected']
 need(result.returncode==0 or result.returncode==2 and refused,'Unexpected child failure')
 if not refused:need(status in row['allowed_success_statuses']and value.get('schema')==row['child_output_schema'],'Unknown child status or output schema')
 out=dict(schema='Theory431CheckedServiceResponse-v1',status='guard-rejected'if refused else'checked',service=ident,child_status=status,child_returncode=result.returncode,child_output=value,stderr=result.stderr.decode(),exact_dependency_checks='before-and-after',native_composable=False,automatic_promotions=0)
 return out,2 if refused else 0
if __name__=='__main__':
 try:
  need(len(sys.argv)==3,'Exact service ID and request path required');out,code=execute(sys.argv[1],sys.argv[2])
 except(subprocess.TimeoutExpired)as e:out=dict(schema='Theory431CheckedServiceResponse-v1',status='budget-stop',reason=str(e),automatic_promotions=0);code=3
 except(ValueError,KeyError,TypeError,OSError,RecursionError)as e:out=dict(schema='Theory431CheckedServiceResponse-v1',status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,ensure_ascii=False));raise SystemExit(code)
'''
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
