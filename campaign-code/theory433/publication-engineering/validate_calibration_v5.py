"""Calibrate actual role addresses and predecessor headers without normalization."""
from common_v1 import *
from campaign_config_v3 import *

def main():
 require_calibrated();s=Store();scope=s.read(OPENING);opening=s.read(D+'root/opening-completion-v1.json')
 need(opening['status']=='OPEN-RESEARCH'and opening['root_adjudicated']is True and opening['scope']==pin(OPENING),'Actual433 opening required')
 need(scope['counts']['current_discoveries']==1580 and scope['counts']['current_discovery_consumer_pairs']==9779,'Actual corrected predecessor question counts')
 need(scope['current_search_configuration']==pin(BASELINE_CONFIGURATION),'Current432v2 baseline')
 oldq=s.checked(scope['complete_current_inputs']['current_qualifications']);completed=s.checked(scope['completed_scoped_operand_metadata']);need(len(oldq['qualifications'])==1064 and len(completed['rows'])==260,'Actual qualification/completed prefix')
 roles={};ids=[];missing=[];ordinals=[]
 for role,files in FILES.items():
  pins={k:pin(D+v)for k,v in files.items()}
  for p in pins.values():s.observe(p)
  seal=s.checked(pins['seal']);sealed=seal.get('files',seal.get('artifacts',[]));need(sealed,'Nonempty exact role seal required')
  sealed={norm_pin(v)['path']:norm_pin(v)for v in sealed}
  need(all(sealed.get(v['path'])==v for k,v in pins.items()if k!='seal'),'Role inputs absent from exact seal')
  records=s.checked(pins['records'])['records'];tests=s.checked(pins['per_test']);tests=tests.get('tests',tests.get('rows'))
  roles[role]=dict(records=len(records),tests=len(tests),inputs=pins)
  ordinals.extend(t['ordinal']for t in tests)
  for row in records:
   ids.append(row['id'])
   for field in ['actual_receiver','statement','remaining_operand','next_exact_test']:
    if type(row.get(field))is not str or not row[field].strip():missing.append(dict(record_id=row['id'],field=field))
 need(len(ids)==len(set(ids))==37 and sorted(ordinals)==list(range(1,90)),'Exact37 distinct records and89 test owners')
 services={}
 for role,path,key in [('root','root/candidate-contracts-v1.json','contracts'),('analytic','analytic/candidate-contracts-v1.json','contracts'),('geometry','geometry/service-proposals-v1.json','services'),('integral-history','integral-history/candidate-contracts-v1.json','contracts')]:services[role]=len(s.read(D+path)[key])
 need(services==dict(root=1,analytic=9,geometry=0,**{'integral-history':0}),'Actual10 service catalogue')
 qinputs=[pin(D+x)for x in DISCOVERIES];questions=[]
 for p in qinputs:
  o=s.checked(p);questions+=o.get('questions',o.get('rows'))
 need(len(questions)==len({q['id']for q in questions})==45,'Exact45 new questions')
 applications=[];aliases=s.read(PREVIOUS_SOURCE_IDENTITIES)['aliases']
 for path in SOURCES:
  p=pin(D+path);j=s.checked(p);key='sources'if'sources'in j else'rows';role=SOURCE_MANIFEST_ROLES[path]
  for i,row in enumerate(j[key]):
   ident=row.get('source_id',row.get('id'));comparison=row.get('receiver_application',row.get('receiver_execution',row.get('mechanism',row.get('new_implementation_and_hypothesis_comparison',row.get('literal_source_hypotheses')))))
   need(type(ident)is str and type(comparison)is str and comparison,'Source identity/comparison field')
   applications.append(dict(application_id=role+':'+str(i),submitted_source_id=ident,inherited_alias_target=aliases.get(ident),source=ref(p,'/'+key+'/'+str(i)),receiver_hypothesis_comparison=comparison))
 need(len(applications)==22,'Exact22 source applications')
 normal=dict(schema='Theory433DraftNormalizationAdmission-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,implementation=pin(OWN+'prepare_root_inputs_v3.py'),configuration=pin(OWN+'campaign_config_v3.py'),receiver_qualifications=None,mathematical_adjudication=None,independent_reviews=[],record_ids=ids,record_families={i:dict(id=None,kind=None)for i in ids},record_overrides={r['record_id']:dict(actual_receiver=None)for r in missing if r['field']=='actual_receiver'},test_overrides={},new_question_overrides={},missing_current_fields=missing)
 np=write_owned(OWN+'normalization-admission-template-v5.json',normal)
 sp=write_owned(OWN+'source-normalization-admission-template-v5.json',dict(schema='Theory433SourceNormalizationAdmission-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,implementation=pin(OWN+'prepare_source_inputs_v4.py'),configuration=pin(OWN+'campaign_config_v3.py'),selection=None,aliases=aliases,source_hypothesis_qualification=None,application_records={r['application_id']:[]for r in applications},application_execution={r['application_id']:None for r in applications},every_mapping_and_execution_boolean_requires_explicit_root_admission=True))
 bridge=write_owned(OWN+'source-header-qualification-bridge-v5.json',dict(schema='Theory433SourceHeaderQualificationBridge-v5',status='CALIBRATED-ROOT-ADMISSION-STILL-REQUIRED',opening=pin(OPENING),opening_completion=pin(D+'root/opening-completion-v1.json'),configuration=pin(OWN+'campaign_config_v3.py'),role_inputs=roles,inherited_current_headers={k:scope[k]for k in ['counts','completed_scoped_operand_metadata','current_accepted_discovery_backlog','current_manual','current_search_configuration','current_qualified_record_manifest','complete_current_inputs']},predecessor_source_identity=pin(PREVIOUS_SOURCE_IDENTITIES),predecessor_test_decisions=pin(PREVIOUS_TEST_DECISIONS),source_applications=applications,inherited_alias_count=len(aliases),new_question_manifests=qinputs,new_question_count=len(questions),proposed_record_count=37,proposed_service_counts=services,normalization_admission_template=np,source_admission_template=sp,planned_runtime_question_completion=dict(id='t427-runtime-published427-replay',not_yet_applied=True,requires='Root exact state/qualification admission after installed433 public checks; keep broader latency successor question pending.'),historical_qualifications_preserved=True,normalization_performed=False,canonical_mutation=False,root_adjudicated=False,automatic_promotions=0))
 s.finish();report=write_owned(OWN+'calibration-validation-v5.json',dict(schema='Theory433CalibrationValidation-v5',status='PASS',configuration=pin(OWN+'campaign_config_v3.py'),implementation=pin(__file__),bridge=bridge,normalization_admission_template=np,source_admission_template=sp,records=37,services=services,new_questions=45,source_rows=22,inherited_completed_operands=260,inherited_qualifications=1064,inherited_questions=1580,inherited_consumers=9779,missing_current_fields=missing,inputs=list(s.pins.values()),normalization_performed=False,automatic_promotions=0))
 print(json.dumps(report,indent=2))
if __name__=='__main__':main()
