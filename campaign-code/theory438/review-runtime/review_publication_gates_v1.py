"""Independent rejection tests; every fabricated bundle is UNADMITTED and fails before output."""
from pathlib import Path
from copy import deepcopy
import json,sys
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;PUB=ROOT/'campaign-code/theory438/publication';FIX=HERE/'UNADMITTED-publication-gates-v1';FIX.mkdir(exist_ok=True)
sys.path.insert(0,str(PUB));import publish_admitted_v1 as pub
rows=[]
def write(name,obj):
 path=FIX/name;path.write_bytes(pub.encode(obj));return pub.pin(str(path.relative_to(ROOT)))
def reject(name,path,reason,version=987654):
 try:pub.stage(path,version)
 except (ValueError,TypeError,KeyError) as exc:
  assert reason in str(exc),(name,str(exc));rows.append(dict(case=name,status='EXPECTED-REJECTION',reason=str(exc)));return
 raise AssertionError(name+' unexpectedly staged')
packet=json.loads((PUB/'preparation-receipt-v1.json').read_text())
for ref in packet['artifacts']:assert pub.pin(ref['path'])==ref
before={str(p.relative_to(ROOT)) for p in PUB.glob('outputs-*')}
reject('original-unadmitted-template','campaign-code/theory438/publication/admission-template-v1.json','Explicit root publication admission required')
for value in [False,0,0.0,-1]:reject('invalid-version-'+repr(value),'campaign-code/theory438/publication/admission-template-v1.json','Positive stage version required',version=value)
base=json.loads((PUB/'admission-template-v1.json').read_text())
base.update(adjudicated_by='root',root_adjudicated=True,test_fixture='UNADMITTED NEGATIVE TEST ONLY; MUST NEVER PUBLISH',expected_records=1,expected_new_services=0)
evidence=pub.pin('campaign-code/theory438/review-runtime/service-runtime-review-v1.json')
for key in ['mathematical_adjudication','runtime_review','source_context','campaign_lanes','effort']:base[key]=evidence
base['independent_reviews']=[evidence]
record=dict(id='t438-k3-UNADMITTED-private-negative-test',root_adjudicated=True,full_parent_closed=False,semantic_executable=False,native_ports=0,automatic_promotions=0,record_kind='pending-question',statement='Unadmitted negative test; no mathematical authority',actual_receiver='Private fixture',authority_class='candidate',remaining_operand='No publication allowed',next_exact_test='Reject this fixture',canonical_family='private-negative-test',parents=['fixture'],guards=['UNADMITTED fixture'],evidence=[evidence])
def bundle(name,records=None,services=None,expected_records=1,expected_services=0,overlay_zero=0,top_zero=0):
 a=deepcopy(base);a['automatic_promotions']=top_zero;a['expected_records']=expected_records;a['expected_new_services']=expected_services
 a['selected_records']=write(name+'-records.json',dict(root_adjudicated=True,automatic_promotions=0,records=records if records is not None else [record],fixture_only=True))
 a['selected_services']=write(name+'-services.json',dict(root_adjudicated=True,automatic_promotions=0,services=services if services is not None else [],fixture_only=True))
 a['receiver_overlay']=write(name+'-overlay.json',dict(schema='ReviewedRecordQualificationOverlay-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=overlay_zero,qualifications=[],replaces_record_ids=[],fixture_only=True))
 return write(name+'-admission.json',a)['path']
for value in [False,0.0]:reject('root-promotions-'+repr(value),bundle('top-'+str(len(rows)),top_zero=value),'Explicit root publication admission required')
reject('13-written-record-cap',bundle('record-cap',records=[dict(record,id=record['id']+str(i)) for i in range(13)],expected_records=13),'Invalid admitted record selection')
reject('boolean-record-count',bundle('record-bool',expected_records=True),'Invalid admitted record selection')
reject('5-services-cap',bundle('service-cap',services=[{} for _ in range(5)],expected_services=5),'Invalid service selection')
reject('boolean-service-count',bundle('service-bool',expected_services=False),'Invalid service selection')
for value in [False,0.0]:reject('overlay-promotions-'+repr(value),bundle('overlay-'+str(len(rows)),overlay_zero=value),'Root qualification overlay required')
assert {str(p.relative_to(ROOT)) for p in PUB.glob('outputs-*')}==before
for ref in packet['artifacts']:assert pub.pin(ref['path'])==ref
baseline=json.loads((ROOT/'theory437-search-current-v2.json').read_text());runtime=json.loads((ROOT/'theory438-search-policy-v1.json').read_text());changed={'native_principal_product_extension','native_recorder_continuation_extension','native_recorder_principal_extension','policy_bound_native_search','theory438_policy_migration'}
assert set(runtime)==set(baseline)|{'theory438_policy_migration'} and all(runtime[k]==baseline[k] for k in baseline if k not in changed)
report=dict(schema='Theory438IndependentPublicationEngineeringReview-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,preparation_receipt=pub.pin('campaign-code/theory438/publication/preparation-receipt-v1.json'),publisher=pub.pin('campaign-code/theory438/publication/publish_admitted_v1.py'),atlas_builder=pub.pin('campaign-code/theory438/publication/atlas_delta_v1.py'),manual_template=pub.pin('campaign-code/theory438/publication/manual-input-v1.md'),tests=rows,policy_template_mathematical_baseline_unchanged=True,outputs_created=0,scope='Code and pin review plus actual rejection gates; positive staging, installation and final configured public routes require real root admission and later validation',service_runtime_review=evidence,remaining_checks=['Actual root-admitted staging must validate append-only atlas/grammar/coordinates and preserve all435 inherited services/4351 records.','Final published config must receive separately prepared historical view and actual public queries/service/native calls.','Preparation helper provenance metadata must accurately name the source config and avoid inherited private-only flag on public views.'])
(HERE/'publication-engineering-review-v1.json').write_bytes(pub.encode(report));print(json.dumps(dict(status=report['status'],checks=len(rows),outputs_created=0)))
