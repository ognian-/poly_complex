"""Direct public-adapter malformed-input and copied-code tampering checks."""
from support_v1 import *
import copy,tempfile,shutil

contracts=read('candidate-service-contract-proposals-v1.json')['services'];families=read('frozen-runtime-suite-v1.json')['families'];cases=[]
for family,row in zip(families,contracts):
 q=json.loads(core.read_pin(row['positive_example']));raw=core.canonical(q)
 altered=dict(q,unexpected=1);missing=dict(q);missing.pop(next(k for k in q if k!='schema'))
 tests={'duplicate':b'{"schema":"Wrong",'+raw[1:],'nonfinite-extra':raw[:-1]+b',"unexpected":NaN}','unknown-key':core.canonical(altered),'missing-key':core.canonical(missing),'deep':b'['*1500+b'0'+b']'*1500,'oversize':b' '*(row['max_input_bytes']+1)+raw}
 for kind,body in tests.items():
  inp=rawsave('standalone-inputs/'+family+'-'+kind+'.json',body)
  result=subprocess.run([sys.executable,'-B',row['implementation']['path'],'--family',family,'--input',inp['path']],cwd=R,capture_output=True,text=True)
  value=json.loads(result.stdout);need(result.returncode==2 and value['status']=='rejected','Direct strict guard failed '+family+kind)
  cases.append(dict(family=family,case=kind,input=inp,exit_code=result.returncode,result=value,passed=True))
mutations=[]
with tempfile.TemporaryDirectory(prefix='theory406-direct-copy-')as td:
 copied=Path(td)
 for family,row in zip(families,contracts):
  for ref in[row['implementation'],*row['dependencies']]:
   dest=copied/ref['path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/ref['path'],dest)
  ref=row['dependencies'][0];dest=copied/ref['path'];raw=dest.read_bytes();dest.write_bytes(raw+b' ')
  request=copied/'input.json';request.write_bytes(core.read_pin(row['positive_example']))
  result=subprocess.run([sys.executable,'-B',row['implementation']['path'],'--family',family,'--input',str(request)],cwd=copied,capture_output=True,text=True)
  value=json.loads(result.stdout);need(result.returncode==3 and value['status']=='execution-error'and'Changed pinned dependency'in value['reason'],'Adapter dependency changed silently')
  mutations.append(dict(family=family,path=ref['path'],exit_code=3,result=value,passed=True));dest.write_bytes(raw)
save('standalone-runtime-audit-v1.json',dict(schema='Theory406StandaloneRuntimeAudit-v1',status='PASS',automatic_promotions=0,malformed_cases=cases,malformed_case_count=len(cases),copied_producer_mutations=mutations,dependency_mutation_count=len(mutations),live_mutations=0,source_execution_credit=0,scope='Direct adapter CLI tests complement qualified-dispatch parser and copied pin-loader tests. Changed producer bytes fail before import.'))
print('PASS24direct malformed guards and4copied producer refusal cases')
