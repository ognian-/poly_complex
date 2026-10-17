"""Candidate fourteen-service strict adapter; explicit root registry admission remains separate."""
from common_v1 import *
from campaign_config_v1 import *
from prepare_root_inputs_v2 import norm,unique
import argparse

def prepare(version):
 s=Store();specs={};draft=[];prefix=OWN+f'service-inputs-v{version}/'
 def expand(p,seen=None):
  p=norm_pin(norm(p));seen={}if seen is None else seen
  if p['path']in seen:return list(seen.values())
  s.observe(p);seen[p['path']]=p
  if p['path'].endswith('.json'):
   body=s.checked(p)
   for sub in body.get('dependencies',body.get('pins',[]))if type(body)is dict else[]:
    if type(sub)is dict and {'name','bytes','sha256'}<=set(sub):
     sub=dict(path=str(Path(p['path']).parent/sub['name']),bytes=sub['bytes'],sha256=sub['sha256'])
    if type(sub)is dict and {'path','bytes','sha256'}<=set(sub)and not sub['path'].startswith('../'):expand(sub,seen)
  return list(seen.values())
 def add(ident,child,positive,changed,env,deps,evidence,cap,guards,source_ref,output_schema,request_guards=None,timeout=240):
  child=norm_pin(norm(child));positive=norm_pin(norm(positive));changed=norm_pin(norm(changed));evidence=unique([norm_pin(norm(p))for p in evidence]);all_deps={}
  if env=='sage':deps=[*deps,pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
  for dep in deps:
   for p in expand(dep):all_deps[p['path']]=p
  deps=list(all_deps.values());need(ident not in specs,'Duplicate service')
  for p in [child,positive,changed,*deps,*evidence]:s.observe(p)
  request=s.checked(positive);changed_request=s.checked(changed);need(request.get('schema')is not None,'Explicit schema required')
  request_guards=request_guards or{}
  need(all(request.get(k)==v and changed_request.get(k)==v for k,v in request_guards.items()),'Positive/changed service operation mismatch')
  need(type(output_schema)is str and output_schema,'Exact child output schema required')
  specs[ident]=dict(child=child,environment=env,dependencies=deps,max_input_bytes=cap,timeout_seconds=timeout,request_schema=request['schema'],child_output_schema=output_schema,request_guards=request_guards)
  draft.append(dict(id=ident,name='Theory429 '+ident,capability='checked-instance',input_schema=request['schema'],output_schema='Theory429CheckedServiceResponse-v1',positive=positive,changed=changed,environment='python',dependencies=[],evidence=evidence,guards=guards+['Exact child receiver, parameter bounds and retained residuals govern this check; repeated source or consumer transport earns no new mathematical credit.','Strict JSON and dependency checks run before and after the child. This is not an atomic snapshot or A-B-A mutation-history guarantee.'],max_input_bytes=cap,timeout_seconds=timeout+20,native_source_port=False,native_composable=False,root_adjudicated=False,automatic_promotions=0,exact_candidate_contract=source_ref))
 p=pin(D+'root/candidate-contracts-v2.json')
 for i,row in enumerate(s.checked(p)['contracts']):
  r=norm(row);schema='Theory429PlanePipelineOutput-v1'if 'pipeline'in r['id']else'Theory429OcticActionsOutput-v1'
  add(r['id'],r['implementation'],r['positive'],r['changed'],'python',[r['dependency_manifest']],r['evidence']+[p],32768,r['guards'],ref(p,'/contracts/'+str(i)),schema)
 p=pin(D+'analytic/candidate-contracts-v1.json')
 for i,row in enumerate(s.checked(p)['contracts']):
  r=norm(row);v=2 if r['id']=='t429-bits-checked-v1'else 1
  deps=[pin(D+f'analytic/runtime-inputs-v{v}.json'),pin(D+f'analytic/service_common_v{v}.py')]
  guards=[r['guard']]
  if r['id']=='t429-pd-checked-v1':guards.append('ordinary_dlog_zero denotes the length-one Kähler differential only. It does not assert vanishing of higher ordinary de Rham-Witt classes.')
  if r['id']=='t429-entropy-checked-v1':guards.append('PF versus Hilbert entropy trace normalization remains distinct; use the root entropy-trace-convention qualification.')
  add(r['id'],r['code'],r['request'],r['changed_request'],'sage',deps,[p,r['validation'],r['positive_output'],r['changed_output']],32768,guards,ref(p,'/contracts/'+str(i)),s.checked(r['positive_output'])['schema'])
 p=pin(D+'integral-history/candidate-contracts-v1.json')
 for i,row in enumerate(s.checked(p)['contracts']):
  r=norm(row);add(r['id'],r['implementation'],r['positive'],r['changed'],'sage',[r['dependency_manifest'],r['launcher']],r['evidence']+[p],r['max_input_bytes'],r['guards'],ref(p,'/contracts/'+str(i)),r['output_schema'],dict(operation=r['operation'],receiver=r['receiver']),r['timeout_seconds'])
 p=pin(D+'geometry/service-proposals-v1.json')
 for i,row in enumerate(s.checked(p)['services']):
  r=norm(row);add(r['id'],r['script'],r['positive_request'],r['changed_request'],'python',[r['dependencies'],*r['dependency_pins']],[p,pin(D+'geometry/plane-service-validation-v1.json')],r['maximum_input_bytes'],[r['guard'],r['normalization']],ref(p,'/services/'+str(i)),r['output_schema'],dict(receiver=r['receiver']),r['timeout_seconds'])
 need(len(draft)==14,'Expected fourteen exact services')
 spec=write_owned(prefix+'service-specifications.json',dict(schema='Theory429ServiceSpecifications-v1',services=specs,external_source_boundary='Analytic children validate their pinned read-only mirror source dependencies before/after; wrapper freezes the manifest and every repository dependency.',automatic_promotions=0))
 wrapper=write_owned(prefix+'checked_services_v1.py',WRAPPER.replace('__SPEC_DIGEST__',spec['sha256']).encode(),True)
 for r in draft:
  row=specs[r['id']];r.update(implementation=wrapper,arguments=[r['id'],'{input}'],dependencies=unique([spec,row['child'],*row['dependencies']]))
 contracts=write_owned(prefix+'candidate-service-contracts.json',dict(schema='Theory429CandidateServiceContracts-v1',services=draft,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0))
 report=write_owned(prefix+'service-normalization-report.json',dict(schema='Theory429ServiceNormalization-v1',contracts=contracts,specifications=spec,implementation=wrapper,preparation_implementation=pin(OWN+Path(__file__).name),counts=dict(root=2,analytic=7,integral_history=4,geometry=1,total=14),inputs=list(s.pins.values()),root_admission_and_actual_public_execution_required=True,automatic_promotions=0))
 s.finish();return report


WRAPPER='"""Exact child-call normalizer; mathematical/root authority remains separate."""\nfrom pathlib import Path\nfrom hashlib import sha256\nimport json,sys,subprocess,tempfile\nROOT=Path(__file__).resolve().parents[4]\nSPEC=Path(__file__).with_name(\'service-specifications.json\')\nSPEC_DIGEST=\'__SPEC_DIGEST__\'\ndef need(v,reason):\n if not v:raise ValueError(reason)\ndef strict(raw):\n def pairs(rows):\n  d={}\n  for k,v in rows:need(k not in d,\'Duplicate JSON key\');d[k]=v\n  return d\n return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:need(False,\'Nonfinite JSON\'))\ndef verify(p):\n target=ROOT/p[\'path\'];need(target.resolve()==target and \'..\'not in Path(p[\'path\']).parts,\'Noncanonical dependency\')\n b=target.read_bytes();need(len(b)==p[\'bytes\']and sha256(b).hexdigest()==p[\'sha256\'],\'Changed dependency: \'+p[\'path\'])\ndef execute(ident,path):\n raw=Path(path).read_bytes();need(len(raw)<=100000,\'Input byte budget\');q=strict(raw);need(type(q)is dict,\'Object request required\')\n body=SPEC.read_bytes();need(sha256(body).hexdigest()==SPEC_DIGEST,\'Changed service specification\');spec=strict(body)\n need(ident in spec[\'services\'],\'Unknown exact service\');row=spec[\'services\'][ident]\n need(len(raw)<=row[\'max_input_bytes\'],\'Exact service byte budget\')\n need(q.get(\'schema\')==row[\'request_schema\'],\'Exact service request schema\')\n for key,value in row[\'request_guards\'].items():need(q.get(key)==value,\'Exact service \'+key+\' required\')\n deps=[row[\'child\'],*row[\'dependencies\']]\n for p in deps:verify(p)\n with tempfile.TemporaryDirectory(prefix=\'t429-checked-\')as d:\n  frozen=Path(d)/\'input.json\';frozen.write_bytes(raw)\n  prefix=[\'bash\',\'campaign-code/theory361/run-python.sh\']if row[\'environment\']==\'sage\'else[sys.executable,\'-B\']\n  result=subprocess.run([*prefix,row[\'child\'][\'path\'],str(frozen)],cwd=ROOT,capture_output=True,timeout=row[\'timeout_seconds\'])\n  need(frozen.read_bytes()==raw,\'Frozen caller input changed\')\n need(SPEC.read_bytes()==body,\'Specification changed during call\')\n for p in deps:verify(p)\n value=strict(result.stdout);need(type(value)is dict and type(value.get(\'automatic_promotions\'))is int and value[\'automatic_promotions\']==0,\'Missing child authority boundary\')\n status=value.get(\'status\');refused=status in [\'REFUSED\',\'REJECT\',\'REJECTED\',\'rejected\',\'GUARD_REJECTED\',\'guard-rejected\']\n need(result.returncode==0 or result.returncode==2 and refused,\'Unexpected child failure\')\n if not refused:need(status==\'PASS\'and value.get(\'schema\')==row[\'child_output_schema\'],\'Unknown child status or output schema\')\n out=dict(schema=\'Theory429CheckedServiceResponse-v1\',status=\'guard-rejected\'if refused else\'checked\',service=ident,child_status=status,child_returncode=result.returncode,child_output=value,stderr=result.stderr.decode(),exact_dependency_checks=\'before-and-after\',native_composable=False,automatic_promotions=0)\n return out,2 if refused else 0\nif __name__==\'__main__\':\n try:\n  need(len(sys.argv)==3,\'Exact service ID and request path required\');out,code=execute(sys.argv[1],sys.argv[2])\n except(subprocess.TimeoutExpired)as e:out=dict(schema=\'Theory429CheckedServiceResponse-v1\',status=\'budget-stop\',reason=str(e),automatic_promotions=0);code=3\n except(ValueError,KeyError,TypeError,OSError,RecursionError)as e:out=dict(schema=\'Theory429CheckedServiceResponse-v1\',status=\'guard-rejected\',reason=str(e),automatic_promotions=0);code=2\n print(json.dumps(out,ensure_ascii=False));raise SystemExit(code)\n'


if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
