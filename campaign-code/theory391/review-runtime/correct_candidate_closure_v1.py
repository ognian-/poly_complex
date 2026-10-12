from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
oldp=R/'campaign-code/theory391/root/proposed-service-registry-v2.json';v=json.loads(oldp.read_text());old=json.loads((R/'atlas-deltas/theory390/checked-source-services-v1.json').read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
changes=[]
for row in v['services'][v['inherited_services']:]:
 before=copy.deepcopy(row['dependencies'])
 deps={p['path']:p for p in before}
 if row['environment']=='sage':deps['campaign-code/theory358/run-python.sh']=pin('campaign-code/theory358/run-python.sh')
 row['dependencies']=[deps[p]for p in sorted(deps)]
 if before!=row['dependencies']:changes.append(dict(service=row['id'],before=before,after=row['dependencies']))
assert v['services'][:177]==old['services'] and len(v['services'])==182
out=D/'proposed-service-registry-v3.json';raw=(json.dumps(v,indent=2,sort_keys=True)+'\n').encode()
if out.exists():assert out.read_bytes()==raw
else:out.write_bytes(raw)
report=dict(schema='Theory391ServiceDependencyCorrection-v1',status='PASS',original=pin(oldp),corrected=pin(out),inherited_prefix_exact=True,unchanged_mathematical_implementations=True,changed_fields=['dependencies'],changes=changes,observation=pin(D/'dependency-observations-v1.json'),audit='All literal new service imports reviewed; gluing imports12 apoly modules and reads no runtime data on this path. Existing superset pins retained. Analytic wrapper imports joint Gamma and conditional PB module; both pinned. Chow imports its bounded coefficient checker. Conduche has no repository imports. Every Sage invocation delegates361 to358; external Sage/glibc runtime remains environment prerequisite, not repository proof.',root_adjudicated=False,automatic_promotions=0)
(D/'dependency-correction-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',corrected=pin(out),changed_services=len(changes))))
