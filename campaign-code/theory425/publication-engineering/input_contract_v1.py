"""Freeze actual available425 candidate inputs; runtime absence blocks final assembly."""
from common_v1 import *
import argparse
ROLES=['analytic','geometry','integral-history','root-marking','root-octic','root-runtime']
FILES={
'analytic':{'records':'analytic/proposed-records-v1.json','literal':'analytic/literal-results-v1.json.gz','source':'analytic/source-action-results-v1.json.gz','discovery':'analytic/discovery-consumer-results-v1.json.gz','discussion':'analytic/discussion-consumer-results-v1.json','qualification':'analytic/current-qualification-consumers-v1.json','seal':'analytic/seal-v1.json'},
'geometry':{'records':'geometry/proposed-records-v1.json','literal':'geometry/literal-binding-passes-v1.json.gz','source':'geometry/source-consumer-passes-v1.json.gz','discovery':'geometry/discovery-consumer-passes-v1.json.gz','discussion':'geometry/discussion-consumer-passes-v1.json.gz','qualification':'geometry/current-qualification-passes-v1.json.gz','seal':'geometry/sealed-packet-v1.json'},
'integral-history':{'records':'integral-history/proposed-records-v1.json','literal':'integral-history/literal-facet-handoff-v1.json.gz','source':'integral-history/source-consumer-passes-v1.json.gz','discovery':'integral-history/discovery-consumer-probes-v1.json.gz','discussion':'integral-history/discussion-consumer-passes-v1.json','qualification':'integral-history/qualification-consumer-passes-v1.json','seal':'integral-history/seal-v1.json'},
'root-marking':{'records':'root/proposed-records-v2.json','literal':'root/marking/consumer-handoff-v1.json','source':'root/marking/source-consumer-probes-v1.json','discovery':'root/marking/discovery-consumer-probes-v1.json','discussion':'root/marking/discussion-consumer-results-v1.json'},
'root-octic':{'records':'root/proposed-records-v2.json','literal':'root/octic/consumer-handoff-v1.json','source':'root/octic/source-consumer-probes-v1.json','discovery':'root/octic/discovery-consumer-probes-v1.json','discussion':'root/octic/discussion-consumer-results-v1.json'},
'root-runtime':{'records':'runtime/proposed-records-v1.json','literal':'runtime/runtime-literal-coverage-v1.json','source':'runtime/source-consumer-passes-v1.json','discovery':'runtime/discovery-consumer-passes-v1.json','discussion':'runtime/discussion-consumer-passes-v1.json'}}
def prepare(version):
 store=Store();inventory=store.read(D+'root/opening/inventory-v1.json');missing=[];roles={}
 for role in ROLES:
  roles[role]={}
  for key,p in FILES[role].items():
   path=D+p
   if(ROOT/path).is_file():roles[role][key]=pin(path)
   else:roles[role][key]=None;missing.append(dict(role=role,key=key,path=path))
 extras={k:[]for k in ['discovery','source']}
 for k,paths in {'discovery':['analytic/new-discovery-questions-v1.json','integral-history/new-discovery-candidates-v1.json','root/new-discovery-questions-v1.json','runtime/new-discovery-questions-v1.json'],'source':['analytic/new-source-followups-v1.json','integral-history/source-to-execution-v1.json','geometry/source-application-ledger-v1.json','root/new-source-followups-v1.json']}.items():
  extras[k]=[pin(D+p)for p in paths if(ROOT/D/p).is_file()]
 out=dict(schema='Theory425PublicationCandidateInputs-v1',automatic_promotions=0,root_adjudicated=False,opening_inventory=pin(D+'root/opening/inventory-v1.json'),opening_scope=pin(D+'root/execution-scope-v1.json'),count_bridge=pin(D+'root/opening/count-field-bridge-v1.json'),materializer=pin(D+'opening-engineering/materialize_tests_v1.py'),role_test_ordinals=inventory['role_test_ordinals'],roles=roles,extras=extras,missing=missing,root_selection=None,root_qualification=None,root_mathematical_adjudication=None,independent_reviews=[],new_source_identity_aliases={},root_source_identity_adjudication=None,authority='Only actual source packets are frozen. Candidate inputs are not selected results. Runtime87 absence, missing current reviews or root admission blocks publication and closure.',no_legacy_physical_append=True)
 p=write_owned(OWN+f'candidate-inputs-v{version}.json',out);store.finish();return p
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--version',type=int,required=True);a=ap.parse_args();print(json.dumps(prepare(a.version),indent=2))
