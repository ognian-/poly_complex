from pathlib import Path
from hashlib import sha256
import json,subprocess
D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
cs=json.loads((D/'candidate-service-contract-proposals-v1.json').read_text())['services'];rows=[]
for s,unavailable in zip(cs,['AtomicDigitalClockRequest-v1','NativeSignedM7ConstructionAST-v1','InfiniteCommonRandomTapeRequest-v1','GlobalMarkedNS18MonodromyRequest-v1']):
 z=json.loads((R/s['positive']['path']).read_text());z['schema']=unavailable;rp=D/'requests'/(s['family']+'-changed-target-sort-v1.json');rp.write_text(json.dumps(z,sort_keys=True)+'\n');cmd=['python3','-B',s['implementation']['path'],'--input',str(rp)];p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=20);out=json.loads(p.stdout);assert p.returncode==2 and out['status']=='GUARD_REJECTED'and out['automatic_promotions']==0
 rows.append(dict(family=s['family'],unavailable_receiver=unavailable,input=pin(rp),command=cmd,exit_code=p.returncode,output=out,absence_scope='Supplied exact contract rejects this supplied type; no global impossibility or producer absence inferred.'))
(D/'typed-receiver-controls-v1.json').write_text(json.dumps(dict(schema='Theory413TypedReceiverControls-v1',status='PASS',automatic_promotions=0,rows=rows,source_execution_credit=0),indent=2,sort_keys=True)+'\n')
