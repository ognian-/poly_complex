"""Validate actual publication views; no execution replay, root admission or writes outside owner."""
from pathlib import Path
from hashlib import sha256
import argparse,copy,json,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());D='campaign-code/theory423/';E=D+'publication-engineering/'
sys.path.insert(0,str(R/D/'publication-prep'))
from publication_evidence_v2 import runtime_publication_view,trajectory_publication_view
from trajectory_schema_v1 import validate

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--revision',type=int,default=1);args=parser.parse_args();assert args.revision>0
 rolepath=D+'runtime/publication-role-map-v1.json';m=read(rolepath);a=dict(roles=m['roles'],independent_runtime_review=pin(D+'review-runtime/advisory-review-v1.json'));runtime=runtime_publication_view(read,pin,a);trajectory,counts,checked=trajectory_publication_view(read,pin,a)
 attacks=[]
 def reject(name,fn):
  try:fn()
  except (AssertionError,ValueError):attacks.append(name)
  else:raise AssertionError('Hostile adapter input accepted: '+name)
 t=read(a['roles']['evaluation']['path']);bad=copy.deepcopy(t);bad['default_changed']=True;reject('invented-default-change',lambda:validate(bad,read,pin))
 mr=m['trajectory_manifest'];manifest=read(mr['path']);ep=manifest['episodes']['path'];bad=read(ep);bad['episodes'][0]['steps'][0]['before']='0'*64
 reject('changed-state-hash',lambda:validate(t,lambda p:bad if p==ep else read(p),pin))
 raw=read(a['roles']['runtime']['path']);tests=read(raw['tests']['path']);rp=tests['tests'][0]['response']['path'];response=read(rp);response['native_composable']=True
 reject('checked-service-native-promotion',lambda:runtime_publication_view(lambda p:response if p==rp else read(p),pin,a))
 q=copy.deepcopy(m['roles']);q['evaluation']=q['model_card'];reject('evaluation-role-substitution',lambda:trajectory_publication_view(read,pin,dict(roles=q)))
 output=dict(schema='Theory423PublicationCurrentAdapterValidation-v1',status='PASS-ADMINISTRATIVE-VIEWS',role_map=pin(rolepath),implementation=[pin(D+'publication-prep/publication_evidence_v2.py'),pin(D+'publication-prep/trajectory_schema_v1.py')],runtime_view=runtime,trajectory_check=checked,inherited_native_count_view=counts,hostile_rejections=attacks,root_adjudicated=False,automatic_promotions=0,independent_runtime_review=pin(D+'review-runtime/advisory-review-v1.json'),root_admission_still_required=True,public_admission_performed=False,mathematical_execution_credit=0,source_execution_credit=0,source_files_read=0,original_execution_replayed=False)
 p=R/E/('current-adapter-validation-v'+str(args.revision)+'.json');b=(json.dumps(output,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps(dict(status=output['status'],runtime_services=runtime['total_services'],initial_invocations=runtime['initial_service_test_invocations'],dispatcher_invocations=runtime['current_dispatcher_invocations'],trajectory_cases=checked['canonical_records'],hostile_rejections=len(attacks))))
if __name__=='__main__':main()
