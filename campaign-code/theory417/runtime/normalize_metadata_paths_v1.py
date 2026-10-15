"""Append-only metadata projection to canonical in-repository evidence paths.

No numerical payloads, checker calls, state/output digests or authority changes.
The old relative runtime/../trajectory spelling resolves to the same file but
is deliberately rejected by strict dependency helpers, so current references
receive canonical spellings in separate immutable companion files.
"""
from common417_v1 import *
import copy,datetime
BASE=D/'normalized-v1';memo={};active=set();created=[]

def canonical_ref(r):
 p=Path(r['path']);p=(p if p.is_absolute()else ROOT/p).resolve()
 own=p.is_relative_to(D)or p.is_relative_to(D.parent/'trajectory')
 if not own:return copy.deepcopy(r)
 raw=p.read_bytes();need(len(raw)==r['bytes']and sha256(raw).hexdigest()==r['sha256'],'Changed input metadata '+str(p))
 nr=normalize_file(p);return dict(r,**nr)

def walk(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():return canonical_ref(x)
  return {k:walk(v)for k,v in x.items()}
 if type(x)is list:return[walk(v)for v in x]
 return x

def normalize_file(p):
 p=p.resolve()
 if p in memo:return memo[p]
 need(p not in active,'Cyclic metadata reference '+str(p))
 if not p.name.endswith(('.json','.json.gz')):memo[p]=pin(p);return memo[p]
 active.add(p)
 try:old=read(p)
 except (ValueError,UnicodeDecodeError):
  active.remove(p);memo[p]=pin(p);return memo[p]
 new=walk(old);active.remove(p)
 if old==new:memo[p]=pin(p);return memo[p]
 target=BASE/p.relative_to(D.parent);target.parent.mkdir(parents=True,exist_ok=True)
 if type(new)is dict:new['canonical_path_projection']=dict(previous=pin(p),arithmetic_unchanged=True,execution_repeated=False,reason='Canonical path spellings and exact references to equivalent metadata companions only.')
 raw=(json.dumps(new,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();target.write_bytes(gzip.compress(raw,mtime=0)if target.suffix=='.gz'else raw)
 memo[p]=pin(target);created.append(memo[p]);return memo[p]

def main():
 role_ref=normalize_file(D/'publication-role-map-v3.json');role=read(role_ref['path']);role['normalization_projection']=role_ref
 final=put('publication-role-map-v4.json',role)
 for r in created:checked(r)
 receipt=put('metadata-path-normalization-v1.json',dict(schema='Theory417CanonicalMetadataPathProjection-v1',status='PASS',previous=pin(D/'publication-role-map-v3.json'),operative_roles=final,companions=created,companion_count=len(created),mathematical_payloads_changed=False,execution_repeated=False,automatic_promotions=0))
 selected=[p for p in D.rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc'and'packet-seal'not in p.name]+[p for p in (D.parent/'trajectory').rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc']
 refs=[pin(p.resolve())for p in sorted(selected)]
 for r in refs:checked(r)
 put('packet-seal-v2.json',dict(schema='Theory417RuntimeCandidateSeal-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS-SEALED',operative_roles=final,normalization=receipt,artifacts=refs,artifact_count=len(refs),root_adjudicated=False,public_admission_performed=False,independent_review_required=True,automatic_promotions=0))
 print('PASS canonical operative role mapv4;',len(created),'metadata companions; computation unchanged')
if __name__=='__main__':main()
