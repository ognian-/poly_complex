"""Exact detached public CLI and copy-only reviewed dependency refusal."""
from support_v1 import *
import tempfile,shutil
rows=read('candidate-service-contract-proposals-v1.json')['services'];families=read('frozen-runtime-suite-v1.json')['families'];cases=[];mut=[]
for family,row in zip(families,rows):
 for kind in('duplicate','nonfinite','unknown-key','missing-key','deep','oversize'):
  p=D/('service-inputs/'+family+'-'+kind+'-audit.json')
  cmd=[sys.executable,'-B','apoly/checked_source_service_qualified.py','--config',str(D/'fixture-search-config-v1.json'),'execute',row['id'],'--input',str(p)]
  cp=subprocess.run(cmd,cwd=R,capture_output=True,timeout=60);need(cp.returncode==2,'Detached public CLI malformed refusal '+family+kind)
  stdout=rawsave('standalone/'+family+'-'+kind+'-stdout.txt',cp.stdout);stderr=rawsave('standalone/'+family+'-'+kind+'-stderr.txt',cp.stderr)
  cases.append(dict(family=family,case=kind,command=cmd,exit_code=cp.returncode,stdout=stdout,stderr=stderr,passed=True))
 with tempfile.TemporaryDirectory(prefix='t407-reviewed-copy-')as td:
  copied=Path(td)
  for ref in[row['implementation'],*row['dependencies']]:
   dest=copied/ref['path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/ref['path'],dest)
  selected=next(x for x in row['dependencies']if x['path'].endswith('.py'))if any(x['path'].endswith('.py')for x in row['dependencies'])else row['dependencies'][0]
  dest=copied/selected['path'];dest.write_bytes(dest.read_bytes()+b'\n ')
  cmd=[sys.executable,'-B',str(copied/row['implementation']['path']),'--input',str(R/row['positive_example']['path'])]
  cp=subprocess.run(cmd,cwd=copied,capture_output=True,timeout=60)
  value=json.loads(cp.stdout);need(cp.returncode==2 and value.get('status')in('rejected','GUARD_REJECTED'),'Reviewed entrypoint dependency guard '+family)
  mut.append(dict(family=family,changed_dependency=selected,exit_code=cp.returncode,output=value,passed=True))
save('standalone-runtime-audit-v1.json',dict(schema='Theory407StandaloneRuntimeAudit-v1',status='PASS',automatic_promotions=0,malformed_case_count=len(cases),dependency_mutation_count=len(mut),actual_public_dispatcher_with_detached_config=True,public_admission=False,cases=cases,dependency_mutations=mut,live_mutations=0))
print('PASS24 malformed detached CLI cases and4 direct copied dependency refusals')
