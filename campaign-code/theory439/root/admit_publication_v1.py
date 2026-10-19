"""Root admission after three independent mathematical and wrapper reviews."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];H=R/'campaign-code/theory439/root'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,v):
 p=H/name;b=(json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode()
 assert not p.exists() or p.read_bytes()==b
 p.write_bytes(b);return pin(str(p.relative_to(R)))
services=read('campaign-code/theory439/publication/candidate-services-v2.json')
for s in services['services']:s['root_adjudicated']=True
services.update(root_adjudicated=True,adjudicated_by='root',authority='Root admits only the finite checked receiver contracts after independent mathematical and wrapper reviews; configured search validation follows staging.')
sp=put('selected-services-v1.json',services)
a=read('campaign-code/theory439/publication/admission-template-v1.json')
a.update(adjudicated_by='root',root_adjudicated=True,expected_records=11,expected_new_services=3,
 implementation=pin('campaign-code/theory439/publication/publish_admitted_v2.py'),
 selected_records=pin('campaign-code/theory439/root/selected-records-v1.json'),selected_services=sp,
 receiver_overlay=pin('campaign-code/theory439/root/receiver-qualifications-v2.json'),
 mathematical_adjudication=pin('campaign-code/theory439/root/mathematical-adjudication-v1.json'),
 runtime_review=pin('campaign-code/theory439/review-runtime/publication-binding-review-v2.json'),
 runtime_preparation_admission=pin('campaign-code/theory439/root/runtime-preparation-admission-v1.json'),
 source_context=pin('campaign-code/theory439/root/source-context-v1.json'),
 campaign_lanes=pin('campaign-code/theory439/root/campaign-lanes-v1.json'),
 effort=pin('campaign-code/theory439/root/effort-v1.json'),
 coordinates=read('campaign-code/theory439/root/coordinate-selection-v1.json')['coordinates'])
a['independent_reviews']=[pin('campaign-code/theory439/review-'+x+'/manifest-v1.json')for x in('k3','octic','moving')]+[a['runtime_review']]
a['implementation_dependencies'] += [pin('campaign-code/theory439/publication/services/'+n)for n in('checked_services_v2.py','specifications-v2.json')]
a.pop('instructions')
print(json.dumps(put('publication-admission-v1.json',a)))
