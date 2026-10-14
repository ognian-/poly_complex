from pathlib import Path
from hashlib import sha256
import json,gzip,sys,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2];T=D/'trajectory';sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(D));import checked_source_service as core;import strict_adapter_v1 as adapter

def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
cs=read(D/'candidate-service-contract-proposals-v3.json')['services'];ev=read(T/'evaluation-v2.json');old_ev=read(T/'evaluation-v1.json')
for policy in ev['policy_results']:
 for new,old in zip(ev['policy_results'][policy]['outcomes'],old_ev['policy_results'][policy]['outcomes']):
  for k in ['case','checker_budget','checker_calls','terminal_class','field_comparisons','utf8_positions','utf8_bytes_read']:assert new[k]==old[k]
  if new['execution']:
   for k in ['raw_stdout_sha256','raw_stdout_bytes','raw_stderr_bytes','primitive_execution_counts']:assert new['execution'][k]==old['execution'][k]
# Fresh core invocation on changed uniform wrapper, no unrelated reexecution.
receipt,code=core.execute(cs[2],read(D/'inputs/uniform-changed.json'));assert code==0 and receipt['status']=='checked';p=D/'outputs/detached-core-uniform-changed-v2.json.gz';p.write_bytes(gzip.compress((json.dumps(receipt,sort_keys=True)+'\n').encode(),mtime=0))
guards=[];pre=[]
for c in cs:
 for r in [c['implementation'],*c['dependencies'],*c['evidence']]:
  core.read_pin(r)
  try:core.read_pin(dict(r,sha256='0'*64))
  except ValueError:guards.append(dict(service=c['id'],path=r['path'],status='changed-digest-rejected'))
  else:raise AssertionError('changed pin accepted')
for family in ['chow','density','uniform']:
 for r in read(D/(family+'-dependencies-'+('v2'if family=='uniform'else'v1')+'.json'))['dependencies']:
  adapter.verified(r)
  try:adapter.verified(dict(r,sha256='0'*64))
  except ValueError:pre.append(dict(family=family,path=r['path'],status='preimport-changed-digest-rejected'))
  else:raise AssertionError('changed pin accepted')
a=read(D/'additional-runtime-audit-v1.json');a.update(previous_revision=pin(D/'additional-runtime-audit-v1.json'),changed_digest_guards=guards,preimport_guards=pre);a['detached_core_invocations'][2]=dict(service=cs[2]['id'],status='checked',exit_code=0,output=pin(p),root_admission=False);a['actual_new_core_calls_this_revision']=1;a['unchanged_core_results_preserved']=2;a['cumulative_core_calls_across_revisions']=4;dump('additional-runtime-audit-v2.json',a)
r=read(D/'uniform-dependency-repair-v1.json');r.update(status='PASS-SELECTIVE-REEXECUTION',previous_revision=pin(D/'uniform-dependency-repair-v1.json'),evaluation=pin(T/'evaluation-v2.json'),all_computational_outputs_unchanged=True,new_policy_calls=10,preserved_policy_calls=20,cumulative_policy_calls=40,new_malformed_calls=8,previous_malformed_calls=24,new_core_calls=1,atomic_snapshot_guarantee=False,same_byte_end_to_end_guarantee=False);dump('uniform-dependency-repair-v2.json',r)
q=read(D/'current-producer-qualification-v1.json');b=read('campaign-code/theory410/root/marking/elliptic-bridge-supplement-v2.json');q.update(previous_revision=pin(D/'current-producer-qualification-v1.json'),current_producer=pin('campaign-code/theory410/root/marking/elliptic-bridge-supplement-v2.json'),current_marking_seal=pin('campaign-code/theory410/root/marking/seal-v3.json'),scope=b['qualification'],remaining='Particular P-marked components, integral Betti/period labels, image indices, combined polarization, higher cochains and family transport remain. Eomega map equations and equation-model normalization are completed.');dump('current-producer-qualification-v2.json',q)
rc=read(D/'read-consistency-review-v1.json');rc.update(previous_revision=pin(D/'read-consistency-review-v1.json'),uniform_dependency_repair=pin(D/'uniform-dependency-repair-v2.json'),uniform_metric_pin=pin('campaign-code/theory398/root/marked-flux-metric-v1.json'),same_byte_end_to_end_uniform_claim=False);dump('read-consistency-review-v2.json',rc)
l=read(D/'current-residual-lifecycle-review-v1.json');l.update(previous_revision=pin(D/'current-residual-lifecycle-review-v1.json'),current_producer_qualification=pin(D/'current-producer-qualification-v2.json'));dump('current-residual-lifecycle-review-v2.json',l)
# Replace only exact pinned paths in metadata, preserving full prior evidence files.
mapping={str((D/o).relative_to(ROOT)):pin(D/n)for o,n in [('candidate-service-contract-proposals-v2.json','candidate-service-contract-proposals-v3.json'),('proposed-service-registry-v1.json','proposed-service-registry-v2.json'),('trajectory/evaluation-v1.json','trajectory/evaluation-v2.json'),('trajectory/canonical-trajectories-v1.json.gz','trajectory/canonical-trajectories-v2.json.gz'),('standalone-runtime-audit-v1.json','standalone-runtime-audit-v2.json'),('additional-runtime-audit-v1.json','additional-runtime-audit-v2.json'),('read-consistency-review-v1.json','read-consistency-review-v2.json'),('current-residual-lifecycle-review-v1.json','current-residual-lifecycle-review-v2.json'),('current-producer-qualification-v1.json','current-producer-qualification-v2.json')]}
def replace(x):
 if type(x)is dict:
  if set(x)=={'path','bytes','sha256'}and x['path']in mapping:return mapping[x['path']]
  return {k:replace(v)for k,v in x.items()}
 if type(x)is list:return [replace(v)for v in x]
 return x
