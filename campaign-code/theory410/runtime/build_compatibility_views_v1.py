"""Root-authorized exact publication path views; never mutates original evidence."""
from pathlib import Path
from hashlib import sha256
import json,gzip,importlib.util,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2];V=D.parent/'review-runtime';V.mkdir(exist_ok=True);(V/'trajectory').mkdir(exist_ok=True)
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
source=read(D/'publication-role-map-v2.json');modulepath=ROOT/'campaign-code/theory410/publication-prep/publication_evidence_v1.py';s=importlib.util.spec_from_file_location('pub410_bridge',modulepath);M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
origpins=[]
for p in sorted(D.rglob('*')):
 if p.is_file()and '__pycache__'not in p.parts and p.name not in ['seal-v1.json']:origpins.append(pin(p))
dump(D/'seal-v1.json',dict(schema='Theory410RuntimeSeal-v1',automatic_promotions=0,files=origpins,root_adjudicated=False,original_evidence_immutable=True,authority='Advisory runtime self-test packet; independent review/root admission separate.'))
original_seal=pin(D/'seal-v1.json');roles={};pairs=[];pinmap={}
# Direct byte aliases are recorded before metadata views refer to them.
for key in ['reviewed_contracts','native','canonical']:
 before=source['roles'][key];dest=ROOT/M.ROLES[key];dest.write_bytes((ROOT/before['path']).read_bytes());after=pin(dest);roles[key]=after;pinmap[before['path']]=after;pairs.append(dict(role=key,before=before,after=after,kind='exact-byte-path-alias'))
regbefore=read(source['roles']['runtime']['path'])['proposed_service_registry'];regdest=V/'proposed-service-registry-v1.json';regdest.write_bytes((ROOT/regbefore['path']).read_bytes());regafter=pin(regdest);pinmap[regbefore['path']]=regafter;pairs.append(dict(role='proposed_registry',before=regbefore,after=regafter,kind='exact-byte-path-alias'))
def replace(x):
 if type(x)is dict:
  if set(x)=={'path','bytes','sha256'}and x['path']in pinmap:return pinmap[x['path']]
  return {k:replace(v)for k,v in x.items()}
 if type(x)is list:return [replace(v)for v in x]
 return x
for key in ['evaluation','scope','model_card','qualification','runtime']:
 before=source['roles'][key];x=replace(read(before['path']));dest=ROOT/M.ROLES[key];dump(dest,x);after=pin(dest);roles[key]=after;pinmap[before['path']]=after;pairs.append(dict(role=key,before=before,after=after,kind='metadata-view-only-exact-pin-substitution'))
# Exact inverse substitution demonstrates all data and authority fields equal.
reverse={v['path']:next(p['before']for p in pairs if p['after']==v)for v in pinmap.values()}
def undo(x):
 if type(x)is dict:
  if set(x)=={'path','bytes','sha256'}and x['path']in reverse:return reverse[x['path']]
  return {k:undo(v)for k,v in x.items()}
 if type(x)is list:return [undo(v)for v in x]
 return x
for pair in pairs:assert undo(read(pair['after']['path']))==read(pair['before']['path']),pair['role']
for r in origpins:assert pin(r['path'])==r,r['path']
check=M.trajectory_publication_view(read,pin,dict(roles=roles))[2]
for role,r in roles.items():M.pin_tree(read(r['path']),pin)
route=dict(schema='Theory410PublicationCompatibilityRouting-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,authorization='Root task message explicitly extends write scope to review-runtime compatibility views. The root-contract role remains root owned.',original_seal=original_seal,pairs=pairs,exact_inverse_pin_substitution=True,all_original_bytes_unchanged=True,arithmetic_or_execution_changed=False,mathematical_authority_changed=False,checker_outputs_copied=False,large_outputs_referenced=True,trajectory_bridge=check,independent_runtime_reconstruction_claimed=False)
dump(V/'compatibility-routing-qualification-v1.json',route)
rolemap=dict(schema='Theory410AdvisoryPublicationRoleMap-v1',automatic_promotions=0,root_adjudicated=False,roles=roles,root_contract_role=M.ROLES['root_contracts'],original_role_map=pin(D/'publication-role-map-v2.json'),advisory=pin(D/'advisory-packet-v2.json'),consumer_handoff=pin(D/'consumer-handoff-v2.json'),compatibility_routing=pin(V/'compatibility-routing-qualification-v1.json'),public_helper=pin(D/'validate_public_after_activation_v1.py'),public_invocations=pin(D/'public-invocations-v1.json'),current_producer_qualification=pin(D/'current-producer-qualification-v2.json'),effort=pin(D/'effort-v2.json'),independent_review_required=True,validation=dict(status='PASS-SELF-TESTED',all_direct_role_pin_trees=True,trajectory_bridge=check))
dump(V/'publication-role-map-v1.json',rolemap)
seal=[pin(p)for p in sorted(V.rglob('*'))if p.is_file()and p.name!='seal-v1.json'];dump(V/'seal-v1.json',dict(schema='Theory410RuntimeCompatibilitySeal-v1',automatic_promotions=0,status='PASS',files=seal,original_seal=original_seal));print('PASS8roleviews+registry;exactinverse routing;trajectorybridge',check)
