"""Append immutable replay aliases without changing any evaluated arithmetic."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,x):
 p=D/n;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
old=json.loads((D/'input-pins-v1.json').read_text());maps={'search-current.json':'theory395-search-current-v1.json','search-manual.md':'theory395-search-manual-v1.md'};fixed=[];qual=[]
for p in old['pins']:
 if p['path']in maps:
  q=pin(R/maps[p['path']]);assert all(q[k]==p[k]for k in ['bytes','sha256'])
  fixed.append(q);qual.append(dict(live_path_at_execution=p['path'],executed_sha256=p['sha256'],frozen_equivalent=q))
 else:fixed.append(p)
new=dict(old,schema='Theory396RuntimeInputPins-v2',pins=fixed,previous_revision=pin(D/'input-pins-v1.json'),immutable_alias_qualification=qual)
ref=save('input-pins-v2.json',new)
source=(D/'runtime_audit_v1.py').read_text().replace("D=Path(__file__).resolve().parent","D=Path(__file__).resolve().parent/'replay-output-v2';D.mkdir(exist_ok=True)")
source=source.replace("R/'search-current.json'","R/'theory395-search-current-v1.json'").replace("R/'search-manual.md'","R/'theory395-search-manual-v1.md'")
source=source.replace("'apoly/checked_source_service_qualified.py','execute'","'apoly/checked_source_service_qualified.py','--config','theory395-search-current-v1.json','execute'")
(D/'runtime_audit_v2.py').write_text(source)
p=json.loads((D/'advisory-packet-v1.json').read_text());p.update(schema='Theory396CandidateRuntimeAdmissionReview-v2',previous_revision=pin(D/'advisory-packet-v1.json'),input_pins=ref,immutable_alias_qualification=qual,replay_implementation=pin(D/'runtime_audit_v2.py'),arithmetic_and_runtime_outputs_unchanged=True)
save('advisory-packet-v2.json',p)
paths=[x for x in D.rglob('*')if x.is_file()and x.name!='seal-v2.json'and '__pycache__'not in x.parts]
save('seal-v2.json',dict(schema='Theory396RuntimeReviewSeal-v2',files=[pin(x)for x in sorted(paths)],automatic_promotions=0))
print(json.dumps(pin(D/'advisory-packet-v2.json')))
