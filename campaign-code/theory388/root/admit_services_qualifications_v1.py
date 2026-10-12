"""Root-admit reviewed literal service contracts and additive source guards."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory388/';B=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def put(p,x):
 b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
review=read(D+'review-runtime/review-v1.json');assert review['status']=='PASS' and review['new_services']==21
assert (R/D/'review-runtime/seal-v1.json').exists()
registry_path=D+'review-runtime/proposed-checked-service-registry-v1.json'
registry=read(registry_path)
old=read('atlas-deltas/theory387/checked-source-services-v1.json')
assert len(old['services'])==134 and registry['services'][:134]==old['services']
assert len(registry['services'])==155
assert registry['receiver_qualifications']==old['receiver_qualifications']
selected=read(B+'selected-records-input-v1.json')['records']
assert {s for r in selected for s in r.get('callable_services',[])}=={r['id'] for r in registry['services'][134:]}
registry.update(root_adjudicated=True,adjudicated_by='root',advisory_registry=pin(registry_path),runtime_review=pin(D+'review-runtime/review-v1.json'))
put('atlas-deltas/theory388/checked-source-services-v1.json',registry)
put(B+'checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',root_adjudicated=True,
 status='ADMITTED-CHECKED-INSTANCES',runtime_review=pin(D+'review-runtime/review-v1.json'),
 independent_analytic_scope=pin(D+'review-analytic/service-admissions-v1.json'),
 decisions=[dict(id=r['id'],record_sha256=sha256(canonical(r)).hexdigest(),authority='Inherited literal checked contract and current qualifications' if i<134 else 'Root-admitted literal checked contract after mathematical and hostile runtime review',native_ports=0,full_parent_closed=False) for i,r in enumerate(registry['services'])],automatic_promotions=0))

oldq='campaign-code/theory387/root/reviewed-record-receiver-qualifications-v2.json'
q=read(oldq);oldrows=copy.deepcopy(q['qualifications']);existing={v['record_id'] for v in oldrows}
extra=[(386,'t386-geometry-K3-actual-object-and-component'),(387,'t387-geometry-actual-K3-Koszul-object'),(387,'t387-geometry-actual-object-all-zero-Clifford'),(387,'t387-geometry-actual-HH2-trace-deformation')]
for c,ident in extra:
 p=f'atlas-deltas/theory{c}/reviewed-records-v1.json';r=next(v for v in read(p)['records'] if v['id']==ident)
 assert ident not in existing
 guard='The newly reread source prescribes eighteen algebraic primitive Clifford Mukai components p. A zero action on T(S) is a separate statement; it is not a computation of those prescribed components. The numerical Ext bound never substitutes for p and its markings.'
 q['qualifications'].append(dict(record_id=ident,historical_record_manifest=pin(p),historical_record_sha256=sha256(canonical(r)).hexdigest(),
  historical_statement=r['statement'],historical_guards=r['guards'],current_statement=r['statement'],
  current_guards=r['guards']+[guard],retained_residual=r['remaining_operand']+' For the source route, first supply the prescribed algebraic Clifford component p and source markings; retain the full corrected-HKR/rational weight-one target.',
  evidence=[pin(D+'review-geometry/K3-source-correction-v1.json'),pin(D+'review-geometry/source-reviews-v1.json'),pin(B+'cross-review-derivations-v1.md')],
  root_decision='Preserve the historical receiver computation; add the exact newly verified source-premise distinction without rewriting historical records.',
  root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,native_execution=False))
assert q['qualifications'][:len(oldrows)]==oldrows
q.update(schema='ReviewedRecordReceiverQualifications-v1',campaign='Theory388',previous_qualifications=pin(oldq),
 previous_current_selection=q.get('current_selection'),current_selection=pin(B+'selected-records-input-v1.json'),
 current_qualification_admission=pin(B+'mathematical-adjudication-v1.md'))
put(B+'reviewed-record-receiver-qualifications-v2.json',q)
print(json.dumps(dict(status='ROOT-SERVICE-AND-QUALIFICATION-ADMISSION',services=155,new_services=21,new_additive_record_qualifications=4,native_rules_added=0)))
