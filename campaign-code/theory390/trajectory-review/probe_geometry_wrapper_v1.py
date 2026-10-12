"""Frozen strict-envelope probes of the new geometry transport wrapper."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,copy,subprocess,os
from freeze_cases_v1 import pin,read,freeze
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
WRAPPER='campaign-code/theory390/root/geometry_public_service_v1.py'

def prepare():
 rows=[]
 for family,file in [('primitive','primitive-public-input-v1.json'),('k3','k3-public-input-v1.json')]:
  p=read('campaign-code/theory390/root/experiments/'+file)
  def add(label,z,accept=False,raw=None):
   name=family+'-'+label;data=raw if raw is not None else json.dumps(z,sort_keys=True)
   path=D/(name+'-wrapper-input-v1.json');b=(data+'\n').encode()
   if path.exists():assert path.read_bytes()==b
   else:path.write_bytes(b)
   rows.append(dict(id=name,family=family,input=pin(path),expected_status='checked'if accept else 'guard-rejected',expected_returncode=0 if accept else 2))
  add('positive',p,True)
  c=dict(p,n=11,q=2,a=3,primitive_factors=[11])if family=='primitive'else dict(p,polarization_type=[2,2,3])
  add('changed',c,True);add('unknown-field',dict(c,inferred_native=True));add('schema',dict(c,schema='source-proximity-is-not-a-schema'))
  add('bool',dict(c,n=True)if family=='primitive'else dict(c,polarization_type=[True,2]))
  add('duplicate',None,raw=json.dumps(c)[:-1]+', "schema": '+json.dumps(c['schema'])+'}')
  add('finite-budget',dict(c,n=129,primitive_factors=[129])if family=='primitive'else dict(c,polarization_type=[1]*513))
  add('literal-guard',dict(c,q=1)if family=='primitive'else dict(c,claim_full_p=True))
 return freeze('geometry-wrapper-cases-v1.json',dict(schema='Theory390GeometryWrapperCases-v1',question='Does the new strict standalone transport preserve changed arithmetic and reject unknown, bool, duplicate, schema and finite-budget near matches?',freeze_before_execution=True,pins=[pin(WRAPPER),pin('campaign-code/theory390/geometry/primitive_orbit_service_v1.py'),pin('campaign-code/theory390/geometry/k3_extension_service_v1.py'),pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')],cases=rows,public_registry_admission=False,automatic_promotions=0))

def main():
 prepare();f=read(D/'geometry-wrapper-cases-v1.json')
 def run(c):
  env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
  command=['./campaign-code/theory361/run-python.sh',WRAPPER,'--input',c['input']['path']]
  p=subprocess.run(command,cwd=R,text=True,capture_output=True,timeout=60,env=env)
  out=json.loads(p.stdout)
  receipt=dict(schema='Theory390GeometryWrapperProbe-v1',case=c['id'],command=command,input=c['input'],output=out,stderr=p.stderr,returncode=p.returncode,checker_calls=1,automatic_promotions=0)
  target=freeze(c['id']+'-wrapper-output-v1.json',receipt)
  assert p.returncode==c['expected_returncode']and out['status']==c['expected_status'],c['id']
  assert out['automatic_promotions']==0
  if out['status']=='checked':
   assert out['native_composable']is False
   if c['family']=='primitive':assert out['schema']=='PrimitivePolarizedOrbitResult-v1'and not out['geometric_receiver_produced']
   else:assert out['schema']=='K3ActualExtensionResult-v1'and not out['numeric_Cech_extension_produced']and not out['source_full_p_object_produced']
  return dict(case=c['id'],status=out['status'],returncode=p.returncode,receipt=target)
 with ThreadPoolExecutor(max_workers=4)as pool:results=list(pool.map(run,f['cases']))
 for p in f['pins']:assert pin(p['path'])==p
 freeze('geometry-wrapper-validation-v1.json',dict(schema='Theory390GeometryWrapperValidation-v1',status='PASS',cases=pin(D/'geometry-wrapper-cases-v1.json'),runner=pin(Path(__file__)),results=results,standalone_transport_only=True,public_registry_admission=False,positive_and_changed=4,hostile_guards=12,all_output_authority_boundaries_retained=True,automatic_promotions=0))
 print(json.dumps(dict(status='PASS',positive_changed=4,hostiles=12)))
if __name__=='__main__':main()
