from pathlib import Path
from hashlib import sha256
import json,gzip,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2];T=D/'trajectory'
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def provenance(p):
 r=pin(p);return {'historical_path':r['path'],'historical_bytes':r['bytes'],'historical_sha256':r['sha256'],'current_dependency':False}
def dump(p,x):
 p=Path(p);b=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b)
oldpin=read(D/'frozen-suite-v1.json')['configuration'];newpin=pin('theory408-search-current-v2.json');assert {k:oldpin[k]for k in['bytes','sha256']}=={k:newpin[k]for k in['bytes','sha256']}
qualification=dict(schema='Theory409ImmutableSnapshotAliasQualification-v1',automatic_promotions=0,original_alias=oldpin['path'],original_alias_bytes=oldpin['bytes'],original_alias_sha256=oldpin['sha256'],immutable_snapshot=newpin,exact_bytes_equal=True,arithmetic_or_execution_changed=False,policy_or_request_changed=False,old_evidence_preserved=True,reason='Initial runtime provenance named the mutable current alias. The exact bytes already existed at the immutable408 snapshot. Version2 roles bind that same byte content to its immutable address before409 activation; no episode or execution rerun.')
dump(D/'immutable-snapshot-alias-qualification-v1.json',qualification)
def replace(x):
 if isinstance(x,dict):
  if x==oldpin:return newpin
  return {k:replace(v)for k,v in x.items()}
 if isinstance(x,list):return [replace(v)for v in x]
 return x
b=replace(read(D/'baseline-pins-v1.json'));b['previous_revision']=provenance(D/'baseline-pins-v1.json');b['immutable_snapshot_qualification']=pin(D/'immutable-snapshot-alias-qualification-v1.json');dump(D/'baseline-pins-v2.json',b)
f=replace(read(D/'frozen-suite-v1.json'));f['prospective_original']=provenance(D/'frozen-suite-v1.json');f['metadata_qualification']=pin(D/'immutable-snapshot-alias-qualification-v1.json');f['version2_is_metadata_only_after_execution']=True;dump(D/'frozen-suite-v2.json',f)
ix=read(T/'canonical-trajectories-v1.json.gz');mapping={}
for row in ix['records']:
 old=row['trace'];src=ROOT/old['path'];target=src.with_name(src.stem+'-metadata-v2.json');tr=replace(read(src));tr['original_executed_trace']=provenance(src);tr['immutable_snapshot_qualification']=pin(D/'immutable-snapshot-alias-qualification-v1.json');dump(target,tr);row['trace']=pin(target);mapping[old['path']]=row['trace']
ix['previous_revision']=provenance(T/'canonical-trajectories-v1.json.gz');dump(T/'canonical-trajectories-v2.json.gz',ix)
e=replace(read(T/'evaluation-v1.json'));e['frozen_suite']=pin(D/'frozen-suite-v2.json');e['canonical_trajectories']=pin(T/'canonical-trajectories-v2.json.gz');e['previous_revision']=provenance(T/'evaluation-v1.json');e['immutable_snapshot_qualification']=pin(D/'immutable-snapshot-alias-qualification-v1.json')
for p in e['policy_results'].values():
 for o in p['outcomes']:o['trace']=mapping[o['trace']['path']]
dump(T/'evaluation-v2.json',e)
label=read(T/'frozen-output-label-qualification-v1.json');label['frozen_suite']=provenance(D/'frozen-suite-v1.json');dump(T/'frozen-output-label-qualification-v2.json',label)
s=read(T/'scope-qualification-v1.json');s['output_label_qualification']=pin(T/'frozen-output-label-qualification-v2.json');s['evaluation']=pin(T/'evaluation-v2.json');s['previous_revision']=provenance(T/'scope-qualification-v1.json');s['immutable_snapshot_qualification']=pin(D/'immutable-snapshot-alias-qualification-v1.json');dump(T/'scope-qualification-v2.json',s)
m=read(T/'model-card-v1.json');m['evaluation']=pin(T/'evaluation-v2.json');m['trace_index']=pin(T/'canonical-trajectories-v2.json.gz');m['previous_revision']=provenance(T/'model-card-v1.json');dump(T/'model-card-v2.json',m)
q=read(T/'publication-qualification-v1.json');q['raw_evaluation']=pin(T/'evaluation-v2.json');q['scope_qualification']=pin(T/'scope-qualification-v2.json');q['previous_revision']=provenance(T/'publication-qualification-v1.json');dump(T/'publication-qualification-v2.json',q)
r=read(D/'runtime-results-v1.json');r['valid_changed_heldout_and_hostile_execution']=pin(T/'evaluation-v2.json');r['previous_revision']=provenance(D/'runtime-results-v1.json');dump(D/'runtime-results-v2.json',r)
r=read(D/'review-v1.json');r['input_pins']=pin(D/'baseline-pins-v2.json');r['runtime_results']=pin(D/'runtime-results-v2.json');r['previous_revision']=provenance(D/'review-v1.json');r['immutable_snapshot_qualification']=pin(D/'immutable-snapshot-alias-qualification-v1.json');dump(D/'review-v2.json',r)
a=read(D/'advisory-packet-v1.json');a.update(review=pin(D/'review-v2.json'),trajectory=pin(T/'evaluation-v2.json'),trajectory_scope=pin(T/'scope-qualification-v2.json'),model_card=pin(T/'model-card-v2.json'),previous_revision=provenance(D/'advisory-packet-v1.json'),public_helper=pin(D/'validate_public_after_activation_v1.py'),immutable_snapshot_qualification=pin(D/'immutable-snapshot-alias-qualification-v1.json'));dump(D/'advisory-packet-v2.json',a)
print('PASS immutable snapshot metadata qualification;original files retained;no execution changed')