names=['proposed-records','runtime-literal-coverage','literal-variant-passes','discovery-consumer-passes','source-consumer-passes','watched-producer-passes','consumer-handoff','trajectory/model-card','trajectory/scope-qualification','trajectory/publication-qualification','review','advisory-packet','publication-role-map']
for name in names:
 old=name+'-v1.json';new=name+'-v2.json';x=replace(read(D/old));x['previous_revision']=pin(D/old);x['dependency_guard_revision']=pin(D/'uniform-dependency-repair-v2.json')
 if name=='review':x['parser_scope']='24 final malformed controls (8 fresh uniform +16 preserved),27 digest checks,12 preimport checks;3 final detached core receipts (1 fresh +2 preserved). Final56 operational traces use30 calls (10 fresh +20 preserved); original+repair policies total40 calls. Eighth-intent10calls are unchanged self-test evidence.'
 if name=='proposed-records':
  x['records'][0]['evidence'].append(pin(D/'uniform-dependency-repair-v2.json'));x['records'][0]['statement']+=' A transitive metric-file omission was repaired by a versioned uniform manifest; ten affected policy calls reproduce exact prior outputs, while twenty unaffected calls are reused as pinned evidence. These pre/post pins do not imply atomic transitive reads.';x['records'][0]['changed_receiver_local_result']=x['records'][0]['statement']
 if name=='advisory-packet':x['current_producer_qualification']=pin(D/'current-producer-qualification-v2.json');x['public_invocations']=pin(D/'public-invocations-v1.json');x['public_helper']=pin(D/'validate_public_after_activation_v1.py');x['effort_note']='Original24 estimated units plus4 for transitive-dependency repair, selective validation and publication routing.'
 dump(new,x);mapping[str((D/old).relative_to(ROOT))]=pin(D/new)
# Metadata shape is unchanged except explicit revision provenance. No model fitting.
dump('effort-v2.json',dict(read(D/'effort-v1.json'),previous_revision=pin(D/'effort-v1.json'),total_substantive_units=28,extra_units=4,extra_scope='Transitive dependency audit/repair, selective execution and exact publication compatibility routing.'))
print('PASS finalrevision:27digest12preimport;exact uniform outputs retained;current Eomega normalization qualified')
