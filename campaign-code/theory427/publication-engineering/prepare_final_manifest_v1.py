"""Join explicit root-admitted normalization outputs into continuity inputs."""
from common_v1 import *
from input_contract_v1 import FILES
import argparse

def prepare(version,root_report_path,source_report_path):
 s=Store();rr=s.read(root_report_path);sr=s.read(source_report_path)
 need(rr['status']=='ROOT-ADMITTED-NORMALIZATION'and sr['status']=='ROOT-ADMITTED-NORMALIZATION','Final inputs require explicit root normalization admissions')
 ro=rr['outputs'];selection=s.checked(ro['selected-records-input']);adm=s.checked(rr['admission'])
 need(sr['selected_records']==ro['selected-records-input'],'Source normalization uses another selection')
 roles={}
 for role,files in FILES.items():
  roles[role]={k:pin(D+p)for k,p in files.items()};roles[role]['view']=pin(D+'opening/projection-v1/'+role+'-view-v1.json')
 discoveries=[pin(D+'root/new-discovery-questions-v4.json'),pin(D+'analytic/new-discovery-questions-v1.json'),ro.get('geometry-discovery-questions',pin(D+'geometry/new-discovery-questions-v1.json')),pin(D+'integral-history/new-discoveries-v1.json'),pin(D+'runtime/new-discovery-questions-v1.json')]
 aliases=s.checked(sr['identity_admission'])['aliases']
 inp=dict(schema='Theory427PublicationCandidateInputs-v1',opening_scope=pin(D+'opening/scope-v1.json'),roles=roles,extras=dict(discovery=discoveries,source=[sr['applications']]),cable_qualification=pin('campaign-code/theory426/integral-history/cable-qualification-v1.json'),historical_support_qualification=pin(D+'geometry/historical-support-receiver-qualification-v1.json.gz'),expected_record_count=33,current_completed_scoped_operands=ro['completed-scoped-operands'],root_selection=ro['selected-records-input'],root_qualification=adm['receiver_qualifications'],root_mathematical_adjudication=adm['mathematical_adjudication'],root_test_adjudication=ro['test-adjudication'],current_reviewed_record_qualifications=ro['reviewed-record-receiver-qualifications'],root_source_identity_adjudication=sr['identity_admission'],new_source_identity_aliases=aliases,independent_reviews=adm['independent_reviews'],root_adjudicated=True,adjudicated_by='root',exact_root_normalization_admission=rr['admission'],exact_root_source_normalization=pin(source_report_path),automatic_promotions=0,new_whole_binding_closures=0,authority='Root mathematical/source/receiver admissions are exact inputs. This join adds no authority and preserves the distinction between33 records and89 test views.')
 for role,files in roles.items():
  for p in files.values():s.observe(p)
 for p in discoveries:s.observe(p)
 s.finish();return write_owned(OWN+f'candidate-inputs-v{version}.json',inp)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--root-report',required=True);p.add_argument('--source-report',required=True);a=p.parse_args();print(json.dumps(prepare(a.version,a.root_report,a.source_report),indent=2))
