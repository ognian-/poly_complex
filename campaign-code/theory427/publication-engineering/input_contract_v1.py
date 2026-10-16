"""Pin actual candidate packets without choosing their mathematical authority."""
from common_v1 import *
import argparse
FILES={
 'root':{'records':'root/proposed-records-v1.json','per_test':'root/per-test-results-v1.json','literal':'root/literal-results-v1.json','source':'root/source-consumer-results-v1.json','discovery':'root/discovery-consumer-results-v1.json','discussion':'root/discussion-consumer-results-v1.json','coverage':'root/coverage-v1.json'},
 'analytic':{'records':'analytic/proposed-records-v1.json','per_test':'analytic/per-test-results-v1.json','literal':'analytic/literal-results-v1.json.gz','source':'analytic/source-consumer-results-v1.json.gz','discovery':'analytic/discovery-consumer-results-v1.json.gz','discussion':'analytic/discussion-consumer-results-v1.json','coverage':'analytic/coverage-v1.json','seal':'analytic/seal-v1.json'},
 'geometry':{'records':'geometry/proposed-records-v1.json','per_test':'geometry/per-test-passes-v1.json.gz','literal':'geometry/literal-binding-passes-v1.json.gz','source':'geometry/source-consumer-passes-v1.json.gz','discovery':'geometry/discovery-consumer-passes-v1.json.gz','discussion':'geometry/discussion-consumer-passes-v1.json.gz','coverage':'geometry/continuity-coverage-v1.json','seal':'geometry/seal-v1.json'},
 'integral-history':{'records':'integral-history/mathematical-family-records-v1.json','per_test':'integral-history/per-test-results-v1.json','literal':'integral-history/literal-bindings-v1.json.gz','source':'integral-history/source-consumer-passes-v1.json.gz','discovery':'integral-history/discovery-consumer-passes-v1.json.gz','discussion':'integral-history/discussion-consumer-passes-v1.json.gz'}}
def prepare(version):
 s=Store();scope=s.read(D+'opening/scope-v1.json');roles={};missing=[]
 for role,files in FILES.items():
  roles[role]={}
  for key,path in files.items():
   p=D+path
   if (ROOT/p).is_file():roles[role][key]=pin(p)
   else:roles[role][key]=None;missing.append(dict(role=role,key=key,path=p))
  roles[role]['view']=pin(D+'opening/projection-v1/'+role+'-view-v1.json')
 out=dict(schema='Theory427PublicationCandidateInputs-v1',opening_scope=pin(D+'opening/scope-v1.json'),roles=roles,
  extras=dict(discovery=[pin(D+p)for p in ['root/new-discovery-questions-v4.json','analytic/new-discovery-questions-v1.json','integral-history/new-discoveries-v1.json','geometry/new-discovery-questions-v1.json']],source=[pin(D+p)for p in ['root/source-use-v1.json','analytic/source-read-receipts-v1.json','integral-history/source-to-execution-v1.json','geometry/source-execution-manifest-v1.json']]),
  cable_qualification=pin('campaign-code/theory426/integral-history/cable-qualification-v1.json'),historical_support_qualification=pin(D+'geometry/historical-support-receiver-qualification-v1.json.gz'),expected_record_count=33,
  current_completed_scoped_operands=None,root_selection=None,root_qualification=None,root_mathematical_adjudication=None,root_test_adjudication=None,root_source_identity_adjudication=None,new_source_identity_aliases={},independent_reviews=[],missing=missing,
  root_adjudicated=False,automatic_promotions=0,new_whole_binding_closures=0,
  authority='Exact-reference structural transport only. Distinct mathematics is counted once; the89test pass view is separate. Missing root admissions block final assembly and all publication.')
 p=write_owned(OWN+f'candidate-inputs-v{version}.json',out);s.finish();return p
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--version',type=int,required=True);x=a.parse_args();print(json.dumps(prepare(x.version),indent=2))
