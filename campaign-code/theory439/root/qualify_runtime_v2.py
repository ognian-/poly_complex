"""Freeze final current qualifications and the actual v1 runtime evidence."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];P='campaign-code/theory439/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,v,raw=False):
 b=v.encode() if raw else (json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 assert not f.exists() or f.read_bytes()==b,p
 f.write_bytes(b);return pin(p)
rv=pin(P+'review-runtime/configured-public-review-v1.json')
assert read(rv['path'])['status'].startswith('PASS')
qr=pin(P+'review-final/integration-selection-review-v2.json')
assert read(qr['path'])['status']=='PASS'
lanes=read(P+'root/campaign-lanes-v1.json')
lanes['runtime']=dict(status='CONFIGURED-V1-EXECUTION-PASS',evidence=rv,final_configuration_qualification='Final v2 changes current written qualification and documentation metadata only; its separate final runtime receipt belongs to campaign closure.',native_contracts_unchanged=True)
lanes['trajectory']=dict(status='EVALUATED-NO-TRAINING',evidence=pin(P+'continuity/trajectory-evaluation-v2.json'),training_run=False,holdout_eligible_samples=0,equal_checker_budget_comparison='Not run; no ranking improvement claimed.')
lr=put(P+'root/campaign-lanes-runtime-qualified-v1.json',lanes)
addendum=put(P+'root/current-addendum-v1.json',dict(schema='Theory439CurrentQualificationRootAdmission-v1',adjudicated_by='root',root_adjudicated=True,qualification=pin(P+'root/receiver-qualifications-v3.json'),independent_review=qr,actual_configured_v1_execution=rv,repair=pin(P+'root/qualification-residual-repair-v1.json'),authority='The eleven current residual/next fields are corrected. Frozen v1 service/native execution is retained as such; final v2 routing is independently tested before alias activation.',automatic_promotions=0))
c=read('theory439-search-current-v1.json')
c.update(schema='Theory439CurrentSearch-v2',documentation_revision='theory439-v2',immutable_configuration='theory439-search-current-v2.json',immutable_manual='theory439-search-manual-v2.md',manual='theory439-search-manual-v2.md',previous_documentation_configuration=pin('theory439-search-current-v1.json'),current_runtime_validation=rv,current_configuration_verification_pending=False,current_qualification_addendum=addendum,recurrent_lanes=lr,status='Theory439 reviewed scoped mathematics and actual configured runtime; campaign closure and external goal status are separately recorded.')
c['reviewed_frontier']['qualification_overlays'].append(pin(P+'root/receiver-qualifications-v3.json'))
c['policy_bound_native_search']['prepare']=c['policy_bound_native_search']['prepare'].replace('theory439-search-current-v1.json','theory439-search-current-v2.json')
put('theory439-search-current-v2.json',c)
manual=(R/'theory439-search-manual-v1.md').read_text().replace('theory439-search-current-v1.json','theory439-search-current-v2.json')
old='Publication alone leaves final configured runtime verification pending. Campaign\nclosure must cite actual439 configured retrieval, service and applicable native\nexecution evidence; inherited438 runtime receipts do not certify a changed439\nconfiguration. No new native-policy migration is performed.'
new='Actual Theory439 v1 configured execution passed35 checks, including all11 new\nrecords, all three service routes with changed and hostile inputs, the combined\nSource/reviewed query, native19×13=247 and Boolean rejection. The frozen receipt\nis `campaign-code/theory439/review-runtime/configured-public-review-v1.json`.\nFinal v2 retains those exact mathematical, service and native implementations,\nand adds reviewed current remaining-operand and next-test fields for11 historical\nrecords. Its separate routing/qualification receipt is\n`campaign-code/theory439/review-runtime/configured-public-review-v2.json`.\nThat receipt distinguishes final v2 calls from retained v1 execution. No new\nnative-policy migration is performed.'
assert old in manual;manual=manual.replace(old,new)
put('theory439-search-manual-v2.md',manual,raw=True)
print(json.dumps(dict(configuration=pin('theory439-search-current-v2.json'),manual=pin('theory439-search-manual-v2.md'),aliases_activated=False)))
