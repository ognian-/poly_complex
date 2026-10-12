"""Serialize root's personally reviewed current receiver corrections; preserve old evidence."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/';O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
source=D+'review-analytic/current-receiver-corrections-v1.json';d=read(source)
assert len(d['services'])==2 and len(d['records'])==3
services=copy.deepcopy(d['services']);records=copy.deepcopy(d['records'])
for q in services+records:
 q.update(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0)
 q['evidence'] += [pin(source),pin(D+'review-analytic/fullreview-v1.md'),pin(D+'review-analytic/seal-v1.json')]
 q['root_decision']='Admit this explicit receiver/provenance correction after personally comparing the full independent reconstruction, primary proof, historical contracts and original pinching. No numerical history is rewritten.'
for q in services:assert 'commutator_entry_abs' in q['affected_output_fields']
for q in records:
 q['native_execution']=False
 if q['record_id']=='t384-analytic-angular-threshold-noncommuting-corner':
  q['current_guards'].insert(0,'Scalar branch: actual E81/epsilon1/4 full metric and original deck generator; faithful density, amplitude1/1000, conservative sufficient-certificate sign change q10..11, not sharp crossing. Ancillary calculation: explicit faithful M3 tensor M2 corner, its declared depolarizing expectation and fixed M2 reference only; not centered for original cyclic expectation.')
 elif q['record_id']=='t385-analytic-actual-angular-tight-crossing':
  q['current_guards'].insert(0,'Actual full metric g=(2pi)^2H with I<=H<=3724/3721 I, original E81 and specified scalar branch/sine direction. Scalar q4.9/5 brackets this direction; finite q5 descent retains its explicit amplitude remainder. Ancillary M3 tensor M2 ascent is scoped to its different depolarizing receiver.')
 else:
  q['current_guards']=list(dict.fromkeys(q['historical_guards']+q['current_guards']))
freeze(O+'checked-service-receiver-qualifications-v1.json',dict(schema='CheckedSourceReceiverQualifications-v1',root_adjudicated=True,adjudicated_by='root',qualifications=services,automatic_promotions=0))
freeze(O+'reviewed-record-receiver-qualifications-v1.json',dict(schema='ReviewedRecordReceiverQualifications-v1',root_adjudicated=True,adjudicated_by='root',qualifications=records,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-CURRENT-RECEIVER-QUALIFICATIONS-ADMITTED',services=len(services),records=len(records),historical_bytes_unchanged=True,automatic_promotions=0)))
