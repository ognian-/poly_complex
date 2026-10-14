"""Root restores completed TV predicates without rewriting historical evidence."""
import copy,hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3]; D='campaign-code/theory410/'; H=D+'root/'
def read(p): return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
proposal=D+'review-TV-history/historical-TV-qualification-adoption-proposal-v3.json'
j=copy.deepcopy(read(proposal)); assert j['root_adjudicated'] is False and len(j['qualifications'])==18
prior=read(j['prior_qualifications']['path']); old={r['record_id']:r for r in prior['qualifications']}
sys.path.insert(0,str(R/D/'publication-engineering'))
from assemble_authorized_inputs_v4 import validate_cumulative_qualification
for r in j['qualifications']:
 r['root_adjudicated']=True; r['adjudicated_by']='root'
 r['advisory_root_adoption_required']=False
 if r['record_id'] in old: validate_cumulative_qualification(old[r['record_id']],r)
 else: assert r['native_execution'] is False and r['automatic_promotions']==0
j.update(schema='Theory410AdditionalHistoricalQualifications-v1',root_adjudicated=True,adjudicated_by='root',status='ADMITTED-CURRENT-PROJECTION',proposal=pin(proposal),current_root_adjudication=pin(H+'mathematical-adjudication-v1.md'),independent_validation=pin(D+'review-TV-history/validation-v3.json'),serializer_review=pin(D+'review-publication/serializer-v4-review-v1.json'),backend_review=pin(D+'review-publication/qualified-current-field-amendment-v2.json'),root_decision='Restore only the completed original GEM and bounded selected-GEM TV/channel predicates. Preserve all changed-law, finite-digital, density, normalization, native, physical-clock and infinite-entropy guards. No new proof credit or completion flag change.')
out=R/H/'historical-qualification-admission-v1.json'; b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
if out.exists(): assert out.read_bytes()==b
else: out.write_bytes(b)
print('Adopted six cumulative revisions and twelve new qualified IDs;38 current IDs')
