"""Execute exact pure434 wrappers before root admission. No registry is installed."""
from common_v1 import *
import subprocess,sys,time
P=OWN+'service-inputs-v1/'
def run():
 s=Store();contracts=s.read(P+'candidate-service-contracts.json');before={str(p):pin(str(p))for p in Path(D+'root/service-validation').glob('*-output.json')};rows=[]
 for contract in contracts['services']:
  for label in ['positive','changed']:
   inp=contract[label]['path'];command=[sys.executable,'-B',contract['implementation']['path'],contract['id'],inp];t=time.monotonic();r=subprocess.run(command,cwd=ROOT,capture_output=True,timeout=contract['timeout_seconds']);out=parse(r.stdout)
   need(r.returncode==0 and out['schema']==contract['output_schema']and out['status']=='checked','Pure wrapper positive/changed failed: '+contract['id'])
   output=write_owned(P+'wrapper-validation/'+contract['id']+'-'+label+'.json',out);rows.append(dict(service=contract['id'],case=label,status='PASS',output=output,elapsed_seconds=round(time.monotonic()-t,3)))
  for label in ['boolean','extra','wrongreceiver','duplicate','nonfinite']:
   stem=Path(contract['positive']['path']).name.replace('-positive-request.json','');inp=D+'root/service-validation/'+stem+'-'+label+'-request.json'
   if not(ROOT/inp).exists():continue
   r=subprocess.run([sys.executable,'-B',contract['implementation']['path'],contract['id'],inp],cwd=ROOT,capture_output=True,timeout=contract['timeout_seconds']);out=parse(r.stdout);need(r.returncode==2 and out['status']=='guard-rejected','Hostile wrapper accepted '+inp)
   output=write_owned(P+'wrapper-validation/'+contract['id']+'-'+label+'.json',out);rows.append(dict(service=contract['id'],case=label,status='PASS',output=output))
 for name,p in before.items():need(pin(name)==p,'Frozen root service output changed')
 s.finish();return write_owned(P+'wrapper-validation-v1.json',dict(schema='Theory434PureWrapperValidation-v1',status='PASS',rows=rows,calls=len(rows),frozen_root_outputs_preserved=len(before),contracts=pin(P+'candidate-service-contracts.json'),installed_public_dispatch_validation_required=True,root_adjudicated=False,automatic_promotions=0))
if __name__=='__main__':print(json.dumps(run(),indent=2))
