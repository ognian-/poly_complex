"""Join explicit root normalization/source admissions and preserve every question."""
from common_v1 import *
from campaign_config_v1 import *
from prepare_root_inputs_v2 import authority
import argparse

def prepare(version,root_report_path,source_report_path,question_admission_path=None):
 require_calibrated()
 s=Store();rr=s.read(root_report_path);sr=s.read(source_report_path)
 need(rr['status']=='ROOT-ADMITTED-NORMALIZATION'and sr['status']=='ROOT-ADMITTED-NORMALIZATION','Final inputs require explicit root normalization admissions')
 ro=rr['outputs'];selection=s.checked(ro['selected-records-input']);adm=s.checked(rr['admission']);need(sr['selected_records']==ro['selected-records-input'],'Source normalization uses another selection')
 roles={}
 for role,files in FILES.items():
  roles[role]={k:pin(D+p)for k,p in files.items()};roles[role]['view']=pin(PROJECTION+role+'-view-v1.json')
 questions=[];seen=set();question_inputs=[pin(D+path)for path in DISCOVERIES];question_overrides=adm.get('new_question_overrides',{})
 if question_admission_path:
  qa=s.read(question_admission_path);authority(qa,f'Theory{CAMPAIGN}QuestionNormalizationAdmission-v1')
  need(qa['implementation']==pin(OWN+Path(__file__).name)and qa['root_normalization_report']==pin(root_report_path),'Question admission implementation/normalization differs')
  question_inputs=qa['input_question_manifests'];question_overrides=qa['new_question_overrides']
  def lane(p):
   return 'runtime' if p['path']==D+'publication-engineering/runtime-pending-questions-v1.json' else p['path'].split('/')[2]
  need(len(question_inputs)==5 and {lane(p)for p in question_inputs}=={'root','analytic','geometry','integral-history','runtime'},'All five exact question lanes required')
  for original_path in DISCOVERIES:
   original_pin=pin(D+original_path);changed=next(p for p in question_inputs if lane(p)==lane(original_pin));old=s.checked(original_pin);new=s.checked(changed);oldrows=old.get('questions',old.get('rows'));newrows=new.get('questions',new.get('rows'))
   need(newrows[:len(oldrows)]==oldrows,'New question manifest must preserve exact original prefix')
 for p in question_inputs:
  j=s.checked(p);key='questions'if 'questions'in j else 'rows'
  for i,original in enumerate(j[key]):
   q=copy.deepcopy(original);ident=q['id'];need(ident not in seen,'Duplicate new question');seen.add(ident)
   override=question_overrides.get(ident,{})
   need(set(override)<=set(['consumer_test_ordinals','question','next_exact_test','additional_guards','current_completion_precedence','missing_registered_producer','watched_producers']),'Unexpected new question override field')
   ns=override.get('consumer_test_ordinals',q.get('consumer_test_ordinals',q.get('tests',[q['execution_test']]if 'execution_test'in q else [])))
   need(ns and len(ns)==len(set(ns))and all(type(n)is int and 1<=n<=EXPECTED['tests']for n in ns),'Explicit question consumers required: '+ident)
   q.update({k:v for k,v in override.items()if k not in ['additional_guards']});q['guards']=list(dict.fromkeys(q.get('guards',[])+override.get('additional_guards',[])))
   q.update(consumer_test_ordinals=ns,tests=ns,exact_original_question=ref(p,'/'+key+'/'+str(i)),question_closed=False,full_parent_closed=False,automatic_promotions=0)
   q.setdefault('next_exact_test',q.get('exact_next_test',q['question']));questions.append(q)
 need(set(question_overrides)<=seen,'Unknown root question override')
 discovery=write_owned(OWN+f'final-inputs-v{version}/new-discovery-questions.json',dict(schema=f'Theory{CAMPAIGN}RootNormalizedDiscoveryQuestions-v1',questions=questions,root_adjudicated=True,adjudicated_by='root',root_normalization_admission=rr['admission'],question_normalization_admission=pin(question_admission_path)if question_admission_path else None,exact_question_inputs=question_inputs,automatic_promotions=0))
 aliases=s.checked(sr['identity_admission'])['aliases']
 inp=dict(schema=f'Theory{CAMPAIGN}PublicationCandidateInputs-v1',opening_scope=pin(OPENING),roles=roles,extras=dict(discovery=[discovery],source=[sr['applications']]),cable_qualification=pin(CABLE_QUALIFICATION),historical_support_qualification=pin(HISTORICAL_SUPPORT),expected_record_count=EXPECTED['records'],current_completed_scoped_operands=ro['completed-scoped-operands'],root_selection=ro['selected-records-input'],root_qualification=adm['receiver_qualifications'],root_mathematical_adjudication=adm['mathematical_adjudication'],root_test_adjudication=ro['test-adjudication'],current_reviewed_record_qualifications=ro['reviewed-record-receiver-qualifications'],root_source_identity_adjudication=sr['identity_admission'],new_source_identity_aliases=aliases,independent_reviews=adm['independent_reviews'],root_adjudicated=True,adjudicated_by='root',exact_root_normalization_admission=rr['admission'],exact_root_source_normalization=pin(source_report_path),automatic_promotions=0,new_whole_binding_closures=0,authority='Exact root mathematical/source/receiver admissions only. No automatic promotion or independent family credit from consumer propagation.')
 inp['root_discovery_state_admission']=qa.get('discovery_state_admission') if question_admission_path else None
 if inp['root_discovery_state_admission']:s.observe(inp['root_discovery_state_admission'])
 for files in roles.values():
  for p in files.values():s.observe(p)
 s.finish();return write_owned(OWN+f'candidate-inputs-v{version}.json',inp)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--root-report',required=True);p.add_argument('--source-report',required=True);p.add_argument('--question-admission');a=p.parse_args();print(json.dumps(prepare(a.version,a.root_report,a.source_report,a.question_admission),indent=2))
