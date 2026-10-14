"""Explicit immutable views of sealed runtime evidence, plus fresh review authority."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,importlib.util,json

D=Path(__file__).resolve().parent;ROOT=D.parents[2];P=ROOT/'campaign-code/theory411/runtime'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def dump(p,x):
 p.parent.mkdir(parents=True,exist_ok=True);b=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode()
 if p.exists():assert p.read_bytes()==b,'Frozen '+str(p)
 else:p.write_bytes(b)
mapping={};pairs=[];roles={}
def replace(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys() and x['path']in mapping:
   old,new=mapping[x['path']];assert {k:x[k]for k in ['path','bytes','sha256']}==old
   return dict(x,**new)
  return {k:replace(v)for k,v in x.items()}
 if type(x)is list:return [replace(v)for v in x]
 return x
def alias(role,source,dest,exact=False):
 src=P/source;dst=D/dest
 if exact:
  dst.parent.mkdir(parents=True,exist_ok=True)
  if dst.exists():assert dst.read_bytes()==src.read_bytes()
  else:dst.write_bytes(src.read_bytes())
 else:dump(dst,replace(read(src)))
 a,b=pin(src),pin(dst);mapping[a['path']]=(a,b);pairs.append(dict(role=role,before=a,after=b,kind='exact-byte-path-alias'if exact else'exact-pin-substitution-only'));roles[role]=b

if __name__=='__main__':
 assert read(D/'independent-runtime-reconstruction-v1.json')['status']=='PASS'
 assert read(D/'independent-trajectory-review-v1.json')['status']=='PASS'
 alias('reviewed_contracts','candidate-service-contract-proposals-v2.json','candidate-service-contract-proposals-v1.json',True)
 alias('proposed_registry','proposed-service-registry-v1.json','proposed-service-registry-v1.json',True)
 alias('native','native-api-review-v2.json','native-api-review-v1.json',True)
 alias('canonical','trajectory/canonical-trajectories-v3.json.gz','trajectory/canonical-trajectories-v1.json.gz',True)
 alias('evaluation','trajectory/evaluation-v3.json','trajectory/evaluation-v1.json')
 alias('scope','trajectory/scope-qualification-v2.json','trajectory/scope-qualification-v1.json')
 alias('model_card','trajectory/model-card-v2.json','trajectory/model-card-v1.json')
 alias('qualification','trajectory/publication-qualification-v2.json','trajectory/publication-qualification-v1.json')
 raw=read(P/'review-v2.json');view=replace(raw)
 view.update(independent_reconstruction=True,independent_review_required=False,independent_review=pin(D/'advisory-review-v1.json'),independent_runtime_reconstruction=pin(D/'independent-runtime-reconstruction-v1.json'),independent_trajectory_review=pin(D/'independent-trajectory-review-v1.json'),original_self_review=pin(P/'review-v2.json'),root_adjudicated=False,root_admission_pending=True,public_admission_performed=False,registry_mutated=False)
 view['parser_scope']='Fresh reviewer25 commands plus the sealed producer20 malformed controls,8 changed-digest controls and32 actual policy calls. Separate mathematical reviewers cover the producer theorems.'
 dump(D/'review-v1.json',view);roles['runtime']=pin(D/'review-v1.json');pairs.append(dict(role='runtime',before=pin(P/'review-v2.json'),after=roles['runtime'],kind='exact-pin-substitution-plus-explicit-independent-review-fields',arithmetic_or_execution_changed=False))
 modulepath=ROOT/'campaign-code/theory411/publication-prep/publication_evidence_v1.py';spec=importlib.util.spec_from_file_location('publication_evidence',modulepath);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 result=mod.trajectory_v2_check(read(roles['evaluation']['path']),read,pin)
 # Exact adopted-role joins can be checked without claiming a root adoption exists.
 q,s,m,n=[read(roles[k]['path'])for k in ['qualification','scope','model_card','native']]
 assert q['raw_evaluation']==s['evaluation']==m['evaluation']==roles['evaluation']
 assert q['scope_qualification']==roles['scope'] and s['native_api_review']==roles['native']
 assert read(roles['evaluation']['path'])['canonical_trajectories']==m['trace_index']==roles['canonical']
 for x in [view,q,s,m,n,read(roles['reviewed_contracts']['path'])]:mod.pin_tree(x,pin)
 r=read(roles['reviewed_contracts']['path']);registry=read(roles['proposed_registry']['path']);assert r['root_adjudicated']is False and r['root_admission_pending']is True and registry['services'][244:]==r['services']
 dump(D/'compatibility-routing-qualification-v1.json',dict(schema='Theory411IndependentPublicationCompatibilityRouting-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,original_seal=pin(P/'seal-v1.json'),all_original_bytes_unchanged=True,arithmetic_or_execution_changed=False,new_mathematical_authority=False,independent_runtime_review_performed=True,pairs=pairs,trajectory_bridge=result,qualification='Only exact path-pin substitutions and explicit fresh reviewer metadata are added. Original numerical results, arithmetic, service contracts and canonical traces remain unchanged. Root must separately adopt the service and evidence roles.'))
 dump(D/'publication-role-map-v1.json',dict(schema='Theory411ReviewedPublicationRoleMap-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,roles={k:v for k,v in roles.items()if k!='proposed_registry'},proposed_registry=roles['proposed_registry'],qualification=pin(D/'compatibility-routing-qualification-v1.json'),root_contracts_role='campaign-code/theory411/root/candidate-service-contracts-v1.json',root_contracts_not_written_by_reviewer=True))
 print(json.dumps(dict(status='PASS',roles=list(roles),trajectory=result)))
