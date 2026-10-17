"""Run real public CLI changed-input and hostile controls without editing any dependency."""
from common_v1 import *
import subprocess,sys,copy,tempfile
service=D/'checked_services_v1.py';rows=[]
def run(name,z,expected,raw=None,launcher=service):
 p=D/'requests'/name;p.write_bytes(raw if raw is not None else (json.dumps(z)+'\n').encode())
 r=subprocess.run([sys.executable,str(launcher),str(p)],capture_output=True,text=True)
 assert r.returncode==expected,(name,r.returncode,r.stdout,r.stderr)
 o=json.loads(r.stdout);assert o['status']==('PASS' if expected==0 else 'GUARD_REJECTED'),(name,o)
 dest=D/'requests'/(name+'.output.json');dest.write_text(json.dumps(o,indent=2)+'\n')
 rows.append(dict(name=name,exit_code=r.returncode,request=pin(p),response=pin(dest),claim='public CLI guard or changed instance',independent_mathematical_family=False))
 return o
for family in ['cm3','whitney','cupi','joint']:
 for case in [0,1]:
  z=read(D/f'requests/{family}-{case}.json');out=run(f'{family}-valid-{case}.json',z,0)
  if family=='joint':assert out['result']['status']=='PASS' and out['result']['pair']==read(D/'joint-machine-output-v1.json')['rows'][case]['pair']
 z=copy.deepcopy(read(D/f'requests/{family}-0.json'));z['receiver']='surrogate-receiver';run(f'{family}-wrong-receiver.json',z,2)
 z=copy.deepcopy(read(D/f'requests/{family}-0.json'));z['claim']='full-parent-complete';run(f'{family}-overclaim.json',z,2)
 z=copy.deepcopy(read(D/f'requests/{family}-0.json'))
 if family=='cm3':z['input']['homology84'][0]=True
 if family=='whitney':z['input']['local_point']=['1/2']*4
 if family=='cupi':z['input']['cochain3'][0]['labels'][0][0]=81
 if family=='joint':z['input']['left']['schema']='other-history-language'
 run(f'{family}-hostile-input.json',z,2)
base=read(D/'requests/cm3-0.json')
run('duplicate.json',None,2,b'{"schema":1,"schema":2}')
run('nonfinite.json',None,2,b'{"schema":NaN}')
run('oversize.json',None,2,b' '*32769)
run('extra-field.json',dict(base,extra=1),2)
# Isolated launcher copy beside an intentionally altered manifest. No frozen dependency is touched.
temp=D/'hostile-isolation';temp.mkdir(exist_ok=True)
(temp/'checked_services_v1.py').write_bytes(service.read_bytes());(temp/'service-pins-v1.json').write_bytes(b'{"pins":[]}\n')
run('changed-manifest.json',base,2,launcher=temp/'checked_services_v1.py')
replica=D/'hostile-dependency-root';replica_service=replica/'campaign-code/theory430/integral-history/checked_services_v1.py';replica_service.parent.mkdir(parents=True,exist_ok=True);replica_service.write_bytes(service.read_bytes());(replica_service.parent/'service-pins-v1.json').write_bytes((D/'service-pins-v1.json').read_bytes())
for item in read(D/'service-pins-v1.json')['pins']:
 p=replica/item['path'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((R/item['path']).read_bytes())
changed=replica/'campaign-code/theory430/integral-history/cm3-marked-transport-output-v1.json';changed.write_bytes(changed.read_bytes()+b' ')
run('changed-dependency.json',base,2,launcher=replica_service)
write('public-service-checks-v1.json',dict(schema='Theory430IntegralPublicServiceChecks-v1',status='PASS',rows=rows,positive_changed=8,hostile=len(rows)-8,launcher=pin(service),all_dependency_pins=pin(D/'service-pins-v1.json'),native_Source_composition=False,automatic_promotions=0))
print('PASS public CLI',len(rows),flush=True)
