"""Advisory candidate execution through real transport; public admission is untouched."""
from common_v1 import *
import sys,subprocess,copy,os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
regpath='campaign-code/theory392/root/proposed-service-registry-v3.json';reg=read(regpath);old=read(reg['previous_registry']['path']);rows=reg['services'][182:]
assert reg['services'][:182]==old['services'] and len(rows)==4
assert reg['receiver_qualifications']==old['receiver_qualifications'] and reg['required_qualification_service_ids']==old['required_qualification_service_ids']
current_config=T/'search-current-frozen-v1.json';public_rows,config,spec,quals=qualified.load(current_config);assert len(public_rows)==182 and all(r['id']not in {p['id']for p in public_rows}for r in rows)
candidate_cfg=read(str(current_config.relative_to(R)));candidate_cfg['checked_source_services']['manifest']=pin(regpath);freeze('unadmitted-candidate-config-v1.json',candidate_cfg)
try:qualified.load(D/'unadmitted-candidate-config-v1.json');raise AssertionError('candidate unexpectedly admitted')
except ValueError as e:admission_rejection=str(e)
assert 'Explicit root V2' in admission_rejection
for row in rows:
 for ref in [row['implementation'],*row['dependencies'],*row['evidence'],row['positive_example'],row['changed_example'],row['hostile_example']]:verify(ref)
 assert row['capability']=='checked-instance' and row['native_source_port']is False and row['native_composable']is False and row['automatic_promotions']==0
 if row['environment']=='sage':assert {'campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh'}<={x['path']for x in row['dependencies']}
results=[];rawguards=[];deps=[]
for row in rows:
 command=['./campaign-code/theory361/run-python.sh']if row['environment']=='sage'else['/usr/bin/python3']
 process=subprocess.run(command+['campaign-code/theory392/review-runtime/dependency_probe_v1.py',row['id']],cwd=R,capture_output=True,text=True,timeout=150)
 assert process.returncode==0,(row['id'],process.stderr);out=json.loads(process.stdout);deps.append(out)
 print('DEPENDENCY',row['id'],out['status'],out['missing_dependency_paths'],flush=True)
 for case in read('campaign-code/theory392/review-runtime/prospective-services-v1.json')['cases']:
  if case['service']!=row['id']:continue
  raw=canonical(case['input']);assert len(raw)<=row['max_input_bytes'];inp=qualified.strict_input(raw)
  result,code=core.execute(row,inp);result=qualified.qualify_result(result,None)
  assert result['status']==case['expected'],(row['id'],case['id'],result)
  assert result['automatic_promotions']==0 and result['atlas_mutated']is False and result['native_source_port']is False
  output=zipped(row['id']+'-'+case['id']+'-output-v1.json.gz',dict(scope='advisory-candidate-core-transport; not public admission',candidate_registry=pin(regpath),input=case['input'],result=result,returncode=code))
  results.append(dict(service=row['id'],case=case['id'],status=result['status'],checker_calls=1,output=output))
  print('TRANSPORT',row['id'],case['id'],result['status'],flush=True)
 bads=[('duplicate-key','{"schema":"'+row['input_schema']+'","schema":"'+row['input_schema']+'"}'),('nonfinite','{"schema":"'+row['input_schema']+'","value":NaN}'),('byte-budget',' '*4001)]
 for name,raw in bads:
  try:
   if len(raw.encode())>row['max_input_bytes']:raise ValueError('Input byte budget')
   qualified.strict_input(raw);raise AssertionError('strict guard failed')
  except ValueError as e:rawguards.append(dict(service=row['id'],case=name,status='rejected',reason=str(e),checker_calls=0,guard_owner='actual qualified.strict_input and dispatcher byte limit'))
 # Wrong schemas are rejected by actual core before any child.
 try:core.execute(row,dict(schema='WrongReceiver'));raise AssertionError('wrong schema accepted')
 except ValueError as e:rawguards.append(dict(service=row['id'],case='wrong-schema',status='rejected',reason=str(e),checker_calls=0,guard_owner='actual core.execute'))
for row in rows:
 for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:verify(ref)
freeze('dependency-review-v1.json',dict(schema='Theory392FreshCandidateDependencyReview-v1',status='PASS'if all(d['status']=='PASS'for d in deps)else'GAP',candidate_registry=pin(regpath),observations=deps,launcher_chain=['campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh','externally installed Sage10.9/glibc runtime'],old_versions_preserved=True,automatic_promotions=0))
freeze('service-audit-v1.json',dict(schema='Theory392FreshCandidateRuntimeReview-v1',status='PASS'if all(d['status']=='PASS'for d in deps)else'GAP',candidate_registry=pin(regpath),inherited_prefix_exact=True,inherited_services=182,new_services=4,total_services=186,retained_current_qualifications=len(quals),public_candidates_absent=True,public_candidate_admission_rejection=admission_rejection,public_final_validation='root postpublication duty; this is actual core transport only',actual_changed_and_hostile_transports=results,strict_byte_and_schema_guards=rawguards,dependency_review=pin(D/'dependency-review-v1.json'),new_native_rules=0,new_native_interfaces=0,automatic_promotions=0,root_adjudicated=False))
print(json.dumps(dict(status='PASS'if all(d['status']=='PASS'for d in deps)else'GAP',transports=len(results),raw_guards=len(rawguards),dependencies=[d['missing_dependency_paths']for d in deps])))
