"""Changed valid input and hostile parser calls through actual public CLI."""
from pathlib import Path
import json,subprocess,hashlib
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent;ROOT=D.parents[3];service=ROOT/'campaign-code/theory399/root/minimal_memory_service_v1.py'
base={'schema':'Theory399Work2MinimalMemoryRequest-v1','merged_clusters':[[10,11,12,13],[40,41,42]],'resolvent_parameters':[1,9]}
cases={'changed-hidden5':json.dumps(base).encode(),'bool':json.dumps({**base,'merged_clusters':[[True,2]]}).encode(),'hidden7':json.dumps({**base,'merged_clusters':[[0,1,2,3,4,5,6],[10,11]]}).encode(),'duplicate-z':json.dumps({**base,'resolvent_parameters':[2,2]}).encode(),'duplicate-key':b'{"schema":"a","schema":"b"}','deep-json':b'['*2000+b'0'+b']'*2000,'oversize':b' '*65537}
def invoke(item):
 name,raw=item;p=D/(name+'-input-v1.json');p.write_bytes(raw)
 cmd=[str(ROOT/'campaign-code/theory361/run-python.sh'),str(service),'--input',str(p)]
 result=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=60)
 (D/(name+'-stdout-v1.json')).write_text(result.stdout);(D/(name+'-stderr-v1.txt')).write_text(result.stderr)
 obj=json.loads(result.stdout)
 if name=='changed-hidden5':
  assert result.returncode==0 and obj['status']=='checked-instance'
  assert obj['hidden_dimension']==5 and obj['coarse_dimension']==76 and obj['integer_coordinate_index']=='12'
 else:assert result.returncode==2 and obj['status']=='guard-rejected' and not result.stderr
 return {'case':name,'returncode':result.returncode,'status':obj['status'],'reason':obj.get('reason'),'native_composable':obj.get('native_composable',False),'stdout_sha256':hashlib.sha256(result.stdout.encode()).hexdigest()}
with ThreadPoolExecutor(max_workers=2)as pool:receipts=list(pool.map(invoke,cases.items()))
out={'schema':'Theory399RootMemoryServicePublicReview-v1','automatic_promotions':0,'service_sha256':hashlib.sha256(service.read_bytes()).hexdigest(),'calls':receipts,'runtime_authority':'Separately callable checkedinstance candidate; publicCLI invocation, no native registry admission.','dependency_guard':'Publicdispatcher admission should retainservice, certificate implementation, sourcegraph and pinned-root-output dependencies; in-service sourcegraph SHA is validated against the rootoutput pin.','limits':'hidden<=6; vertices0..80; exact ints excludingbool; resolventpositiveintegers1..9;64KiB bounded read; RecursionError caught.'}
(D/'service-public-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS changedhidden5 service and6public parser/budgethostiles')
