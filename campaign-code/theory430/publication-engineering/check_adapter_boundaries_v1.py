"""Additional meaningful dispatcher guards after heterogeneous child adaptation."""
from common_v1 import *
import subprocess,sys
s=Store();cp=pin(OWN+'service-inputs-v1/candidate-service-contracts.json');cs=s.checked(cp)['services'];spec=s.read(OWN+'service-inputs-v1/service-specifications.json')['services'];rows=[]
geometry=[r for r in cs if r['id'].startswith('t430-octic-CM-')or r['id'].startswith('t430-theta-')]
tasks=[(geometry[0],'wrong-geometry-mode',geometry[1]['positive']), (geometry[1],'wrong-geometry-mode',geometry[0]['positive'])]
for r in [cs[0],cs[12]]:
 q=s.checked(r['positive']);q['receiver']='wrong-actual-receiver';p=write_owned(OWN+'service-boundaries-v1/'+r['id']+'-wrong-receiver.json',q);tasks.append((r,'wrong-receiver',p))
for r,case,p in tasks:
 cmd=[sys.executable,'-B',r['implementation']['path'],r['id'],p['path']];run=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=30);q=parse(run.stdout);ok=run.returncode==2 and q.get('status')=='guard-rejected';rows.append(dict(service=r['id'],case=case,request=p,response=q,returncode=run.returncode,passed=ok))
need(all(r['passed']for r in rows),'A cross-mode/receiver guard failed')
s.finish();print(json.dumps(write_owned(OWN+'service-boundaries-v1/validation.json',dict(schema='Theory430ServiceAdapterBoundaryChecks-v1',status='PASS',contracts=cp,checks=len(rows),rows=rows,actual_public_dispatcher_execution=False,automatic_promotions=0)),indent=2))
