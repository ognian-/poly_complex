import json,sys,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
D=R/'campaign-code/theory391/root';j=json.loads((D/'proposed-service-registry-v2.json').read_text());rows=j['services'][j['inherited_services']:]
outdir=D/'candidate-service-executions';outdir.mkdir(exist_ok=True)
def run(z):
 r,kind=z;data=json.loads((R/r[kind]['path']).read_text());ans,code=core.execute(r,data);name=r['id']+'-'+kind+'-v1.json';(outdir/name).write_text(json.dumps(ans,indent=2,sort_keys=True)+'\n');expected='guard-rejected'if kind=='hostile_example'else'checked';return dict(service=r['id'],kind=kind,status=ans['status'],expected=expected,pass_check=ans['status']==expected,evidence=str((outdir/name).relative_to(R)))
with ThreadPoolExecutor(max_workers=3)as e:results=list(e.map(run,[(r,k)for r in rows for k in ['positive_example','changed_example','hostile_example']]))
report=dict(status='PASS'if all(x['pass_check']for x in results)else'FAIL',automatic_promotions=0,checks=results,core_dispatch_actual=True,root_admission=False)
(D/'candidate-service-validation-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(report))
