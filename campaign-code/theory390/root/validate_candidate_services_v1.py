"""Actual dispatcher validation of new candidate contracts before admission."""
import concurrent.futures
import hashlib
import json
import os
import sys
from pathlib import Path
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
D=R/'campaign-code/theory390/root'
registry=json.loads((D/'proposed-service-registry-v1.json').read_bytes())
rows=registry['services'][registry['inherited_services']:]
def pin(path):
    p=Path(path)
    if not p.is_absolute():p=R/p
    b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def run(task):
    row,kind=task
    ref=row[kind+'_example'];data=json.loads((R/ref['path']).read_bytes())
    result,code=core.execute(row,data)
    expected=('guard-rejected',2)if kind=='hostile'else('checked',0)
    assert (result['status'],code)==expected,(row['id'],kind,result)
    out=D/'candidate-service-executions';out.mkdir(exist_ok=True)
    path=out/(row['id']+'-'+kind+'-v1.json')
    raw=(json.dumps(result,indent=2,sort_keys=True)+'\n').encode()
    if path.exists():assert path.read_bytes()==raw
    else:path.write_bytes(raw)
    return dict(service=row['id'],example=kind,input=ref,result=pin(path),status=result['status'])
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
    results=list(pool.map(run,[(r,k)for r in rows for k in ('changed','hostile')]))
out=dict(schema='Theory390CandidateServiceDispatcherValidation-v1',status='PASS',
         candidate_registry=pin(D/'proposed-service-registry-v1.json'),
         services=len(rows),actual_executions=len(results),results=results,
         public_registry_admitted=False,automatic_promotions=0)
(D/'candidate-service-validation-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',services=len(rows),executions=len(results))))
