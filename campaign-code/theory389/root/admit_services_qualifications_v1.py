from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory389/';B=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True);b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
p=D+'review-runtime/proposed-registry-v1.json';registry=read(p);prior=read('atlas-deltas/theory388/checked-source-services-v1.json')
assert registry['services'][:155]==prior['services'] and len(registry['services'])==165 and registry['receiver_qualifications']==prior['receiver_qualifications']
assert read(D+'review-runtime/review-v1.json')['status']=='PASS'
selected=read(B+'selected-records-input-v1.json')['records'];assert {s for r in selected for s in r.get('callable_services',[])}=={r['id'] for r in registry['services'][155:]}
registry.update(root_adjudicated=True,adjudicated_by='root',advisory_registry=pin(p),runtime_review=pin(D+'review-runtime/review-v1.json'))
put('atlas-deltas/theory389/checked-source-services-v1.json',registry)
put(B+'checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',root_adjudicated=True,status='ADMITTED-CHECKED-INSTANCES',runtime_review=pin(D+'review-runtime/review-v1.json'),mathematical_review=pin(B+'reviewed-mathematics-freeze-v1.json'),decisions=[dict(id=r['id'],record_sha256=sha256(canonical(r)).hexdigest(),authority='Inherited exact checked contract' if i<155 else 'Root-admitted literal checked contract after mathematical and hostile public runtime review',native_ports=0,full_parent_closed=False) for i,r in enumerate(registry['services'])],automatic_promotions=0))
oldp='campaign-code/theory388/root/reviewed-record-receiver-qualifications-v2.json';q=read(oldp);oldrows=copy.deepcopy(q['qualifications']);proposal=D+'review-publication/receiver-qualification-proposals-v1.json';extras=read(proposal)['qualifications']
for x in extras:
 assert x['record_id'] not in {v['record_id'] for v in q['qualifications']}
 rec=next(r for r in read(x['historical_record_manifest']['path'])['records'] if r['id']==x['record_id']);assert sha256(canonical(rec)).hexdigest()==x['historical_record_sha256']
 x.update(root_adjudicated=True,adjudicated_by='root',advisory=False,root_decision='Retain immutable historical receiver result, add current source/variance/target qualification after independent and root review. No full parent closure.');x['evidence'] += [pin(proposal),pin(B+'mathematical-adjudication-v1.md')];q['qualifications'].append(x)
assert q['qualifications'][:len(oldrows)]==oldrows
q.update(schema='ReviewedRecordReceiverQualifications-v1',campaign='Theory389',previous_qualifications=pin(oldp),previous_current_selection=q.get('current_selection'),current_selection=pin(B+'selected-records-input-v1.json'),current_qualification_admission=pin(B+'mathematical-adjudication-v1.md'),root_adjudicated=True,adjudicated_by='root',automatic_promotions=0)
put(B+'reviewed-record-receiver-qualifications-v1.json',q)
print(json.dumps(dict(status='ROOT-SERVICES-QUALIFICATIONS-ADMITTED',services=165,new=10,qualifications=len(q['qualifications']))))
