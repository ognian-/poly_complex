"""Read-only current evidence checks before root/independent publication admission."""
from pathlib import Path
from hashlib import sha256
import argparse,copy,json,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());D='campaign-code/theory424/';E=Path(__file__).parent
sys.path.insert(0,str(R/D/'publication-prep'))
from publication_evidence_v2 import runtime_publication_view,validate_independent_runtime_role_map
from trajectory_schema_v1 import validate

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--revision',type=int,default=1);args=ap.parse_args();assert args.revision>0
 rolepath=D+'runtime/publication-role-map-v1.json';mapping=read(rolepath);adoption=dict(roles=mapping['roles']);evaluation=read(adoption['roles']['evaluation']['path'])
 runtime=runtime_publication_view(read,pin,adoption);trajectory=validate(evaluation,read,pin);attacks=[]
 def reject(name,fn):
  try:fn()
  except (AssertionError,ValueError):attacks.append(name)
  else:raise AssertionError('Hostile accepted: '+name)
 bad=copy.deepcopy(evaluation);bad['default_changed']=True;reject('invented-default-change',lambda:validate(bad,read,pin))
 manifest=read(mapping['trajectory_manifest']['path']);path=manifest['episodes']['path'];bad=read(path);bad['episodes'][0]['steps'][0]['before']='0'*64
 reject('changed-state-hash',lambda:validate(evaluation,lambda p:bad if p==path else read(p),pin))
 raw=read(adoption['roles']['runtime']['path']);tests=read(raw['tests']['path']);responsepath=tests['rows'][0]['response']['path'];response=read(responsepath);response['native_composable']=True
 reject('checked-output-promoted-to-native',lambda:runtime_publication_view(lambda p:response if p==responsepath else read(p),pin,adoption))
 reject('evaluation-role-substitution',lambda:validate(read(adoption['roles']['model_card']['path']),read,pin))
 registry_path=raw['registry']['path'];registry=read(registry_path);registry['services'][0]['id']='changed-historical-id'
 reject('inherited-service-prefix-change',lambda:runtime_publication_view(lambda p:registry if p==registry_path else read(p),pin,adoption))
 reviewpath=D+'review-runtime/advisory-review-v1.json'
 fixture=dict(schema='Theory424RootRuntimeReview-v1',status='PASS-WITH-EXPLICIT-GUARDS',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,independent_of_runtime_implementation=True,mathematical_independence_qualification='Synthetic guard fixture only; no review was performed by this fixture.',runtime_role_map=pin(rolepath),role_map=pin(rolepath))
 def scoped_review(value):
  payload=(json.dumps(value,sort_keys=True)+'\n').encode();ref=dict(path=reviewpath,bytes=len(payload),sha256=sha256(payload).hexdigest())
  view=dict(roles=mapping['roles'],runtime_role_map=pin(rolepath),independent_runtime_review=ref)
  return validate_independent_runtime_role_map(view,lambda p:value if p==reviewpath else read(p),lambda p:ref if p==reviewpath else pin(p))
 scoped_review(fixture)
 for name,change in [('root-review-missing-mathematical-scope',dict(mathematical_independence_qualification='')),('root-review-runtime-not-independent',dict(independent_of_runtime_implementation=False)),('root-review-wrong-schema',dict(schema='Unrecognized'))]:
  reject(name,lambda change=change:scoped_review(dict(fixture,**change)))
 report=dict(schema='Theory424CandidatePublicationViewValidation-v1',status='PASS-UNADMITTED-CURRENT-VIEWS',root_adjudicated=False,automatic_promotions=0,role_map=pin(rolepath),runtime_view=runtime,trajectory_check=trajectory,hostile_rejections=attacks,implementations=[pin(D+'publication-prep/publication_evidence_v2.py'),pin(D+'publication-prep/trajectory_schema_v1.py'),pin(D+'runtime/publication_validation_v1.py')],independent_runtime_review_not_inferred=True,public_admission_performed=False,root_admission_still_required=True,mathematical_execution_credit=0,source_execution_credit=0,original_execution_replayed=False)
 p=E/('candidate-view-validation-v'+str(args.revision)+'.json');b=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
 print(json.dumps(dict(status=report['status'],runtime_services=runtime['total_services'],direct=runtime['initial_service_test_invocations'],dispatcher=runtime['current_dispatcher_invocations'],canonical=trajectory['canonical_records'],hostile_rejections=len(attacks))))
if __name__=='__main__':main()
