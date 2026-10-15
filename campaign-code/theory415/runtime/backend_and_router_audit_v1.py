from pathlib import Path
from hashlib import sha256
import json,sys,copy,subprocess,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2];sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(D))
from runtime_suite_v1 import pin,put,read
import checked_source_service as core
import checked_source_service_qualified as qualified
import current_atlas_search_415 as router
def main():
 cs=read(str((D/'candidate-service-contract-proposals-v1.json').relative_to(ROOT)));reg=read(str((D/'proposed-service-registry-v1.json').relative_to(ROOT)));cfg=read(str((D/'search-current-snapshot-v1.json').relative_to(ROOT)));old=read(cfg['checked_source_services']['manifest']['path'])
 assert reg['services'][:263]==old['services']and len(reg['services'])==270 and len({r['id']for r in reg['services']})==270
 rows=[]
 for s in cs['services']:
  for ref in[s['implementation'],*s['dependencies'],*s['evidence']]:assert core.read_pin(ref)==(ROOT/ref['path']).read_bytes()
  for kind in ['runtime_changed','hostile']+(['bounded_partial']if'bounded_partial'in s else[]):
   z=qualified.strict_input((ROOT/s[kind]['path']).read_bytes());out,code=core.execute(s,z);out=qualified.qualify_result(out,None)
   assert code==(2 if kind=='hostile'else 0);assert out['status']==('guard-rejected'if kind=='hostile'else'checked'),(s['family'],kind,out['status'])
   rows.append(dict(service=s['id'],kind=kind,response=put('responses/backend-'+s['family']+'-'+kind+'-v1.json.gz',out),exit_code=code));print(s['family'],kind,'PASS',flush=True)
 put('backend-compatibility-v1.json',dict(schema='Theory415BackendCompatibility-v1',status='PASS',automatic_promotions=0,core_backend=pin('apoly/checked_source_service.py'),qualified_backend=pin('apoly/checked_source_service_qualified.py'),inherited_count=263,new_count=7,total=270,exact_inherited_prefix=True,all_new_registry_dependency_pins_verified=True,rows=rows,public_config_mutated=False,public_admission=False,partial_qualification='Outer checked retains inner BUDGET_EXHAUSTED/NEEDS_MORE_BITS; neither is a complete result.',scope='Actual backend execute/qualification with prospective row only. Public root admission still required.'))
 doc=read(str((D/'native/candidate-admission-v1.json').relative_to(ROOT)));guards=[]
 for name,mutate in [('bool-auto',lambda x:x.update(automatic_promotions=False)),('rule-count',lambda x:x.update(rules=x['rules'][:1])),('raw-intermediate',lambda x:x.update(raw_types=x['raw_types']+['RecordedIntegerProduct415'])),('missing-component',lambda x:x.update(dependencies=[p for p in x['dependencies']if p['path']!=router.COMPONENT])),('duplicate-dependency',lambda x:x['dependencies'].append(x['dependencies'][0])),('changed-dependency',lambda x:x['dependencies'][0].update(sha256='0'*64)),('missing-contract',lambda x:x.pop('engine_contract_digest'))]:
  d=copy.deepcopy(doc);mutate(d)
  try:router.validate_admission(d,candidate=True)
  except (ValueError,KeyError)as e:guards.append(dict(case=name,rejected=True,reason=str(e)))
  else:raise AssertionError(name)
 # Actual public CLI refuses the candidate config; it has no private switch.
 cmd=['python3','-B',str(D/'current_atlas_search_415.py'),'--config',str(D/'native/candidate-public-config-v1.json'),'native','--given',str(D/'native/public-ready-given-v1.json'),'--request',str(D/'native/public-ready-request-v1.json')]
 p=subprocess.run(cmd,cwd=ROOT,capture_output=True);assert p.returncode==2 and b'Unadmitted' in p.stderr
 cli=put('native/public-candidate-rejection-v1.json',dict(command=cmd,exit_code=p.returncode,stdout=p.stdout.decode(),stderr=p.stderr.decode()))
 # Raw intermediates must also fail through the actual proposed router path.
 args=type('Args',(),dict(command='native',catalogue=False,execute=True,max_steps=2,checker_budget=2,reviewer='review',evidence='audit'))()
 given=read(str((D/'native/public-ready-given-v1.json').relative_to(ROOT)));goal=read(str((D/'native/public-ready-goal-v1.json').relative_to(ROOT)));request=read(str((D/'native/public-ready-request-v1.json').relative_to(ROOT)))
 for sort in ['RecordedIntegerProduct415','PrincipalPower60_415','Source']:
  objects=copy.deepcopy(given);objects[0]['type']=sort
  try:router.run_component(args,doc,(request,objects,goal))
  except Exception as e:
   assert 'Only two explicit raw receiver sorts' in str(e);guards.append(dict(case='router-raw-'+sort,rejected=True,reason=str(e)))
  else:raise AssertionError(sort)
 put('router-guard-audit-v1.json',dict(schema='Theory415RouterGuardAudit-v1',status='PASS',automatic_promotions=0,checks=guards,public_candidate_cli=cli,installation_pending=True))
 # Exercise the policy's exact binding function against equivalent owned
 # paths. The production constants remain frozen to installed apoly paths.
 spec=importlib.util.spec_from_file_location('policy415_private_binding_audit',D/'policy_bound_search_415.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.policy();m.QUALIFIED_ENTRYPOINT=str((D/'current_atlas_search_415.py').relative_to(ROOT));m.WRAPPER=str((D/'policy_bound_search_415.py').relative_to(ROOT))
 binding=dict(qualified_entrypoint=pin(m.QUALIFIED_ENTRYPOINT),entrypoint=m.WRAPPER,implementation=pin(m.WRAPPER),current_policy=pin('AGENTS.md'),historical_policy=pin(m.SNAPSHOT),automatic_promotions=0)
 fixture=dict(entrypoint=m.QUALIFIED_ENTRYPOINT,policy_bound_native_search=binding);fp=D/'native/private-policy-binding-v1.json';fp.write_text(json.dumps(fixture));m.configuration_binding(fp);controls=[]
 for key in ['qualified_entrypoint','implementation','current_policy','historical_policy']:
  bad=copy.deepcopy(fixture);bad['policy_bound_native_search'][key]['sha256']='0'*64;fp.write_text(json.dumps(bad))
  try:m.configuration_binding(fp)
  except ValueError:controls.append(key)
  else:raise AssertionError(key)
 fp.write_text(json.dumps(fixture,indent=2)+'\n')
 put('policy-binding-audit-v1.json',dict(schema='Theory415PolicyBindingAudit-v1',status='PASS',automatic_promotions=0,owned_path_binding_only=True,actual_installation_and_filesystem_view_pending=True,positive=pin(fp),rejected_mutations=controls,production_wrapper=pin(D/'policy_bound_search_415.py'),historical393_unchanged=pin('apoly/policy_bound_search_393.py'),historical389_unchanged=pin('apoly/current_atlas_search_389.py')))
if __name__=='__main__':main()
